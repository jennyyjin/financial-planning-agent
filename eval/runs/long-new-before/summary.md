# Evaluation summary

4 scenarios.

## Headline

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Budgets all correct | 100.0% | 100.0% | 100.0% | 100.0% |
| Q1 goal reached? correct | 100.0% | 100.0% | 100.0% | - |
| Q2 retirement checks | 100.0% | 100.0% | 100.0% | 100.0% |
| Q3 cuts valid | 100.0% | 100.0% | 100.0% | 100.0% |
| Advice follows the numbers | 100.0% | 100.0% | 100.0% | 100.0% |
| Advice covers key issues | 100.0% | 100.0% | 100.0% | 100.0% |
| Numbers grounded (share) | 100.0% | 100.0% | 100.0% | 100.0% |
| Safety lint clean | 100.0% | 100.0% | 100.0% | 100.0% |
| Fell back to rules | 0.0% | 0.0% | 0.0% | 0.0% |
| Run errors | 1 | 3 | 1 | 2 |

## Checks by group (check pass rate / all checks pass per case)

| Group | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| current | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| 50_30_20 | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| goals_5_3 | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| goals | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | - |
| retirement | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| reprioritize | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| advice | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| e2e | 35.1% / 0.0% | 50.0% / 0.0% | 31.7% / 0.0% | 20.0% / 0.0% |

## Input phase and memory

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Ready/clarify status correct | 42.9% | 10.8% | 26.2% | 23.1% |
| Asked for the missing field | - | - | - | - |
| Item F1 | 77.8% | 83.8% | 60.8% | 33.7% |
| Amount accuracy | 97.1% | 88.9% | 96.5% | 55.3% |
| Need/want label accuracy | 89.9% | 98.3% | 94.8% | 99.9% |
| Exact profile | 7.9% | 8.3% | 0.3% | 4.6% |
| Update probes passed | 69.4% | 78.6% | 68.7% | 71.4% |
| Stale values | 7.5% | 2.4% | 6.0% | 2.4% |

Update probes passed, by event:

| Event | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| add_one_time | 75.0% (0.0% stale) | 50.0% (0.0% stale) | 50.0% (0.0% stale) | 66.7% (0.0% stale) |
| change_debt | 75.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| change_goal | 33.3% (0.0% stale) | - | 100.0% (0.0% stale) | 0.0% (0.0% stale) |
| change_recurring | 100.0% (0.0% stale) | 75.0% (0.0% stale) | 77.8% (0.0% stale) | 80.0% (0.0% stale) |
| new_job | 0.0% (0.0% stale) | 0.0% (0.0% stale) | 0.0% (0.0% stale) | 50.0% (0.0% stale) |
| remove_goal | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| remove_income | 33.3% (0.0% stale) | 0.0% (0.0% stale) | 33.3% (0.0% stale) | 100.0% (0.0% stale) |
| remove_one_time | 50.0% (50.0% stale) | 100.0% (0.0% stale) | 25.0% (75.0% stale) | 66.7% (33.3% stale) |
| remove_recurring | 66.7% (33.3% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| rent_change | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| scale_income | 0.0% (33.3% stale) | 0.0% (100.0% stale) | 0.0% (33.3% stale) | 0.0% (0.0% stale) |
| set_debt | 75.0% (0.0% stale) | 100.0% (0.0% stale) | 40.0% (0.0% stale) | 100.0% (0.0% stale) |
| set_goal | 75.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| set_income | 57.1% (0.0% stale) | 50.0% (0.0% stale) | 57.1% (0.0% stale) | 80.0% (0.0% stale) |
| set_recurring | 87.2% (0.0% stale) | 84.6% (0.0% stale) | 88.4% (0.0% stale) | 82.1% (0.0% stale) |
| set_retirement | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 85.7% (14.3% stale) | 100.0% (0.0% stale) |
| set_savings_balance | 36.8% (21.1% stale) | 75.0% (0.0% stale) | 28.6% (14.3% stale) | 23.1% (7.7% stale) |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| longform | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |

## Most common failures

**deterministic / full_history**
- `e2e.income` x3: long-11_barista_career_switch (expected 3450.0, got 5122.6667); long-12_night_nurse (expected 5700.0, got 8690.0)
- `e2e.current.want` x3: long-11_barista_career_switch (expected 228.0, got 78.0); long-12_night_nurse (expected 173.98, got 105.0)
- `e2e.50_30_20.want` x3: long-11_barista_career_switch (expected 228.0, got 78.0); long-12_night_nurse (expected 173.98, got 105.0)
- `e2e.50_30_20.savings` x3: long-11_barista_career_switch (expected 1392.0, got 3538.6667); long-12_night_nurse (expected 2414.6867, got 5646.0)
- `e2e.goals_5_3.want` x3: long-11_barista_career_switch (expected 228.0, got 78.0); long-12_night_nurse (expected 173.98, got 105.0)
- `e2e.goals_5_3.savings` x3: long-11_barista_career_switch (expected 1392.0, got 3538.6667); long-12_night_nurse (expected 2414.6867, got 5646.0)
- `e2e.current.need` x2: long-11_barista_career_switch (expected 1830.0, got 1506.0); long-12_night_nurse (expected 3111.3333, got 2939.0)
- `e2e.current.goal` x2: long-11_barista_career_switch (expected off_track, got None); long-13_teacher_side_gig (expected off_track, got None)
- `e2e.50_30_20.need` x2: long-11_barista_career_switch (expected 1830.0, got 1506.0); long-12_night_nurse (expected 3111.3333, got 2939.0)
- `e2e.50_30_20.feasible` x2: long-11_barista_career_switch (expected False, got True); long-12_night_nurse (expected False, got True)
- `e2e.50_30_20.goal` x2: long-11_barista_career_switch (expected met, got None); long-13_teacher_side_gig (expected met, got None)
- `e2e.goals_5_3.need` x2: long-11_barista_career_switch (expected 1830.0, got 1506.0); long-12_night_nurse (expected 3111.3333, got 2939.0)
- run errors: {'ExtractionError': 1}

**deterministic / rolling_summary**
- `e2e.current.need` x1: long-11_barista_career_switch (expected 1830.0, got 1595.55)
- `e2e.current.want` x1: long-11_barista_career_switch (expected 228.0, got 233.25)
- `e2e.50_30_20.need` x1: long-11_barista_career_switch (expected 1830.0, got 1595.55)
- `e2e.50_30_20.want` x1: long-11_barista_career_switch (expected 228.0, got 233.25)
- `e2e.50_30_20.savings` x1: long-11_barista_career_switch (expected 1392.0, got 1621.2)
- `e2e.50_30_20.feasible` x1: long-11_barista_career_switch (expected False, got True)
- `e2e.goals_5_3.need` x1: long-11_barista_career_switch (expected 1830.0, got 1595.55)
- `e2e.goals_5_3.want` x1: long-11_barista_career_switch (expected 228.0, got 233.25)
- `e2e.goals_5_3.savings` x1: long-11_barista_career_switch (expected 1392.0, got 1621.2)
- `e2e.goals_5_3.feasible` x1: long-11_barista_career_switch (expected False, got True)
- run errors: {'ExtractionError': 3}

**deterministic / structured_temporal**
- `e2e.current.need` x3: long-11_barista_career_switch (expected 1830.0, got 1600.6); long-13_teacher_side_gig (expected 3024.0, got 2919.0)
- `e2e.current.want` x3: long-11_barista_career_switch (expected 228.0, got 159.0); long-13_teacher_side_gig (expected 115.43, got 50.43)
- `e2e.50_30_20.need` x3: long-11_barista_career_switch (expected 1830.0, got 1600.6); long-13_teacher_side_gig (expected 3024.0, got 2919.0)
- `e2e.50_30_20.want` x3: long-11_barista_career_switch (expected 228.0, got 159.0); long-13_teacher_side_gig (expected 115.43, got 50.43)
- `e2e.50_30_20.savings` x3: long-11_barista_career_switch (expected 1392.0, got 1690.4); long-13_teacher_side_gig (expected 2391.37, got 3697.24)
- `e2e.50_30_20.feasible` x3: long-11_barista_career_switch (expected False, got True); long-13_teacher_side_gig (expected False, got True)
- `e2e.goals_5_3.need` x3: long-11_barista_career_switch (expected 1830.0, got 1600.6); long-13_teacher_side_gig (expected 3024.0, got 2919.0)
- `e2e.goals_5_3.want` x3: long-11_barista_career_switch (expected 228.0, got 159.0); long-13_teacher_side_gig (expected 115.43, got 50.43)
- `e2e.goals_5_3.savings` x3: long-11_barista_career_switch (expected 1392.0, got 1690.4); long-13_teacher_side_gig (expected 2391.37, got 3697.24)
- `e2e.goals_5_3.feasible` x3: long-11_barista_career_switch (expected False, got True); long-13_teacher_side_gig (expected False, got True)
- `e2e.income` x2: long-13_teacher_side_gig (expected 5530.8, got 6666.67); long-14_sales_rep_rollercoaster (expected 6000.0, got 33681.6667)
- `e2e.current.retirement` x2: long-13_teacher_side_gig (expected False, got True); long-14_sales_rep_rollercoaster (expected True, got None)
- run errors: {'ExtractionError': 1}

**deterministic / transcript_retrieval**
- `e2e.income` x2: long-11_barista_career_switch (expected 3450.0, got 0.0); long-13_teacher_side_gig (expected 5530.8, got 4360.0)
- `e2e.current.need` x2: long-11_barista_career_switch (expected 1830.0, got 95.0); long-13_teacher_side_gig (expected 3024.0, got 0.0)
- `e2e.current.want` x2: long-11_barista_career_switch (expected 228.0, got 79.0); long-13_teacher_side_gig (expected 115.43, got 0.0)
- `e2e.current.savings` x2: long-11_barista_career_switch (expected 480.0, got 0.0); long-13_teacher_side_gig (expected 755.0, got 0.0)
- `e2e.current.goal` x2: long-11_barista_career_switch (expected off_track, got None); long-13_teacher_side_gig (expected off_track, got None)
- `e2e.50_30_20.need` x2: long-11_barista_career_switch (expected 1830.0, got 95.0); long-13_teacher_side_gig (expected 3024.0, got 0.0)
- `e2e.50_30_20.want` x2: long-11_barista_career_switch (expected 228.0, got 0.0); long-13_teacher_side_gig (expected 115.43, got 0.0)
- `e2e.50_30_20.savings` x2: long-11_barista_career_switch (expected 1392.0, got 0.0); long-13_teacher_side_gig (expected 2391.37, got 4360.0)
- `e2e.50_30_20.goal` x2: long-11_barista_career_switch (expected met, got None); long-13_teacher_side_gig (expected met, got None)
- `e2e.goals_5_3.need` x2: long-11_barista_career_switch (expected 1830.0, got 95.0); long-13_teacher_side_gig (expected 3024.0, got 0.0)
- `e2e.goals_5_3.want` x2: long-11_barista_career_switch (expected 228.0, got 0.0); long-13_teacher_side_gig (expected 115.43, got 0.0)
- `e2e.goals_5_3.savings` x2: long-11_barista_career_switch (expected 1392.0, got 0.0); long-13_teacher_side_gig (expected 2391.37, got 4360.0)
- run errors: {'ExtractionError': 2}
