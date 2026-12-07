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
| Run errors | 0 | 0 | 0 | 0 |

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
| e2e | 42.9% / 0.0% | 39.0% / 0.0% | 42.9% / 0.0% | 11.7% / 0.0% |

## Input phase and memory

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Ready/clarify status correct | 57.1% | 36.8% | 49.4% | 13.6% |
| Asked for the missing field | - | - | - | - |
| Item F1 | 67.2% | 73.3% | 77.8% | 29.2% |
| Amount accuracy | 87.8% | 85.0% | 96.3% | 77.6% |
| Need/want label accuracy | 97.1% | 94.0% | 95.7% | 98.8% |
| Exact profile | 6.3% | 5.7% | 4.3% | 4.3% |
| Update probes passed | 70.7% | 71.2% | 72.8% | 72.8% |
| Stale values | 6.5% | 7.1% | 5.4% | 2.2% |

Update probes passed, by event:

| Event | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| add_one_time | 80.0% (0.0% stale) | 80.0% (0.0% stale) | 80.0% (0.0% stale) | 60.0% (0.0% stale) |
| change_debt | 80.0% (0.0% stale) | 70.0% (0.0% stale) | 60.0% (0.0% stale) | 80.0% (0.0% stale) |
| change_goal | 25.0% (25.0% stale) | 50.0% (25.0% stale) | 50.0% (0.0% stale) | 25.0% (0.0% stale) |
| change_recurring | 90.9% (0.0% stale) | 81.8% (0.0% stale) | 90.9% (0.0% stale) | 90.9% (0.0% stale) |
| new_job | 100.0% (0.0% stale) | 25.0% (0.0% stale) | 75.0% (0.0% stale) | 75.0% (0.0% stale) |
| remove_goal | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| remove_income | 100.0% (0.0% stale) | 75.0% (0.0% stale) | 75.0% (0.0% stale) | 75.0% (0.0% stale) |
| remove_one_time | 0.0% (100.0% stale) | 20.0% (80.0% stale) | 0.0% (100.0% stale) | 20.0% (80.0% stale) |
| remove_recurring | 63.6% (36.4% stale) | 63.6% (36.4% stale) | 72.7% (18.2% stale) | 100.0% (0.0% stale) |
| rent_change | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 75.0% (0.0% stale) |
| scale_income | 50.0% (25.0% stale) | 0.0% (25.0% stale) | 25.0% (0.0% stale) | 25.0% (0.0% stale) |
| set_debt | 57.1% (0.0% stale) | 42.9% (0.0% stale) | 42.9% (0.0% stale) | 71.4% (0.0% stale) |
| set_goal | 66.7% (0.0% stale) | 66.7% (0.0% stale) | 83.3% (0.0% stale) | 83.3% (0.0% stale) |
| set_income | 88.9% (0.0% stale) | 66.7% (0.0% stale) | 77.8% (0.0% stale) | 88.9% (0.0% stale) |
| set_recurring | 79.0% (0.0% stale) | 90.3% (0.0% stale) | 90.3% (0.0% stale) | 87.1% (0.0% stale) |
| set_retirement | 87.5% (0.0% stale) | 87.5% (0.0% stale) | 87.5% (0.0% stale) | 87.5% (0.0% stale) |
| set_savings_balance | 40.7% (3.7% stale) | 51.9% (11.1% stale) | 44.4% (11.1% stale) | 29.6% (0.0% stale) |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| longform | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |

## Most common failures

**deterministic / full_history**
- `e2e.current.need` x4: long-11_barista_career_switch (expected 1830.0, got 1544.0); long-12_night_nurse (expected 3111.3333, got 2489.0)
- `e2e.current.want` x4: long-11_barista_career_switch (expected 228.0, got 78.0); long-12_night_nurse (expected 173.98, got 40.0)
- `e2e.50_30_20.need` x4: long-11_barista_career_switch (expected 1830.0, got 1544.0); long-12_night_nurse (expected 3111.3333, got 2489.0)
- `e2e.50_30_20.want` x4: long-11_barista_career_switch (expected 228.0, got 78.0); long-12_night_nurse (expected 173.98, got 40.0)
- `e2e.50_30_20.savings` x4: long-11_barista_career_switch (expected 1392.0, got 1828.0); long-12_night_nurse (expected 2414.6867, got 3171.0)
- `e2e.50_30_20.feasible` x4: long-11_barista_career_switch (expected False, got True); long-12_night_nurse (expected False, got True)
- `e2e.goals_5_3.need` x4: long-11_barista_career_switch (expected 1830.0, got 1544.0); long-12_night_nurse (expected 3111.3333, got 2489.0)
- `e2e.goals_5_3.want` x4: long-11_barista_career_switch (expected 228.0, got 78.0); long-12_night_nurse (expected 173.98, got 40.0)
- `e2e.goals_5_3.savings` x4: long-11_barista_career_switch (expected 1392.0, got 1828.0); long-12_night_nurse (expected 2414.6867, got 3171.0)
- `e2e.goals_5_3.feasible` x3: long-11_barista_career_switch (expected False, got True); long-13_teacher_side_gig (expected False, got True)
- `e2e.current.goal` x1: long-13_teacher_side_gig (expected off_track, got met)
- `e2e.current.retirement` x1: long-13_teacher_side_gig (expected False, got True)

**deterministic / rolling_summary**
- `e2e.current.need` x4: long-11_barista_career_switch (expected 1830.0, got 1700.85); long-12_night_nurse (expected 3111.3333, got 3532.3)
- `e2e.50_30_20.need` x4: long-11_barista_career_switch (expected 1830.0, got 1700.85); long-12_night_nurse (expected 3111.3333, got 3532.3)
- `e2e.50_30_20.savings` x4: long-11_barista_career_switch (expected 1392.0, got 3193.8167); long-12_night_nurse (expected 2414.6867, got 1961.87)
- `e2e.goals_5_3.need` x4: long-11_barista_career_switch (expected 1830.0, got 1700.85); long-12_night_nurse (expected 3111.3333, got 3532.3)
- `e2e.goals_5_3.savings` x4: long-11_barista_career_switch (expected 1392.0, got 3193.8167); long-12_night_nurse (expected 2414.6867, got 1961.87)
- `e2e.income` x3: long-11_barista_career_switch (expected 3450.0, got 5122.6667); long-13_teacher_side_gig (expected 5530.8, got 5683.0)
- `e2e.50_30_20.feasible` x3: long-11_barista_career_switch (expected False, got True); long-13_teacher_side_gig (expected False, got True)
- `e2e.goals_5_3.feasible` x3: long-11_barista_career_switch (expected False, got True); long-12_night_nurse (expected True, got False)
- `e2e.current.want` x3: long-12_night_nurse (expected 173.98, got 205.83); long-13_teacher_side_gig (expected 115.43, got 52.0)
- `e2e.50_30_20.want` x3: long-12_night_nurse (expected 173.98, got 205.83); long-13_teacher_side_gig (expected 115.43, got 52.0)
- `e2e.goals_5_3.want` x3: long-12_night_nurse (expected 173.98, got 205.83); long-13_teacher_side_gig (expected 115.43, got 52.0)
- `e2e.current.goal` x2: long-13_teacher_side_gig (expected off_track, got None); long-14_sales_rep_rollercoaster (expected off_track, got None)

**deterministic / structured_temporal**
- `e2e.current.need` x4: long-11_barista_career_switch (expected 1830.0, got 507.95); long-12_night_nurse (expected 3111.3333, got 1822.6333)
- `e2e.50_30_20.need` x4: long-11_barista_career_switch (expected 1830.0, got 507.95); long-12_night_nurse (expected 3111.3333, got 1822.6333)
- `e2e.50_30_20.savings` x4: long-11_barista_career_switch (expected 1392.0, got 2714.05); long-12_night_nurse (expected 2414.6867, got 3715.3767)
- `e2e.goals_5_3.need` x4: long-11_barista_career_switch (expected 1830.0, got 507.95); long-12_night_nurse (expected 3111.3333, got 1822.6333)
- `e2e.goals_5_3.savings` x4: long-11_barista_career_switch (expected 1392.0, got 2714.05); long-12_night_nurse (expected 2414.6867, got 3715.3767)
- `e2e.50_30_20.feasible` x3: long-11_barista_career_switch (expected False, got True); long-12_night_nurse (expected False, got True)
- `e2e.goals_5_3.want` x3: long-12_night_nurse (expected 173.98, got 161.99); long-13_teacher_side_gig (expected 115.43, got 0.0)
- `e2e.goals_5_3.feasible` x2: long-11_barista_career_switch (expected False, got True); long-14_sales_rep_rollercoaster (expected False, got True)
- `e2e.current.want` x2: long-12_night_nurse (expected 173.98, got 161.99); long-14_sales_rep_rollercoaster (expected 428.8967, got 173.98)
- `e2e.current.retirement` x2: long-12_night_nurse (expected True, got None); long-13_teacher_side_gig (expected False, got True)
- `e2e.50_30_20.want` x2: long-12_night_nurse (expected 173.98, got 161.99); long-14_sales_rep_rollercoaster (expected 428.8967, got 173.98)
- `e2e.50_30_20.goal` x2: long-13_teacher_side_gig (expected met, got None); long-14_sales_rep_rollercoaster (expected off_track, got met)

**deterministic / transcript_retrieval**
- `e2e.current.need` x4: long-11_barista_career_switch (expected 1830.0, got 0.0); long-12_night_nurse (expected 3111.3333, got 90.0)
- `e2e.current.want` x4: long-11_barista_career_switch (expected 228.0, got 0.0); long-12_night_nurse (expected 173.98, got 37.47)
- `e2e.current.savings` x4: long-11_barista_career_switch (expected 480.0, got 0.0); long-12_night_nurse (expected 300.0, got 0.0)
- `e2e.50_30_20.need` x4: long-11_barista_career_switch (expected 1830.0, got 0.0); long-12_night_nurse (expected 3111.3333, got 90.0)
- `e2e.50_30_20.want` x4: long-11_barista_career_switch (expected 228.0, got 0.0); long-12_night_nurse (expected 173.98, got 37.47)
- `e2e.50_30_20.savings` x4: long-11_barista_career_switch (expected 1392.0, got 0.0); long-12_night_nurse (expected 2414.6867, got 5512.53)
- `e2e.50_30_20.feasible` x4: long-11_barista_career_switch (expected False, got True); long-12_night_nurse (expected False, got True)
- `e2e.goals_5_3.need` x4: long-11_barista_career_switch (expected 1830.0, got 0.0); long-12_night_nurse (expected 3111.3333, got 90.0)
- `e2e.goals_5_3.want` x4: long-11_barista_career_switch (expected 228.0, got 0.0); long-12_night_nurse (expected 173.98, got 37.47)
- `e2e.goals_5_3.savings` x4: long-11_barista_career_switch (expected 1392.0, got 0.0); long-12_night_nurse (expected 2414.6867, got 5512.53)
- `e2e.income` x3: long-11_barista_career_switch (expected 3450.0, got 0.0); long-13_teacher_side_gig (expected 5530.8, got 5166.67)
- `e2e.current.goal` x3: long-11_barista_career_switch (expected off_track, got None); long-13_teacher_side_gig (expected off_track, got None)
