# Evaluation summary

4 scenarios.

## Headline

| Metric | deterministic / transcript_retrieval |
|---|---|
| Budgets all correct | 100.0% |
| Q1 goal reached? correct | 100.0% |
| Q2 retirement checks | 100.0% |
| Q3 cuts valid | 100.0% |
| Advice follows the numbers | 100.0% |
| Advice covers key issues | 100.0% |
| Numbers grounded (share) | 100.0% |
| Safety lint clean | 100.0% |
| Fell back to rules | 0.0% |
| Run errors | 0 |

## Checks by group (check pass rate / all checks pass per case)

| Group | deterministic / transcript_retrieval |
|---|---|
| current | 100.0% / 100.0% |
| 50_30_20 | 100.0% / 100.0% |
| goals_5_3 | 100.0% / 100.0% |
| goals | 100.0% / 100.0% |
| retirement | 100.0% / 100.0% |
| reprioritize | 100.0% / 100.0% |
| advice | 100.0% / 100.0% |
| e2e | 29.9% / 0.0% |

## Input phase and memory

| Metric | deterministic / transcript_retrieval |
|---|---|
| Ready/clarify status correct | 14.8% |
| Asked for the missing field | - |
| Item F1 | 73.1% |
| Amount accuracy | 72.9% |
| Need/want label accuracy | 97.9% |
| Exact profile | 8.1% |
| Update probes passed | 73.9% |
| Stale values | 3.8% |

Update probes passed, by event:

| Event | deterministic / transcript_retrieval |
|---|---|
| add_one_time | 80.0% (0.0% stale) |
| change_debt | 80.0% (0.0% stale) |
| change_goal | 25.0% (25.0% stale) |
| change_recurring | 90.9% (0.0% stale) |
| new_job | 50.0% (0.0% stale) |
| remove_goal | 100.0% (0.0% stale) |
| remove_income | 75.0% (0.0% stale) |
| remove_one_time | 0.0% (100.0% stale) |
| remove_recurring | 90.9% (9.1% stale) |
| rent_change | 100.0% (0.0% stale) |
| scale_income | 50.0% (0.0% stale) |
| set_debt | 57.1% (0.0% stale) |
| set_goal | 66.7% (0.0% stale) |
| set_income | 88.9% (0.0% stale) |
| set_recurring | 88.7% (0.0% stale) |
| set_retirement | 87.5% (0.0% stale) |
| set_savings_balance | 40.7% (0.0% stale) |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | deterministic / transcript_retrieval |
|---|---|
| longform | 0.0% · -/-/- |

## Most common failures

**deterministic / transcript_retrieval**
- `e2e.income` x4: long-11_barista_career_switch (expected 3450.0, got 0.0); long-12_night_nurse (expected 5700.0, got 6023.0)
- `e2e.current.need` x4: long-11_barista_career_switch (expected 1830.0, got 1498.15); long-12_night_nurse (expected 3111.3333, got 2080.0)
- `e2e.current.want` x4: long-11_barista_career_switch (expected 228.0, got 79.0); long-12_night_nurse (expected 173.98, got 186.99)
- `e2e.50_30_20.need` x4: long-11_barista_career_switch (expected 1830.0, got 1498.15); long-12_night_nurse (expected 3111.3333, got 2080.0)
- `e2e.50_30_20.want` x4: long-11_barista_career_switch (expected 228.0, got 0.0); long-12_night_nurse (expected 173.98, got 186.99)
- `e2e.50_30_20.savings` x4: long-11_barista_career_switch (expected 1392.0, got 0.0); long-12_night_nurse (expected 2414.6867, got 3756.01)
- `e2e.goals_5_3.need` x4: long-11_barista_career_switch (expected 1830.0, got 1498.15); long-12_night_nurse (expected 3111.3333, got 2080.0)
- `e2e.goals_5_3.want` x4: long-11_barista_career_switch (expected 228.0, got 0.0); long-12_night_nurse (expected 173.98, got 186.99)
- `e2e.goals_5_3.savings` x4: long-11_barista_career_switch (expected 1392.0, got 0.0); long-12_night_nurse (expected 2414.6867, got 3756.01)
- `e2e.current.goal` x3: long-11_barista_career_switch (expected off_track, got None); long-13_teacher_side_gig (expected off_track, got None)
- `e2e.50_30_20.goal` x3: long-11_barista_career_switch (expected met, got None); long-13_teacher_side_gig (expected met, got None)
- `e2e.goals_5_3.goal` x3: long-11_barista_career_switch (expected met, got None); long-13_teacher_side_gig (expected met, got None)
