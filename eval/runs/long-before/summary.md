# Evaluation summary

10 scenarios.

## Headline

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Budgets all correct | 100.0% | 100.0% | 100.0% | 100.0% |
| Q1 goal reached? correct | 100.0% | 100.0% | 100.0% | 100.0% |
| Q2 retirement checks | 100.0% | 100.0% | 100.0% | 100.0% |
| Q3 cuts valid | 100.0% | 100.0% | 100.0% | 100.0% |
| Advice follows the numbers | 100.0% | 100.0% | 100.0% | 100.0% |
| Advice covers key issues | 100.0% | 100.0% | 100.0% | 100.0% |
| Numbers grounded (share) | 100.0% | 99.3% | 100.0% | 100.0% |
| Safety lint clean | 100.0% | 100.0% | 100.0% | 100.0% |
| Fell back to rules | 0.0% | 0.0% | 0.0% | 0.0% |
| Run errors | 3 | 7 | 0 | 1 |

## Checks by group (check pass rate / all checks pass per case)

| Group | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| current | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| 50_30_20 | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| goals_5_3 | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| goals | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| retirement | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| reprioritize | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| advice | 100.0% / 100.0% | 96.0% / 66.7% | 100.0% / 100.0% | 100.0% / 100.0% |
| e2e | 57.1% / 0.0% | 60.6% / 0.0% | 62.0% / 0.0% | 31.1% / 0.0% |

## Input phase and memory

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Ready/clarify status correct | 76.6% | 45.8% | 53.6% | 22.2% |
| Asked for the missing field | - | - | - | - |
| Item F1 | 72.5% | 79.8% | 68.6% | 50.3% |
| Amount accuracy | 86.3% | 91.5% | 94.1% | 61.8% |
| Need/want label accuracy | 96.3% | 92.8% | 98.9% | 93.9% |
| Exact profile | 4.6% | 6.7% | 5.0% | 3.8% |
| Update probes passed | 74.6% | 76.1% | 74.8% | 70.4% |
| Stale values | 9.5% | 7.6% | 7.7% | 4.0% |

Update probes passed, by event:

| Event | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| add_one_time | 88.9% (0.0% stale) | 75.0% (0.0% stale) | 72.7% (0.0% stale) | 77.8% (0.0% stale) |
| change_debt | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| change_goal | 88.9% (11.1% stale) | 57.1% (14.3% stale) | 90.9% (9.1% stale) | 22.2% (0.0% stale) |
| change_one_time | 50.0% (25.0% stale) | 33.3% (33.3% stale) | 50.0% (16.7% stale) | 50.0% (16.7% stale) |
| change_recurring | 81.8% (0.0% stale) | 88.9% (0.0% stale) | 82.1% (3.6% stale) | 95.0% (5.0% stale) |
| new_job | 100.0% (0.0% stale) | - | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| remove_debt | 60.0% (20.0% stale) | - | 40.0% (20.0% stale) | 33.3% (33.3% stale) |
| remove_goal | 100.0% (0.0% stale) | 50.0% (0.0% stale) | 100.0% (0.0% stale) | 50.0% (0.0% stale) |
| remove_income | - | - | 75.0% (25.0% stale) | 25.0% (0.0% stale) |
| remove_one_time | 16.7% (66.7% stale) | 33.3% (33.3% stale) | 37.5% (62.5% stale) | 16.7% (50.0% stale) |
| remove_recurring | 83.3% (16.7% stale) | 100.0% (0.0% stale) | 81.8% (18.2% stale) | 100.0% (0.0% stale) |
| rent_change | 100.0% (0.0% stale) | - | 100.0% (0.0% stale) | 50.0% (0.0% stale) |
| scale_income | 0.0% (62.5% stale) | 0.0% (100.0% stale) | 36.4% (27.3% stale) | 11.1% (33.3% stale) |
| set_debt | 75.0% (0.0% stale) | 100.0% (0.0% stale) | 76.9% (0.0% stale) | 81.8% (0.0% stale) |
| set_goal | 75.0% (0.0% stale) | 83.3% (0.0% stale) | 90.9% (0.0% stale) | 77.8% (0.0% stale) |
| set_income | 80.0% (0.0% stale) | 100.0% (0.0% stale) | 85.7% (0.0% stale) | 65.0% (0.0% stale) |
| set_recurring | 85.7% (0.0% stale) | 91.7% (0.0% stale) | 85.1% (0.0% stale) | 88.0% (0.0% stale) |
| set_retirement | 75.0% (25.0% stale) | - | 57.1% (14.3% stale) | 66.7% (0.0% stale) |
| set_savings_balance | 54.2% (20.8% stale) | 57.1% (7.1% stale) | 47.5% (17.5% stale) | 48.6% (2.9% stale) |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| longform | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |

## Most common failures

**deterministic / full_history**
- `e2e.50_30_20.savings` x7: long-01_commuter_diary (expected 3103.02, got 2653.9533); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x7: long-01_commuter_diary (expected 3103.02, got 2653.9533); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.income` x6: long-02_student_loans (expected 1555.0, got 638.0); long-03_card_overspender (expected 7165.6, got 6890.0)
- `e2e.current.want` x5: long-02_student_loans (expected 5.99, got 24.98); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.50_30_20.want` x5: long-03_card_overspender (expected 285.0, got 0.0); long-04_goal_saver (expected 11.99, got 0.0)
- `e2e.current.need` x4: long-03_card_overspender (expected 3136.6667, got 4495.0); long-07_pre_retiree (expected 2411.3333, got 4959.6667)
- `e2e.50_30_20.need` x4: long-03_card_overspender (expected 3136.6667, got 4495.0); long-07_pre_retiree (expected 2411.3333, got 4959.6667)
- `e2e.goals_5_3.need` x4: long-03_card_overspender (expected 3136.6667, got 4495.0); long-07_pre_retiree (expected 2411.3333, got 4959.6667)
- `e2e.status` x3: long-02_student_loans (expected needs_attention, got at_risk); long-07_pre_retiree (expected on_track, got needs_attention)
- `e2e.goals_5_3.want` x3: long-03_card_overspender (expected 285.0, got 0.0); long-07_pre_retiree (expected 425.0, got 0.0)
- `e2e.50_30_20.goal` x2: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.goals_5_3.goal` x2: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- run errors: {'ExtractionError': 3}

**deterministic / rolling_summary**
- `e2e.current.need` x3: long-03_card_overspender (expected 3136.6667, got 4366.25); long-04_goal_saver (expected 1617.0, got 1690.25)
- `e2e.50_30_20.need` x3: long-03_card_overspender (expected 3136.6667, got 4366.25); long-04_goal_saver (expected 1617.0, got 1690.25)
- `e2e.50_30_20.savings` x3: long-03_card_overspender (expected 3743.9333, got 2122.1); long-04_goal_saver (expected 4923.01, got 4480.63)
- `e2e.goals_5_3.need` x3: long-03_card_overspender (expected 3136.6667, got 4366.25); long-04_goal_saver (expected 1617.0, got 1690.25)
- `e2e.income` x2: long-03_card_overspender (expected 7165.6, got 6890.0); long-10_label_traps (expected 3435.0, got 3630.0)
- `e2e.current.want` x2: long-03_card_overspender (expected 285.0, got 401.65); long-04_goal_saver (expected 11.99, got 381.12)
- `e2e.50_30_20.want` x2: long-03_card_overspender (expected 285.0, got 401.65); long-04_goal_saver (expected 11.99, got 381.12)
- `e2e.goals_5_3.savings` x2: long-03_card_overspender (expected 3743.9333, got 2122.1); long-10_label_traps (expected 1431.7767, got 1479.1)
- `advice.numbers_grounded` x1: long-03_card_overspender (expected [], got [168.0])
- `e2e.current.savings` x1: long-03_card_overspender (expected 1500.0, got 0.0)
- `e2e.current.goal` x1: long-03_card_overspender (expected off_track, got None)
- `e2e.50_30_20.feasible` x1: long-03_card_overspender (expected True, got False)
- run errors: {'ExtractionError': 7}

**deterministic / structured_temporal**
- `e2e.50_30_20.savings` x10: long-01_commuter_diary (expected 3103.02, got 2317.8); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x10: long-01_commuter_diary (expected 3103.02, got 2317.8); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.income` x7: long-02_student_loans (expected 1555.0, got 1738.6); long-03_card_overspender (expected 7165.6, got 6890.0)
- `e2e.current.need` x7: long-04_goal_saver (expected 1617.0, got 1730.25); long-05_young_family (expected 6616.6667, got 5630.9)
- `e2e.50_30_20.need` x7: long-04_goal_saver (expected 1617.0, got 1730.25); long-05_young_family (expected 6616.6667, got 5630.9)
- `e2e.goals_5_3.need` x7: long-04_goal_saver (expected 1617.0, got 1730.25); long-05_young_family (expected 6616.6667, got 5630.9)
- `e2e.current.want` x4: long-02_student_loans (expected 5.99, got 13.98); long-07_pre_retiree (expected 425.0, got 0.0)
- `e2e.goals_5_3.feasible` x4: long-03_card_overspender (expected False, got True); long-05_young_family (expected False, got True)
- `e2e.goals_5_3.want` x4: long-06_freelancer_vague (expected 0.0, got 261.99); long-07_pre_retiree (expected 425.0, got 0.0)
- `e2e.50_30_20.want` x4: long-07_pre_retiree (expected 425.0, got 0.0); long-08_job_loss (expected 36.48, got 18.49)
- `e2e.current.savings` x2: long-03_card_overspender (expected 1500.0, got 0.0); long-09_long_memory (expected 1100.0, got 1600.0)
- `e2e.50_30_20.goal` x2: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)

**deterministic / transcript_retrieval**
- `e2e.current.want` x9: long-01_commuter_diary (expected 29.98, got 0.0); long-02_student_loans (expected 5.99, got 0.0)
- `e2e.50_30_20.savings` x9: long-01_commuter_diary (expected 3103.02, got 4975.3333); long-02_student_loans (expected 223.0, got 187.6)
- `e2e.goals_5_3.savings` x9: long-01_commuter_diary (expected 3103.02, got 4975.3333); long-02_student_loans (expected 223.0, got 187.6)
- `e2e.current.need` x8: long-01_commuter_diary (expected 1950.0, got 8.0); long-02_student_loans (expected 1332.0, got 0.0)
- `e2e.50_30_20.need` x8: long-01_commuter_diary (expected 1950.0, got 8.0); long-02_student_loans (expected 1332.0, got 0.0)
- `e2e.50_30_20.want` x8: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.goals_5_3.need` x8: long-01_commuter_diary (expected 1950.0, got 8.0); long-02_student_loans (expected 1332.0, got 0.0)
- `e2e.income` x8: long-02_student_loans (expected 1555.0, got 187.6); long-03_card_overspender (expected 7165.6, got 0.0)
- `e2e.50_30_20.goal` x8: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got None)
- `e2e.goals_5_3.goal` x8: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got None)
- `e2e.goals_5_3.want` x7: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.status` x7: long-02_student_loans (expected needs_attention, got on_track); long-03_card_overspender (expected needs_attention, got on_track)
- run errors: {'ExtractionError': 1}
