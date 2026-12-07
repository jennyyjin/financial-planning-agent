"""Validate eval scenarios and derive their expected end state.

    python examples/scenarios/build_expected.py                 # every scenario CSV -> <name>.expected.json
    python examples/scenarios/build_expected.py 03_*.csv --at-turn 40   # print the expected state after turn 40

Each scenario CSV has one row per user message with the ground-truth operation it should cause (format in
README.md). This script replays the operations, checks them (enums, numbers, references to earlier items,
previous values), and writes the expected `FinancialProfile` (validated against finagent.schema, without
`meta`) plus totals of one-off spending and the turns where the agent should ask a follow-up question.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Any, Optional

from finagent.schema import DebtType, ExpenseCategory, FinancialProfile, Frequency, NeedOrWant, Priority

HERE = Path(__file__).resolve().parent
CORE_COLUMNS = [
    "turn", "timestamp", "input", "operation", "item", "value", "value_type", "previous_value", "frequency",
    "category", "need_or_want", "item_date", "fields", "corrects_turn", "notes",
]
OPERATIONS = {
    "set_income", "scale_income", "remove_income",
    "add_expense", "correct_expense",
    "set_recurring", "change_recurring", "remove_recurring",
    "add_one_time", "change_one_time", "remove_one_time",
    "set_goal", "change_goal", "remove_goal",
    "set_debt", "change_debt", "remove_debt",
    "set_retirement", "set_savings_balance", "set_savings_target",
    "clarify", "none",
}
CATEGORIES = {c.value for c in ExpenseCategory}
FREQUENCIES = {f.value for f in Frequency}
NEED_WANT = {n.value for n in NeedOrWant}
DEBT_TYPES = {d.value for d in DebtType}
PRIORITIES = {p.value for p in Priority}
RETIREMENT_FIELDS = {"current_age", "target_retirement_age", "current_balance", "monthly_contribution", "target"}
MONTHLY = {"weekly": 52 / 12, "biweekly": 26 / 12, "semimonthly": 2, "monthly": 1, "quarterly": 1 / 3, "annual": 1 / 12}


class ScenarioError(ValueError):
    pass


def _num(s: str, what: str, turn: int) -> Optional[float]:
    if s is None or s.strip() == "":
        return None
    try:
        return float(s)
    except ValueError:
        raise ScenarioError(f"turn {turn}: {what} {s!r} is not a number")


def _date(s: str, turn: int) -> Optional[str]:
    if not s or not s.strip():
        return None
    try:
        return date.fromisoformat(s.strip()).isoformat()
    except ValueError:
        raise ScenarioError(f"turn {turn}: item_date {s!r} is not YYYY-MM-DD")


class State:
    def __init__(self) -> None:
        self.income: dict[str, dict] = {}
        self.recurring: dict[str, dict] = {}
        self.one_time: dict[str, dict] = {}
        self.goals: dict[str, dict] = {}
        self.debts: dict[str, dict] = {}
        self.retirement: dict[str, Any] = {}
        self.savings_balance: Optional[float] = None
        self.savings_target: Optional[dict] = None
        self.spending: list[dict] = []
        self.clarify: list[dict] = []
        self.as_of: Optional[str] = None


def _need(row: dict, turn: int, *cols: str) -> None:
    for c in cols:
        if not (row.get(c) or "").strip():
            raise ScenarioError(f"turn {turn} ({row['operation']}): '{c}' is required")


def _exists(table: dict, name: str, turn: int, kind: str) -> dict:
    if name not in table:
        raise ScenarioError(f"turn {turn}: {kind} '{name}' does not exist yet (known: {', '.join(table) or 'none'})")
    return table[name]


def apply(state: State, row: dict) -> None:
    turn = int(row["turn"])
    op = row["operation"].strip()
    item = (row.get("item") or "").strip()
    value = _num(row.get("value"), "value", turn)
    vtype = (row.get("value_type") or "").strip() or "amount"
    prev = _num(row.get("previous_value"), "previous_value", turn)
    freq = (row.get("frequency") or "").strip() or None
    cat = (row.get("category") or "").strip() or None
    nw = (row.get("need_or_want") or "").strip() or None
    item_date = _date(row.get("item_date"), turn)
    try:
        fields = json.loads(row["fields"]) if (row.get("fields") or "").strip() else {}
    except json.JSONDecodeError as exc:
        raise ScenarioError(f"turn {turn}: fields is not valid JSON: {exc}")

    if op not in OPERATIONS:
        raise ScenarioError(f"turn {turn}: unknown operation '{op}'")
    if freq and freq not in FREQUENCIES:
        raise ScenarioError(f"turn {turn}: frequency '{freq}' not in {sorted(FREQUENCIES)}")
    if cat and cat not in CATEGORIES:
        raise ScenarioError(f"turn {turn}: category '{cat}' not in {sorted(CATEGORIES)}")
    if nw and nw not in NEED_WANT:
        raise ScenarioError(f"turn {turn}: need_or_want '{nw}' must be need or want")
    if vtype not in ("amount", "delta", "factor", "percent"):
        raise ScenarioError(f"turn {turn}: value_type '{vtype}' must be amount, delta, factor or percent")
    if op not in ("clarify", "none") and op not in ("set_retirement",) and not item and op not in (
        "set_savings_balance", "set_savings_target"
    ):
        raise ScenarioError(f"turn {turn} ({op}): 'item' is required")
    if value is not None and value < 0 and vtype != "delta":
        raise ScenarioError(f"turn {turn}: value must be >= 0 (use value_type delta for decreases)")

    def check_prev(current: Optional[float]) -> None:
        if prev is not None and current is not None and abs(prev - current) > 0.005:
            raise ScenarioError(f"turn {turn}: previous_value {prev} but '{item}' is currently {current}")

    if op == "set_income":
        _need(row, turn, "value", "frequency")
        if "replaces" in fields:
            _exists(state.income, fields["replaces"], turn, "income")
            del state.income[fields["replaces"]]
        state.income[item] = {"source": item, "amount": value, "frequency": freq,
                              "is_net": fields.get("is_net"), "effective_date": item_date}
    elif op == "scale_income":
        _need(row, turn, "value")
        inc = _exists(state.income, item, turn, "income")
        check_prev(inc["amount"])
        inc["amount"] = inc["amount"] * value if vtype == "factor" else (
            inc["amount"] + value if vtype == "delta" else value)
        if item_date:
            inc["effective_date"] = item_date
    elif op == "remove_income":
        _exists(state.income, item, turn, "income")
        del state.income[item]

    elif op == "add_expense":
        _need(row, turn, "value", "category", "need_or_want")
        state.spending.append({"turn": turn, "item": item, "amount": value, "category": cat, "need_or_want": nw})
    elif op == "correct_expense":
        _need(row, turn, "value", "corrects_turn")
        target = int(row["corrects_turn"])
        matches = [sp for sp in state.spending if sp["turn"] == target and sp["item"] == item]
        if len(matches) != 1:
            raise ScenarioError(f"turn {turn}: no single add_expense '{item}' at corrects_turn {target}")
        sp = matches[0]
        if prev is not None and abs(prev - sp["amount"]) > 0.005:
            raise ScenarioError(f"turn {turn}: previous_value {prev} but turn {target} recorded {sp['amount']}")
        sp["amount"] = value
        if cat:
            sp["category"] = cat
        if nw:
            sp["need_or_want"] = nw

    elif op in ("set_recurring", "change_recurring"):
        existing = state.recurring.get(item)
        if op == "set_recurring" or existing is None:
            if op == "change_recurring" and vtype != "amount":
                raise ScenarioError(f"turn {turn}: recurring '{item}' does not exist, so a {vtype} change is undefined")
            _need(row, turn, "value", "frequency", "category", "need_or_want")
            state.recurring[item] = {"name": item, "amount": value, "frequency": freq, "category": cat,
                                     "need_or_want": nw, "is_fixed": fields.get("is_fixed"),
                                     "effective_date": item_date}
        else:
            check_prev(existing["amount"])
            if value is not None:
                existing["amount"] = {"amount": value, "delta": existing["amount"] + value,
                                      "factor": existing["amount"] * value}[vtype] if vtype != "percent" else value
            for key, col in (("frequency", freq), ("category", cat), ("need_or_want", nw), ("effective_date", item_date)):
                if col:
                    existing[key] = col
            if "is_fixed" in fields:
                existing["is_fixed"] = fields["is_fixed"]
        if state.recurring[item]["amount"] < 0:
            raise ScenarioError(f"turn {turn}: recurring '{item}' would go negative")
    elif op == "remove_recurring":
        _exists(state.recurring, item, turn, "recurring expense")
        del state.recurring[item]

    elif op == "add_one_time":
        _need(row, turn, "value")
        state.one_time[item] = {"name": item, "amount": value, "expected_date": item_date}
    elif op == "change_one_time":
        ot = _exists(state.one_time, item, turn, "one-time expense")
        check_prev(ot["amount"])
        if value is not None:
            ot["amount"] = ot["amount"] + value if vtype == "delta" else value
        if item_date:
            ot["expected_date"] = item_date
    elif op == "remove_one_time":
        _exists(state.one_time, item, turn, "one-time expense")
        del state.one_time[item]

    elif op in ("set_goal", "change_goal"):
        goal = state.goals.get(item)
        if op == "set_goal" or goal is None:
            if op == "change_goal":
                raise ScenarioError(f"turn {turn}: goal '{item}' does not exist yet")
            goal = state.goals[item] = {"name": item, "target_amount": None, "deadline": None,
                                        "contribution": None, "priority": None}
        else:
            check_prev(goal["target_amount"])
        if value is not None:
            goal["target_amount"] = goal["target_amount"] + value if vtype == "delta" else value
        if item_date:
            goal["deadline"] = item_date
        if "contribution" in fields:
            c = fields["contribution"]
            cf = fields.get("contribution_frequency", "monthly")
            if cf not in FREQUENCIES:
                raise ScenarioError(f"turn {turn}: contribution_frequency '{cf}' invalid")
            goal["contribution"] = None if c is None else {"type": "amount", "value": c, "frequency": cf}
        if "priority" in fields:
            if fields["priority"] not in PRIORITIES:
                raise ScenarioError(f"turn {turn}: priority must be one of {sorted(PRIORITIES)}")
            goal["priority"] = fields["priority"]
    elif op == "remove_goal":
        _exists(state.goals, item, turn, "goal")
        del state.goals[item]

    elif op in ("set_debt", "change_debt"):
        debt = state.debts.get(item)
        if op == "set_debt" or debt is None:
            if op == "change_debt":
                raise ScenarioError(f"turn {turn}: debt '{item}' does not exist yet")
            if fields.get("type") not in DEBT_TYPES:
                raise ScenarioError(f"turn {turn}: set_debt needs fields.type in {sorted(DEBT_TYPES)}")
            debt = state.debts[item] = {"name": item, "type": fields["type"], "balance": None, "apr": None,
                                        "minimum_payment": None, "effective_date": None}
        else:
            check_prev(debt["balance"])
        if value is not None:
            debt["balance"] = debt["balance"] + value if vtype == "delta" else value
        for key in ("type", "apr", "minimum_payment"):
            if key in fields:
                debt[key] = fields[key]
        if item_date:
            debt["effective_date"] = item_date
        if debt["apr"] is not None and not (0 <= debt["apr"] <= 100):
            raise ScenarioError(f"turn {turn}: apr is a percent (e.g. 24.99), got {debt['apr']}")
    elif op == "remove_debt":
        _exists(state.debts, item, turn, "debt")
        del state.debts[item]

    elif op == "set_retirement":
        unknown = set(fields) - RETIREMENT_FIELDS
        if not fields or unknown:
            raise ScenarioError(f"turn {turn}: set_retirement fields must be a non-empty subset of {sorted(RETIREMENT_FIELDS)}")
        state.retirement.update(fields)
    elif op == "set_savings_balance":
        _need(row, turn, "value")
        if vtype == "delta" and state.savings_balance is None:
            raise ScenarioError(f"turn {turn}: a savings delta needs a balance set earlier (use value_type amount first)")
        state.savings_balance = state.savings_balance + value if vtype == "delta" else value
        if state.savings_balance < 0:
            raise ScenarioError(f"turn {turn}: savings balance would go negative")
    elif op == "set_savings_target":
        _need(row, turn, "value")
        if vtype == "percent":
            state.savings_target = {"type": "percent_of_income", "value": value, "frequency": "monthly"}
        else:
            state.savings_target = {"type": "amount", "value": value, "frequency": freq or "monthly"}
    elif op == "clarify":
        _need(row, turn, "notes")
        state.clarify.append({"turn": turn, "ask_about": row["notes"].strip(), **fields})


def load_rows(path: Path) -> list[dict]:
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        missing = [c for c in CORE_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise ScenarioError(f"missing columns: {', '.join(missing)}")
        rows = list(reader)
    last_ts = None
    turn = 0
    for n, row in enumerate(rows, 2):  # n = line number in the file
        try:
            t = int(str(row["turn"]).strip())
        except ValueError:
            raise ScenarioError(f"line {n}: turn {row['turn']!r} is not an integer")
        if t == turn and turn > 0:  # another operation caused by the same message
            if row["input"].strip():
                raise ScenarioError(f"line {n}: extra operation for turn {t} must leave input empty")
            continue
        if t != turn + 1:
            raise ScenarioError(f"line {n}: turn is {t}, expected {turn + 1} (or {turn} for an extra operation)")
        turn = i = t
        if not row["input"].strip():
            raise ScenarioError(f"turn {i}: input is empty")
        ts = (row.get("timestamp") or "").strip()
        if ts:
            try:
                parsed = datetime.fromisoformat(ts)
            except ValueError:
                raise ScenarioError(f"turn {i}: timestamp {ts!r} is not ISO format")
            if last_ts and parsed < last_ts:
                raise ScenarioError(f"turn {i}: timestamp goes backwards")
            last_ts = parsed
    return rows


def replay(rows: list[dict], upto: Optional[int] = None) -> State:
    state = State()
    for row in rows:
        if upto is not None and int(row["turn"]) > upto:
            break
        apply(state, row)
        if (row.get("timestamp") or "").strip():
            state.as_of = row["timestamp"].strip()
    return state


def _cents(v: Any) -> Any:
    if isinstance(v, float):
        return round(v, 2)
    if isinstance(v, dict):
        return {k: _cents(x) for k, x in v.items()}
    return v


def _clean(d: dict) -> dict:
    return {k: _cents(v) for k, v in d.items() if v is not None}


def expected(rows: list[dict], name: str, upto: Optional[int] = None) -> dict:
    s = replay(rows, upto)
    profile = {
        "income": [_clean(i) for i in s.income.values()],
        "recurring_expenses": [_clean(r) for r in s.recurring.values()],
        "one_time_expenses": [_clean(o) for o in s.one_time.values()],
        "savings_goals": [_clean(g) for g in s.goals.values()],
        "overall_savings_target": _cents(s.savings_target),
        "debts": [_clean(d) for d in s.debts.values()],
        "retirement": s.retirement or None,
        "current_savings_balance": _cents(s.savings_balance),
    }
    meta = {"user_id": name, "as_of": s.as_of or "2026-01-01T00:00:00", "profile_version": 1,
            "memory_method": "full_history"}
    FinancialProfile.model_validate({"meta": meta, **profile})  # raises if the derived profile breaks the schema

    totals: dict[str, float] = {}
    for sp in s.spending:
        key = f"{sp['category']}:{sp['need_or_want']}"
        totals[key] = round(totals.get(key, 0) + sp["amount"], 2)
    today = (s.as_of or "")[:10]

    def later(d: dict) -> bool:
        return bool(today and d.get("effective_date") and d["effective_date"] > today)

    # Like the planner's budgets: every recorded item counts; effective dates only matter in the forecast.
    monthly_income = sum(i["amount"] * MONTHLY[i["frequency"]] for i in s.income.values())
    monthly_recurring = sum(r["amount"] * MONTHLY[r["frequency"]] for r in s.recurring.values())
    starting_later = [{"source": i["source"], "monthly": round(i["amount"] * MONTHLY[i["frequency"]], 2),
                       "effective_date": i["effective_date"]} for i in s.income.values() if later(i)]
    not_net = [i["source"] for i in s.income.values() if i.get("is_net") is not True]
    recurring_later = [r["name"] for r in s.recurring.values() if later(r)]
    return {
        "scenario": name,
        "turns": int(rows[-1]["turn"]) if upto is None else upto,
        "as_of": s.as_of,
        "expected_profile": profile,
        "derived": {
            "monthly_income": round(monthly_income, 2),
            "monthly_income_note": "Every recorded source, as stated (net or gross), as the planner's budgets see it.",
            "income_not_stated_as_net": not_net,
            "income_starting_later": starting_later,
            "monthly_recurring_expenses": round(monthly_recurring, 2),
            "recurring_starting_later": recurring_later,
        },
        "one_off_spending": {
            "total": round(sum(sp["amount"] for sp in s.spending), 2),
            "count": len(s.spending),
            "by_category": dict(sorted(totals.items(), key=lambda kv: -kv[1])),
        },
        "clarifications": s.clarify,
    }


def main(argv: Optional[list[str]] = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("files", nargs="*", type=Path, help="Scenario CSVs (default: every *.csv next to this script).")
    p.add_argument("--at-turn", type=int, help="Print the expected state after this turn instead of writing files.")
    args = p.parse_args(argv)
    files = args.files or sorted(HERE.glob("*.csv"))
    failed = 0
    for path in files:
        name = path.stem
        try:
            rows = load_rows(path)
            result = expected(rows, name, args.at_turn)
        except Exception as exc:  # report every broken scenario, not just the first
            print(f"FAIL {path.name}: {exc}", file=sys.stderr)
            failed += 1
            continue
        if args.at_turn:
            print(json.dumps(result, indent=2))
            continue
        out = path.with_suffix(".expected.json")
        out.write_text(json.dumps(result, indent=2) + "\n")
        d = result["derived"]
        print(f"ok   {path.name}: {result['turns']} turns, income ${d['monthly_income']:,.0f}/mo, "
              f"recurring ${d['monthly_recurring_expenses']:,.0f}/mo, {result['one_off_spending']['count']} one-off "
              f"expenses, {len(result['clarifications'])} clarifications -> {out.name}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
