import json
from datetime import datetime
from pathlib import Path

import pytest

from finagent.extraction import ExtractionError, body_schema, extract_profile, salvage_profile, system_prompt
from finagent.llm import Message, UsageLog, scripted_model
from finagent.schema import FinancialProfile, MemoryMethod, Meta

PROFILES = Path(__file__).resolve().parents[1] / "examples" / "profiles"
NARRATIVE = json.loads((PROFILES / "narrative_profile.json").read_text())
BODY = {k: v for k, v in NARRATIVE.items() if k != "meta"}
META = Meta(user_id="u_demo", as_of=datetime(2026, 11, 2, 9, 0), profile_version=1,
            memory_method=MemoryMethod.full_history)
CONTEXT = [Message(role="user", content="Current date: 2026-11-02\n\n[1] ... User: I take home about $5,000.")]


def test_body_schema_excludes_meta():
    schema = body_schema()
    assert "meta" not in schema["properties"]
    assert "Meta" not in schema["$defs"] and "MemoryMethod" not in schema["$defs"]
    assert '"#/$defs/Meta"' not in json.dumps(schema)


def test_system_prompt_includes_schema():
    prompt = system_prompt()
    assert "{{SCHEMA}}" not in prompt
    assert '"recurring_expenses"' in prompt and '"dining_out"' in prompt


def test_extracts_valid_profile_and_sets_meta():
    model = scripted_model(json.dumps(BODY))
    log = UsageLog()
    profile = extract_profile(model, CONTEXT, META, log=log)
    assert profile == FinancialProfile.model_validate(NARRATIVE)
    assert [u.tag for u in log.records] == ["extract"]
    sent = model.calls[0]
    assert sent[0].role == "system" and sent[1:] == CONTEXT


def test_meta_from_model_is_ignored():
    reply = {**BODY, "meta": {"user_id": "someone_else", "profile_version": 99}}
    profile = extract_profile(scripted_model(json.dumps(reply)), CONTEXT, META)
    assert profile.meta == META


def test_retries_after_invalid_json():
    model = scripted_model("Sorry, here you go: {not json", f"```json\n{json.dumps(BODY)}\n```")
    log = UsageLog()
    profile = extract_profile(model, CONTEXT, META, log=log)
    assert profile.income[0].amount == 5000
    assert len(log.records) == 2
    retry = model.calls[1]
    assert retry[-2].role == "assistant" and retry[-1].role == "user"
    assert "not valid" in retry[-1].content


def test_retry_message_lists_schema_errors():
    bad = json.loads(json.dumps(BODY))
    bad["recurring_expenses"][0]["amount"] = -5
    bad["debts"][0]["bonus"] = 1
    model = scripted_model(json.dumps(bad), json.dumps(BODY))
    extract_profile(model, CONTEXT, META)
    feedback = model.calls[1][-1].content
    assert "recurring_expenses/0/amount" in feedback
    assert "debts/0/bonus" in feedback


def test_unknown_category_and_debt_type_become_other():
    odd = json.loads(json.dumps(BODY))
    odd["recurring_expenses"][0]["category"] = "rent"
    odd["debts"][0]["type"] = "payday_loan"
    model = scripted_model(json.dumps(odd))
    profile = extract_profile(model, CONTEXT, META)
    assert len(model.calls) == 1  # no retry needed
    assert profile.recurring_expenses[0].category.value == "other"
    assert profile.debts[0].type.value == "other"


def test_changes_notes_are_dropped_before_validation():
    noted = {"changes": ["[2] rent rises to 1620 from 2027-03-01: replace the old rent"], **BODY}
    model = scripted_model(json.dumps(noted))
    profile = extract_profile(model, CONTEXT, META)
    assert len(model.calls) == 1  # the extra key doesn't trigger a schema retry
    assert profile.current_savings_balance == 5000


def test_frequency_synonyms_are_mapped_and_unknown_ones_cleared():
    odd = json.loads(json.dumps(BODY))
    odd["recurring_expenses"][0]["frequency"] = "yearly"
    odd["income"][0]["frequency"] = "irregular"
    model = scripted_model(json.dumps(odd))
    profile = extract_profile(model, CONTEXT, META)
    assert len(model.calls) == 1
    assert profile.recurring_expenses[0].frequency.value == "annual"
    assert profile.income[0].frequency is None


def test_retries_after_empty_reply():
    model = scripted_model("", json.dumps(BODY))
    assert extract_profile(model, CONTEXT, META).current_savings_balance == 5000


def test_gives_up_after_max_retries():
    model = scripted_model("nope", "still nope", "nope again", json.dumps(BODY))
    log = UsageLog()
    with pytest.raises(ExtractionError, match="3 attempts"):
        extract_profile(model, CONTEXT, META, log=log, max_retries=2)
    assert len(log.records) == 3


def test_missing_fields_default_rather_than_fail():
    # Missing optional keys are filled with schema defaults; the completeness check (step 4) catches gaps.
    profile = extract_profile(scripted_model(json.dumps({"income": [{"source": "Job"}]})), CONTEXT, META)
    assert profile.income[0].amount is None and profile.recurring_expenses == []


def test_keeps_partial_profile_when_retries_keep_failing_schema():
    bad = json.loads(json.dumps(BODY))
    bad["recurring_expenses"][0]["amount"] = -5  # invalid on every attempt
    bad["current_savings_balance"] = "lots"
    model = scripted_model(*[json.dumps(bad)] * 3)
    profile = extract_profile(model, CONTEXT, META, max_retries=2)
    assert len(model.calls) == 3  # the model still gets its retries first
    assert profile.recurring_expenses[0].amount is None  # only the bad field is cleared
    assert len(profile.recurring_expenses) == len(BODY["recurring_expenses"])
    assert profile.current_savings_balance is None  # unknown, so the completeness check asks again
    assert profile.income[0].amount == 5000


def test_salvage_drops_item_when_field_cannot_be_null():
    bad = json.loads(json.dumps(BODY))
    bad["recurring_expenses"][0] = "not an item"
    profile = salvage_profile(bad, META)
    assert profile is not None
    assert len(profile.recurring_expenses) == len(BODY["recurring_expenses"]) - 1


def test_near_json_with_trailing_commas_and_comments_parses():
    text = json.dumps(BODY, indent=2)
    text = text.replace('"income": [', '"income": [  // take-home pay', 1)
    text = text[: text.rindex("}")] + ",\n}"
    profile = extract_profile(scripted_model(text), CONTEXT, META)
    assert profile.income[0].amount == 5000


def test_salvage_removes_unknown_keys_but_keeps_the_item():
    bad = json.loads(json.dumps(BODY))
    bad["one_time_expenses"] = [{"name": "Gift", "amount": 100, "date": "2027-01-01", "need_or_want": "both"}]
    model = scripted_model(*[json.dumps(bad)] * 3)
    profile = extract_profile(model, CONTEXT, META)
    assert [(o.name, o.amount, o.need_or_want) for o in profile.one_time_expenses] == [("Gift", 100, None)]


def test_retry_after_unparseable_reply_asks_for_short_changes():
    model = scripted_model('{"changes": ["[1] ...", ', json.dumps(BODY))
    extract_profile(model, CONTEXT, META)
    assert "empty `changes` list" in model.calls[1][-1].content
