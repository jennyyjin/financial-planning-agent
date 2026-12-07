# Evaluation summary

4 scenarios.

## Headline

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Budgets all correct | 100.0% | 100.0% | 100.0% | 100.0% |
| Q1 goal reached? correct | 100.0% | 100.0% | 100.0% | 100.0% |
| Q2 retirement checks | 100.0% | 100.0% | 100.0% | 100.0% |
| Q3 cuts valid | 100.0% | 100.0% | 100.0% | 100.0% |
| Advice follows the numbers | 100.0% | 100.0% | 100.0% | 100.0% |
| Advice covers key issues | 100.0% | 100.0% | 100.0% | 100.0% |
| Numbers grounded (share) | 100.0% | 100.0% | 100.0% | 100.0% |
| Safety lint clean | 100.0% | 100.0% | 100.0% | 100.0% |
| Fell back to rules | 0.0% | 0.0% | 0.0% | 0.0% |
| Run errors | 0 | 0 | 0 | 0 |

## Checks by group (check pass rate / all checks pass per case)

| Group | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| current | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| 50_30_20 | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| goals_5_3 | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| goals | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| retirement | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| reprioritize | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| advice | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| e2e | 39.0% / 0.0% | 45.5% / 0.0% | 42.9% / 0.0% | 14.3% / 0.0% |

## Input phase and memory

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Ready/clarify status correct | 50.8% | 31.2% | 31.4% | 13.2% |
| Asked for the missing field | - | - | - | - |
| Item F1 | 60.5% | 73.2% | 59.0% | 33.6% |
| Amount accuracy | 88.7% | 89.1% | 91.6% | 71.4% |
| Need/want label accuracy | 95.0% | 95.4% | 94.6% | 99.7% |
| Exact profile | 4.5% | 3.6% | 2.4% | 3.6% |
| Update probes passed | 66.3% | 73.4% | 73.4% | 75.5% |
| Stale values | 5.4% | 7.1% | 6.0% | 2.2% |

Update probes passed, by event:

| Event | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| add_one_time | 60.0% (0.0% stale) | 60.0% (0.0% stale) | 80.0% (0.0% stale) | 80.0% (0.0% stale) |
| change_debt | 80.0% (0.0% stale) | 80.0% (0.0% stale) | 50.0% (0.0% stale) | 90.0% (0.0% stale) |
| change_goal | 25.0% (0.0% stale) | 75.0% (0.0% stale) | 50.0% (0.0% stale) | 50.0% (0.0% stale) |
| change_recurring | 72.7% (0.0% stale) | 90.9% (0.0% stale) | 90.9% (0.0% stale) | 90.9% (0.0% stale) |
| new_job | 50.0% (0.0% stale) | 50.0% (0.0% stale) | 75.0% (0.0% stale) | 75.0% (0.0% stale) |
| remove_goal | 100.0% (0.0% stale) | 66.7% (33.3% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| remove_income | 100.0% (0.0% stale) | 75.0% (0.0% stale) | 75.0% (0.0% stale) | 75.0% (0.0% stale) |
| remove_one_time | 0.0% (100.0% stale) | 20.0% (80.0% stale) | 0.0% (100.0% stale) | 40.0% (60.0% stale) |
| remove_recurring | 81.8% (18.2% stale) | 54.5% (45.5% stale) | 81.8% (18.2% stale) | 100.0% (0.0% stale) |
| rent_change | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 75.0% (0.0% stale) |
| scale_income | 0.0% (50.0% stale) | 25.0% (25.0% stale) | 25.0% (0.0% stale) | 25.0% (0.0% stale) |
| set_debt | 71.4% (0.0% stale) | 42.9% (0.0% stale) | 28.6% (0.0% stale) | 71.4% (0.0% stale) |
| set_goal | 83.3% (0.0% stale) | 66.7% (0.0% stale) | 83.3% (0.0% stale) | 66.7% (0.0% stale) |
| set_income | 88.9% (0.0% stale) | 66.7% (0.0% stale) | 77.8% (0.0% stale) | 88.9% (0.0% stale) |
| set_recurring | 72.6% (0.0% stale) | 91.9% (0.0% stale) | 90.3% (0.0% stale) | 91.9% (0.0% stale) |
| set_retirement | 87.5% (0.0% stale) | 87.5% (12.5% stale) | 87.5% (0.0% stale) | 75.0% (0.0% stale) |
| set_savings_balance | 37.0% (3.7% stale) | 55.6% (3.7% stale) | 51.9% (14.8% stale) | 29.6% (3.7% stale) |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| longform | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |

## Most common failures

**deterministic / full_history**
- `e2e.current.want` x4: long-11_barista_career_switch (expected 228.0, got 78.0); long-12_night_nurse (expected 173.98, got 0.0)
- `e2e.50_30_20.want` x4: long-11_barista_career_switch (expected 228.0, got 78.0); long-12_night_nurse (expected 173.98, got 0.0)
- `e2e.50_30_20.savings` x4: long-11_barista_career_switch (expected 1392.0, got 1931.0); long-12_night_nurse (expected 2414.6867, got 6262.0)
- `e2e.goals_5_3.want` x4: long-11_barista_career_switch (expected 228.0, got 78.0); long-12_night_nurse (expected 173.98, got 0.0)
- `e2e.goals_5_3.savings` x4: long-11_barista_career_switch (expected 1392.0, got 1931.0); long-12_night_nurse (expected 2414.6867, got 6262.0)
- `e2e.current.need` x3: long-11_barista_career_switch (expected 1830.0, got 1441.0); long-12_night_nurse (expected 3111.3333, got 2428.0)
- `e2e.50_30_20.need` x3: long-11_barista_career_switch (expected 1830.0, got 1441.0); long-12_night_nurse (expected 3111.3333, got 2428.0)
- `e2e.50_30_20.feasible` x3: long-11_barista_career_switch (expected False, got True); long-12_night_nurse (expected False, got True)
- `e2e.goals_5_3.need` x3: long-11_barista_career_switch (expected 1830.0, got 1441.0); long-12_night_nurse (expected 3111.3333, got 2428.0)
- `e2e.goals_5_3.feasible` x2: long-11_barista_career_switch (expected False, got True); long-14_sales_rep_rollercoaster (expected False, got True)
- `e2e.income` x2: long-12_night_nurse (expected 5700.0, got 8690.0); long-13_teacher_side_gig (expected 5530.8, got 3285.0)
- `e2e.current.goal` x2: long-13_teacher_side_gig (expected off_track, got None); long-14_sales_rep_rollercoaster (expected off_track, got None)

**deterministic / rolling_summary**
- `e2e.current.want` x4: long-11_barista_career_switch (expected 228.0, got 305.1); long-12_night_nurse (expected 173.98, got 201.98)
- `e2e.50_30_20.want` x4: long-11_barista_career_switch (expected 228.0, got 305.1); long-12_night_nurse (expected 173.98, got 201.98)
- `e2e.50_30_20.savings` x4: long-11_barista_career_switch (expected 1392.0, got 1003.06); long-12_night_nurse (expected 2414.6867, got 2035.72)
- `e2e.goals_5_3.want` x4: long-11_barista_career_switch (expected 228.0, got 305.1); long-12_night_nurse (expected 173.98, got 201.98)
- `e2e.goals_5_3.savings` x4: long-11_barista_career_switch (expected 1392.0, got 1003.06); long-12_night_nurse (expected 2414.6867, got 2035.72)
- `e2e.current.need` x3: long-11_barista_career_switch (expected 1830.0, got 2141.84); long-12_night_nurse (expected 3111.3333, got 3462.3)
- `e2e.50_30_20.need` x3: long-11_barista_career_switch (expected 1830.0, got 2141.84); long-12_night_nurse (expected 3111.3333, got 3462.3)
- `e2e.goals_5_3.need` x3: long-11_barista_career_switch (expected 1830.0, got 2141.84); long-12_night_nurse (expected 3111.3333, got 3462.3)
- `e2e.goals_5_3.feasible` x2: long-12_night_nurse (expected True, got False); long-13_teacher_side_gig (expected False, got True)
- `e2e.current.goal` x2: long-13_teacher_side_gig (expected off_track, got None); long-14_sales_rep_rollercoaster (expected off_track, got None)
- `e2e.50_30_20.goal` x2: long-13_teacher_side_gig (expected met, got None); long-14_sales_rep_rollercoaster (expected off_track, got None)
- `e2e.goals_5_3.goal` x2: long-13_teacher_side_gig (expected met, got None); long-14_sales_rep_rollercoaster (expected met, got None)

**deterministic / structured_temporal**
- `e2e.current.need` x4: long-11_barista_career_switch (expected 1830.0, got 307.95); long-12_night_nurse (expected 3111.3333, got 1384.3)
- `e2e.50_30_20.need` x4: long-11_barista_career_switch (expected 1830.0, got 307.95); long-12_night_nurse (expected 3111.3333, got 1384.3)
- `e2e.50_30_20.savings` x4: long-11_barista_career_switch (expected 1392.0, got 2836.01); long-12_night_nurse (expected 2414.6867, got 4315.7)
- `e2e.goals_5_3.need` x4: long-11_barista_career_switch (expected 1830.0, got 307.95); long-12_night_nurse (expected 3111.3333, got 1384.3)
- `e2e.goals_5_3.savings` x4: long-11_barista_career_switch (expected 1392.0, got 2836.01); long-12_night_nurse (expected 2414.6867, got 4315.7)
- `e2e.50_30_20.feasible` x3: long-11_barista_career_switch (expected False, got True); long-12_night_nurse (expected False, got True)
- `e2e.current.want` x3: long-12_night_nurse (expected 173.98, got 0.0); long-13_teacher_side_gig (expected 115.43, got 0.0)
- `e2e.50_30_20.want` x3: long-12_night_nurse (expected 173.98, got 0.0); long-13_teacher_side_gig (expected 115.43, got 0.0)
- `e2e.goals_5_3.want` x3: long-12_night_nurse (expected 173.98, got 0.0); long-13_teacher_side_gig (expected 115.43, got 0.0)
- `e2e.goals_5_3.feasible` x2: long-11_barista_career_switch (expected False, got True); long-14_sales_rep_rollercoaster (expected False, got True)
- `e2e.current.retirement` x2: long-12_night_nurse (expected True, got None); long-13_teacher_side_gig (expected False, got True)
- `e2e.50_30_20.goal` x2: long-13_teacher_side_gig (expected met, got None); long-14_sales_rep_rollercoaster (expected off_track, got met)

**deterministic / transcript_retrieval**
- `e2e.current.need` x4: long-11_barista_career_switch (expected 1830.0, got 95.0); long-12_night_nurse (expected 3111.3333, got 253.5)
- `e2e.current.want` x4: long-11_barista_career_switch (expected 228.0, got 150.0); long-12_night_nurse (expected 173.98, got 0.0)
- `e2e.current.savings` x4: long-11_barista_career_switch (expected 480.0, got 0.0); long-12_night_nurse (expected 300.0, got 0.0)
- `e2e.50_30_20.need` x4: long-11_barista_career_switch (expected 1830.0, got 95.0); long-12_night_nurse (expected 3111.3333, got 253.5)
- `e2e.50_30_20.want` x4: long-11_barista_career_switch (expected 228.0, got 0.0); long-12_night_nurse (expected 173.98, got 0.0)
- `e2e.50_30_20.savings` x4: long-11_barista_career_switch (expected 1392.0, got 0.0); long-12_night_nurse (expected 2414.6867, got 5386.5)
- `e2e.goals_5_3.need` x4: long-11_barista_career_switch (expected 1830.0, got 95.0); long-12_night_nurse (expected 3111.3333, got 253.5)
- `e2e.goals_5_3.want` x4: long-11_barista_career_switch (expected 228.0, got 0.0); long-12_night_nurse (expected 173.98, got 0.0)
- `e2e.goals_5_3.savings` x4: long-11_barista_career_switch (expected 1392.0, got 0.0); long-12_night_nurse (expected 2414.6867, got 5386.5)
- `e2e.income` x3: long-11_barista_career_switch (expected 3450.0, got 0.0); long-13_teacher_side_gig (expected 5530.8, got 5166.67)
- `e2e.current.goal` x3: long-11_barista_career_switch (expected off_track, got None); long-13_teacher_side_gig (expected off_track, got None)
- `e2e.50_30_20.goal` x3: long-11_barista_career_switch (expected met, got None); long-13_teacher_side_gig (expected met, got None)
