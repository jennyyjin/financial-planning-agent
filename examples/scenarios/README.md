# Eval scenarios

Each scenario is one simulated user who sends a stream of diary-style messages to the agent. Every message has a ground-truth **operation**: what the agent should record, or `clarify` when it should ask a follow-up question, or `none` when nothing changes. The scenarios are for evaluating the input phase and memory (`run_episode`), and, through the final profile, the plans built from it.

```bash
python examples/scenarios/build_expected.py                       # check every scenario, write <name>.expected.json
python examples/scenarios/build_expected.py 04_goal_saver.csv --at-turn 30   # expected state after turn 30
```

`build_expected.py` replays the operations. It fails on an unknown operation, category or frequency, a change to an item that does not exist yet, or a `previous_value` that does not match the current value. It then writes the expected `FinancialProfile` (validated against `finagent.schema`, without `meta`), the totals of one-off spending, and the turns where a follow-up question is expected. Never edit `*.expected.json` by hand; change the CSV and rerun.

## Scenarios

| File | Turns | Persona | What it tests |
|---|---|---|---|
| `01_commuter_diary.csv` | 85 | Young commuter; job change, raise, rent increase. No timestamps | Routine daily spending, raise as a factor, rent change by delta, new job replacing old income, a price change to a subscription never set up |
| `02_student_loans.csv` | 59 | College senior, campus job paid weekly, money from mom, federal loan | Hours × rate income, a second income source, loan minimum set later, planned laptop bought early, cancellation, 3 receipt corrections, savings target as a percent, net pay mentioned after gross is known (`none`) |
| `03_card_overspender.csv` | 61 | 28-year-old brand strategist with two high-APR cards | Need/want traps both ways (ADHD meds "a waste", therapy "self-indulgent", renter's insurance "pointless" vs a designer bag "NEEDed for client meetings", a gym "for my mental health"); card balance updated 7 times; card paid off; payoff goal; multi-operation turns |
| `04_goal_saver.csv` | 57 | Organized 31-year-old PM saving for her wedding | 4 goals: targets changed by delta and amount, deadline moved, a goal cancelled and its money moved, a goal added mid-way; savings balance set and changed; savings target changed; a paid-off loan and a "someday" honeymoon that must not be recorded |
| `05_young_family.csv` | 54 | Exhausted parent of a toddler, partner Sam | Biweekly + semimonthly incomes, mortgage, auto loan, daycare changed twice, partner goes part-time from a future date, urgent care, a planned car repair re-quoted then paid, a 529 goal, 7 multi-operation turns |
| `06_freelancer_vague.csv` | 63 | Freelance brand designer, irregular income | **7 `clarify` turns** answered later; approximate amounts recorded without asking; project payments as savings deposits; a late payment whose amount is only in an earlier turn; quarterly taxes |
| `07_pre_retiree.csv` | 47 | 58-year-old county engineer and wife Carol | Retirement facts merged across 5 turns, contribution raised to the catch-up limit, balance after a market dip, retirement age moved 63 → 64, mortgage paid off, yearly property tax, quarterly HOA, a spouse's pension starting later |
| `08_job_loss.csv` | 62 | 35-year-old ops analyst, laid off and rehired | Income removed, severance, employer insurance → COBRA → new plan, weekly unemployment started, cut, restored and ended, subscriptions cancelled and re-added, 401k paused and resumed, new job with a future start date, 9 multi-operation turns |
| `09_long_memory.csv` | 147 | 29-year-old engineer moving from Sacramento to Seattle, May–Nov | **Memory stress test**: 13 recurring items, 2 goals and 2 debts set by turn 19, then 10+ changes that refer back 60+ turns without restating ("that climbing gym thing … back in the summer"); phone plan priced 4 times; a move (rent, utilities, car sold); a raise corrected from 3% to 4%; ~90 routine turns in between |
| `10_label_traps.csv` | 61 | Retired history teacher, formal and rambling | Amounts in words and slang ("a grand", "1.2k", "fifteen hundred", "two fifty" = $2.50 or $250 by context), 7 itemized sums, prices without purchases (`none`), refunds, 3 `clarify` turns, three-operation turns, need/want traps both ways |

## CSV format

One row per message. Columns, in order:

| Column | Meaning |
|---|---|
| `turn` | 1, 2, 3, ... A message that causes several operations gets extra rows that **repeat the turn number** with an empty `input`. |
| `timestamp` | When the message is sent, ISO (`2026-09-03T08:15:00`). Never goes backwards. Optional only in `01_commuter_diary`. |
| `input` | The user's message, exactly as the agent receives it. |
| `operation` | What the message should cause (table below). |
| `item` | Name of the income source, expense, goal or debt. Later operations on the same thing must use exactly the same name. |
| `value` | The number, read according to `value_type`. Always positive except a negative `delta`. |
| `value_type` | `amount` (default: a dollar figure), `delta` (a change, e.g. `100` or `-50`), `factor` (a multiplier, e.g. `1.02`), `percent` (savings target as a percent of income). |
| `previous_value` | Optional. The value before a change, as the user states it; checked against the replayed state. |
| `frequency` | `weekly`, `biweekly`, `semimonthly`, `monthly`, `quarterly`, `annual`. Blank for one-off spending. |
| `category` | A `finagent.schema.ExpenseCategory`: `housing`, `utilities`, `groceries`, `dining_out`, `transport`, `insurance`, `healthcare`, `subscriptions`, `fitness`, `entertainment`, `shopping`, `personal_care`, `education`, `childcare`, `travel`, `gifts_donations`, `other`. |
| `need_or_want` | `need` or `want`, judged by what the item **is**, not by how the user talks about it. Insulin the user calls "such a splurge" is a need, and a designer bag they "NEED for work" is a want. |
| `item_date` | `YYYY-MM-DD`: the expected date of a planned one-time cost, a goal's deadline, or the effective date of income or a recurring change. |
| `fields` | JSON for the extra fields of some operations (below). |
| `corrects_turn` | For `correct_expense`: the turn whose expense is being corrected. |
| `notes` | Why this is the right answer, especially for traps. **Required for `clarify`**: what the agent should ask about. |

### Operations

| Operation | Use for | Required | `fields` |
|---|---|---|---|
| `set_income` | A new or restated income source | item, value, frequency | `is_net` (bool), `replaces` (name of the income it replaces) |
| `scale_income` | A raise or pay cut on an existing source | item, value (`factor`, `delta` or `amount`) | |
| `remove_income` | Job loss, benefits ending | item | |
| `add_expense` | Spending that already happened, once | item, value, category, need_or_want | |
| `correct_expense` | "Actually that dinner was $45, not $54" | item (same as the corrected expense), value, corrects_turn | |
| `set_recurring` | A new recurring expense | item, value, frequency, category, need_or_want | `is_fixed` (bool) |
| `change_recurring` | A price change on a recurring expense (`amount` or `delta`) | item, value | `is_fixed` |
| `remove_recurring` | A cancellation | item | |
| `add_one_time` | A planned future cost (`item_date` = expected date) | item, value | |
| `change_one_time` / `remove_one_time` | It changes or is called off | item | |
| `set_goal` | A savings goal (`value` = target, `item_date` = deadline) | item | `contribution` (dollars), `contribution_frequency` (default monthly), `priority` (`high`/`medium`/`low`) |
| `change_goal` / `remove_goal` | The goal changes or is dropped | item | as `set_goal` |
| `set_debt` | A debt (`value` = balance) | item, `fields.type` | `type` (`student_loan`, `credit_card`, `auto_loan`, `mortgage`, `personal_loan`, `medical`, `other`), `apr` (percent, e.g. `24.99`), `minimum_payment` |
| `change_debt` / `remove_debt` | New balance, APR or minimum, or paid off | item | as `set_debt` |
| `set_retirement` | Retirement facts; merges into what is known | fields | `current_age`, `target_retirement_age`, `current_balance`, `monthly_contribution`, `target` |
| `set_savings_balance` | Money in savings now (`amount`, or `delta` for a deposit or withdrawal) | value | |
| `set_savings_target` | "I want to save $500 a month" or "20% of my pay" (`percent`) | value | |
| `clarify` | The message implies a change but is missing what is needed to record it, so the agent should ask. The answer comes in a later turn with the real operation. | notes | `missing` (e.g. `"amount"`) |
| `none` | No financial content, or nothing to record | | |

One-off spending (`add_expense`) is not part of `FinancialProfile`; it is reported separately as `one_off_spending`. How daily spending should feed into the profile is still a team decision.

## Conventions

These choices are used in every scenario; a grader should expect them.

- **Loan payments are recorded once, as the debt's `minimum_payment`.** The planner turns every debt minimum into a budget line, so a mortgage or car payment is not also a recurring expense. Only the escrow part of a mortgage (property tax, homeowners insurance) is a housing recurring expense.
- **A planned cost that gets paid** is `add_expense` for the actual amount plus `remove_one_time`, in the same turn. A deposit is `add_expense` plus `change_one_time` down to the remaining balance.
- **A refund or return** is a `correct_expense` on the original purchase, to the amount kept (0 for a full return).
- **One-off money coming in** (severance, a stipend, a freelance project payment, a car sale) is a `set_savings_balance` delta. There is no one-off income operation, and irregular project income is not recurring income.
- **A single unusually high bill** for something already recorded as a variable recurring estimate is `none`.
- **A raise that corrects an earlier raise** restates the amount (`scale_income` with `amount`), so the two percentages are not stacked.
- **Approximate amounts** ("like 80ish", "about $118") are recorded as given. A vague amount that would change a balance or income ("made a few hundred") is a `clarify`.

## Known limits of the format

- **One value per item.** A change that takes effect later replaces today's value straight away, with the later `effective_date`. Sam's pay in 05 and daycare in 05 keep only their last value and date.
- **Derived totals count every recorded item, as the planner's budgets do.** `derived.income_starting_later`, `recurring_starting_later` and `income_not_stated_as_net` list the caveats; for example, in 07 Carol's pension is gross and starts 2026-12-01.
- **Removals have no effective date**, so a future end (unemployment ending, a cancellation next month) is recorded on the turn it happens.
- **No semiannual frequency.** Six-monthly bills are written as yearly.
- **Goals do not track money already saved toward them.** Money from a cancelled goal just stays in the savings balance.
- **A debt-payoff goal** (03) is budgeted as savings on top of the card's minimum payment, so card repayment is partly counted twice by the planner.
