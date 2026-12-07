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
| e2e | 27.3% / 0.0% |

## Input phase and memory

| Metric | deterministic / transcript_retrieval |
|---|---|
| Ready/clarify status correct | 13.6% |
| Asked for the missing field | - |
| Item F1 | 71.1% |
| Amount accuracy | 66.4% |
| Need/want label accuracy | 99.9% |
| Exact profile | 6.1% |
| Update probes passed | 73.9% |
| Stale values | 2.7% |

Update probes passed, by event:

| Event | deterministic / transcript_retrieval |
|---|---|
| add_one_time | 80.0% (0.0% stale) |
| change_debt | 80.0% (0.0% stale) |
| change_goal | 50.0% (0.0% stale) |
| change_recurring | 81.8% (9.1% stale) |
| new_job | 50.0% (0.0% stale) |
| remove_goal | 100.0% (0.0% stale) |
| remove_income | 100.0% (0.0% stale) |
| remove_one_time | 20.0% (80.0% stale) |
| remove_recurring | 100.0% (0.0% stale) |
| rent_change | 100.0% (0.0% stale) |
| scale_income | 0.0% (0.0% stale) |
| set_debt | 57.1% (0.0% stale) |
| set_goal | 83.3% (0.0% stale) |
| set_income | 88.9% (0.0% stale) |
| set_recurring | 87.1% (0.0% stale) |
| set_retirement | 87.5% (0.0% stale) |
| set_savings_balance | 37.0% (0.0% stale) |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | deterministic / transcript_retrieval |
|---|---|
| longform | 0.0% · -/-/- |

## Most common failures

**deterministic / transcript_retrieval**
- `e2e.current.need` x4: long-11_barista_career_switch (expected 1830.0, got 1212.95); long-12_night_nurse (expected 3111.3333, got 2275.85)
- `e2e.current.savings` x4: long-11_barista_career_switch (expected 480.0, got 50.0); long-12_night_nurse (expected 300.0, got 350.0)
- `e2e.50_30_20.need` x4: long-11_barista_career_switch (expected 1830.0, got 1212.95); long-12_night_nurse (expected 3111.3333, got 2275.85)
- `e2e.50_30_20.savings` x4: long-11_barista_career_switch (expected 1392.0, got 2149.05); long-12_night_nurse (expected 2414.6867, got 3572.15)
- `e2e.goals_5_3.need` x4: long-11_barista_career_switch (expected 1830.0, got 1212.95); long-12_night_nurse (expected 3111.3333, got 2275.85)
- `e2e.goals_5_3.savings` x4: long-11_barista_career_switch (expected 1392.0, got 2149.05); long-12_night_nurse (expected 2414.6867, got 3572.15)
- `e2e.current.want` x3: long-11_barista_career_switch (expected 228.0, got 88.0); long-13_teacher_side_gig (expected 115.43, got 65.0)
- `e2e.current.goal` x3: long-11_barista_career_switch (expected off_track, got None); long-13_teacher_side_gig (expected off_track, got None)
- `e2e.50_30_20.want` x3: long-11_barista_career_switch (expected 228.0, got 88.0); long-13_teacher_side_gig (expected 115.43, got 65.0)
- `e2e.50_30_20.feasible` x3: long-11_barista_career_switch (expected False, got True); long-12_night_nurse (expected False, got True)
- `e2e.50_30_20.goal` x3: long-11_barista_career_switch (expected met, got None); long-13_teacher_side_gig (expected met, got None)
- `e2e.goals_5_3.want` x3: long-11_barista_career_switch (expected 228.0, got 88.0); long-13_teacher_side_gig (expected 115.43, got 65.0)
