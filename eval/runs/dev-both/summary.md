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
| Advice covers key issues | 100.0% | 85.7% | 100.0% | 100.0% |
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
| advice | 100.0% / 100.0% | 97.1% / 75.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| e2e | 36.4% / 0.0% | 36.4% / 0.0% | 49.4% / 0.0% | 19.5% / 0.0% |

## Input phase and memory

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Ready/clarify status correct | 55.1% | 41.9% | 25.1% | 5.7% |
| Asked for the missing field | - | - | - | - |
| Item F1 | 77.7% | 79.4% | 85.5% | 60.6% |
| Amount accuracy | 90.2% | 87.5% | 93.9% | 66.8% |
| Need/want label accuracy | 97.0% | 95.9% | 94.4% | 99.9% |
| Exact profile | 8.5% | 5.1% | 3.4% | 5.1% |
| Update probes passed | 70.7% | 73.4% | 76.6% | 75.0% |
| Stale values | 4.3% | 3.3% | 4.9% | 1.6% |

Update probes passed, by event:

| Event | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| add_one_time | 80.0% (0.0% stale) | 60.0% (0.0% stale) | 80.0% (0.0% stale) | 60.0% (0.0% stale) |
| change_debt | 70.0% (0.0% stale) | 80.0% (0.0% stale) | 50.0% (10.0% stale) | 90.0% (0.0% stale) |
| change_goal | 50.0% (0.0% stale) | 25.0% (0.0% stale) | 50.0% (0.0% stale) | 50.0% (0.0% stale) |
| change_recurring | 90.9% (0.0% stale) | 90.9% (0.0% stale) | 90.9% (0.0% stale) | 90.9% (0.0% stale) |
| new_job | 50.0% (0.0% stale) | 25.0% (0.0% stale) | 75.0% (0.0% stale) | 75.0% (0.0% stale) |
| remove_goal | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| remove_income | 100.0% (0.0% stale) | 75.0% (0.0% stale) | 75.0% (0.0% stale) | 100.0% (0.0% stale) |
| remove_one_time | 20.0% (80.0% stale) | 20.0% (80.0% stale) | 20.0% (80.0% stale) | 40.0% (60.0% stale) |
| remove_recurring | 90.9% (9.1% stale) | 90.9% (9.1% stale) | 81.8% (9.1% stale) | 100.0% (0.0% stale) |
| rent_change | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 75.0% (0.0% stale) |
| scale_income | 25.0% (25.0% stale) | 0.0% (0.0% stale) | 25.0% (0.0% stale) | 25.0% (0.0% stale) |
| set_debt | 71.4% (0.0% stale) | 42.9% (0.0% stale) | 42.9% (0.0% stale) | 57.1% (0.0% stale) |
| set_goal | 50.0% (0.0% stale) | 66.7% (0.0% stale) | 83.3% (0.0% stale) | 66.7% (0.0% stale) |
| set_income | 100.0% (0.0% stale) | 66.7% (0.0% stale) | 77.8% (0.0% stale) | 77.8% (0.0% stale) |
| set_recurring | 75.8% (0.0% stale) | 90.3% (0.0% stale) | 90.3% (0.0% stale) | 88.7% (0.0% stale) |
| set_retirement | 87.5% (0.0% stale) | 87.5% (0.0% stale) | 87.5% (0.0% stale) | 87.5% (0.0% stale) |
| set_savings_balance | 40.7% (7.4% stale) | 55.6% (3.7% stale) | 66.7% (11.1% stale) | 37.0% (0.0% stale) |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| longform | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |

## Most common failures

**deterministic / full_history**
- `e2e.50_30_20.want` x4: long-11_barista_career_switch (expected 228.0, got 89.99); long-12_night_nurse (expected 173.98, got 131.6667)
- `e2e.50_30_20.savings` x4: long-11_barista_career_switch (expected 1392.0, got 1884.01); long-12_night_nurse (expected 2414.6867, got 1140.0)
- `e2e.goals_5_3.want` x4: long-11_barista_career_switch (expected 228.0, got 89.99); long-12_night_nurse (expected 173.98, got 161.99)
- `e2e.goals_5_3.savings` x4: long-11_barista_career_switch (expected 1392.0, got 1884.01); long-12_night_nurse (expected 2414.6867, got 1109.6767)
- `e2e.current.need` x3: long-11_barista_career_switch (expected 1830.0, got 1476.0); long-12_night_nurse (expected 3111.3333, got 4428.3333)
- `e2e.current.want` x3: long-11_barista_career_switch (expected 228.0, got 89.99); long-12_night_nurse (expected 173.98, got 161.99)
- `e2e.50_30_20.need` x3: long-11_barista_career_switch (expected 1830.0, got 1476.0); long-12_night_nurse (expected 3111.3333, got 4428.3333)
- `e2e.goals_5_3.need` x3: long-11_barista_career_switch (expected 1830.0, got 1476.0); long-12_night_nurse (expected 3111.3333, got 4428.3333)
- `e2e.goals_5_3.feasible` x3: long-11_barista_career_switch (expected False, got True); long-12_night_nurse (expected True, got False)
- `e2e.50_30_20.feasible` x2: long-11_barista_career_switch (expected False, got True); long-14_sales_rep_rollercoaster (expected False, got True)
- `e2e.50_30_20.retirement` x2: long-12_night_nurse (expected True, got False); long-13_teacher_side_gig (expected True, got False)
- `e2e.goals_5_3.retirement` x2: long-12_night_nurse (expected True, got False); long-13_teacher_side_gig (expected True, got False)

**deterministic / rolling_summary**
- `e2e.current.need` x4: long-11_barista_career_switch (expected 1830.0, got 2838.77); long-12_night_nurse (expected 3111.3333, got 3532.3)
- `e2e.current.want` x4: long-11_barista_career_switch (expected 228.0, got 614.14); long-12_night_nurse (expected 173.98, got 198.98)
- `e2e.50_30_20.need` x4: long-11_barista_career_switch (expected 1830.0, got 2838.77); long-12_night_nurse (expected 3111.3333, got 3532.3)
- `e2e.50_30_20.want` x4: long-11_barista_career_switch (expected 228.0, got 0.0); long-12_night_nurse (expected 173.98, got 198.98)
- `e2e.50_30_20.savings` x4: long-11_barista_career_switch (expected 1392.0, got 611.23); long-12_night_nurse (expected 2414.6867, got 8928.72)
- `e2e.goals_5_3.need` x4: long-11_barista_career_switch (expected 1830.0, got 2838.77); long-12_night_nurse (expected 3111.3333, got 3532.3)
- `e2e.goals_5_3.want` x4: long-11_barista_career_switch (expected 228.0, got 0.0); long-12_night_nurse (expected 173.98, got 198.98)
- `e2e.goals_5_3.savings` x4: long-11_barista_career_switch (expected 1392.0, got 611.23); long-12_night_nurse (expected 2414.6867, got 8928.72)
- `e2e.current.savings` x3: long-12_night_nurse (expected 300.0, got 600.0); long-13_teacher_side_gig (expected 755.0, got 1105.0)
- `e2e.50_30_20.goal` x2: long-11_barista_career_switch (expected met, got off_track); long-14_sales_rep_rollercoaster (expected off_track, got None)
- `e2e.goals_5_3.goal` x2: long-11_barista_career_switch (expected met, got off_track); long-14_sales_rep_rollercoaster (expected met, got None)
- `e2e.income` x2: long-12_night_nurse (expected 5700.0, got 12660.0); long-13_teacher_side_gig (expected 5530.8, got 11976.6667)

**deterministic / structured_temporal**
- `e2e.50_30_20.savings` x4: long-11_barista_career_switch (expected 1392.0, got 1565.66); long-12_night_nurse (expected 2414.6867, got 2475.3867)
- `e2e.goals_5_3.savings` x4: long-11_barista_career_switch (expected 1392.0, got 1565.66); long-12_night_nurse (expected 2414.6867, got 2475.3867)
- `e2e.current.need` x3: long-11_barista_career_switch (expected 1830.0, got 1656.34); long-13_teacher_side_gig (expected 3024.0, got 3212.0)
- `e2e.50_30_20.need` x3: long-11_barista_career_switch (expected 1830.0, got 1656.34); long-13_teacher_side_gig (expected 3024.0, got 3212.0)
- `e2e.goals_5_3.need` x3: long-11_barista_career_switch (expected 1830.0, got 1656.34); long-13_teacher_side_gig (expected 3024.0, got 3212.0)
- `e2e.current.retirement` x3: long-12_night_nurse (expected True, got False); long-13_teacher_side_gig (expected False, got True)
- `e2e.50_30_20.feasible` x2: long-11_barista_career_switch (expected False, got True); long-13_teacher_side_gig (expected False, got True)
- `e2e.goals_5_3.feasible` x2: long-11_barista_career_switch (expected False, got True); long-13_teacher_side_gig (expected False, got True)
- `e2e.50_30_20.retirement` x2: long-12_night_nurse (expected True, got False); long-14_sales_rep_rollercoaster (expected True, got None)
- `e2e.goals_5_3.retirement` x2: long-12_night_nurse (expected True, got False); long-14_sales_rep_rollercoaster (expected True, got None)
- `e2e.50_30_20.goal` x2: long-13_teacher_side_gig (expected met, got None); long-14_sales_rep_rollercoaster (expected off_track, got met)
- `e2e.current.savings` x1: long-12_night_nurse (expected 300.0, got 650.0)

**deterministic / transcript_retrieval**
- `e2e.income` x4: long-11_barista_career_switch (expected 3450.0, got 0.0); long-12_night_nurse (expected 5700.0, got 6023.0)
- `e2e.current.need` x4: long-11_barista_career_switch (expected 1830.0, got 95.0); long-12_night_nurse (expected 3111.3333, got 395.0)
- `e2e.current.savings` x4: long-11_barista_career_switch (expected 480.0, got 0.0); long-12_night_nurse (expected 300.0, got 0.0)
- `e2e.50_30_20.need` x4: long-11_barista_career_switch (expected 1830.0, got 95.0); long-12_night_nurse (expected 3111.3333, got 395.0)
- `e2e.50_30_20.want` x4: long-11_barista_career_switch (expected 228.0, got 0.0); long-12_night_nurse (expected 173.98, got 187.47)
- `e2e.50_30_20.savings` x4: long-11_barista_career_switch (expected 1392.0, got 0.0); long-12_night_nurse (expected 2414.6867, got 5440.53)
- `e2e.goals_5_3.need` x4: long-11_barista_career_switch (expected 1830.0, got 95.0); long-12_night_nurse (expected 3111.3333, got 395.0)
- `e2e.goals_5_3.want` x4: long-11_barista_career_switch (expected 228.0, got 0.0); long-12_night_nurse (expected 173.98, got 187.47)
- `e2e.goals_5_3.savings` x4: long-11_barista_career_switch (expected 1392.0, got 0.0); long-12_night_nurse (expected 2414.6867, got 5440.53)
- `e2e.current.goal` x3: long-11_barista_career_switch (expected off_track, got None); long-13_teacher_side_gig (expected off_track, got None)
- `e2e.50_30_20.goal` x3: long-11_barista_career_switch (expected met, got None); long-13_teacher_side_gig (expected met, got None)
- `e2e.goals_5_3.goal` x3: long-11_barista_career_switch (expected met, got None); long-13_teacher_side_gig (expected met, got None)
