# Evaluation summary

14 scenarios.

## Headline

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Budgets all correct | 100.0% | 100.0% | 100.0% | 100.0% |
| Q1 goal reached? correct | 100.0% | 100.0% | 100.0% | 100.0% |
| Q2 retirement checks | 100.0% | 100.0% | 100.0% | 100.0% |
| Q3 cuts valid | 100.0% | 100.0% | 100.0% | 100.0% |
| Advice follows the numbers | 100.0% | 100.0% | 100.0% | 100.0% |
| Advice covers key issues | 100.0% | 95.5% | 100.0% | 100.0% |
| Numbers grounded (share) | 100.0% | 100.0% | 100.0% | 100.0% |
| Safety lint clean | 100.0% | 100.0% | 100.0% | 100.0% |
| Fell back to rules | 0.0% | 0.0% | 0.0% | 0.0% |
| Run errors | 0 | 0 | 1 | 0 |

## Checks by group (check pass rate / all checks pass per case)

| Group | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| current | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| 50_30_20 | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| goals_5_3 | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| goals | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| retirement | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| reprioritize | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| advice | 100.0% / 100.0% | 99.2% / 92.9% | 100.0% / 100.0% | 100.0% / 100.0% |
| e2e | 46.6% / 0.0% | 50.5% / 7.1% | 54.9% / 0.0% | 36.5% / 0.0% |

## Input phase and memory

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Ready/clarify status correct | 65.3% | 45.1% | 48.6% | 36.6% |
| Asked for the missing field | - | - | - | - |
| Item F1 | 73.3% | 77.5% | 74.7% | 57.2% |
| Amount accuracy | 89.6% | 90.6% | 96.3% | 75.0% |
| Need/want label accuracy | 95.3% | 96.7% | 98.6% | 98.6% |
| Exact profile | 8.0% | 4.3% | 5.5% | 6.1% |
| Update probes passed | 75.1% | 77.2% | 79.2% | 75.5% |
| Stale values | 6.2% | 4.1% | 4.4% | 3.7% |

Update probes passed, by event:

| Event | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| add_one_time | 68.8% (0.0% stale) | 56.2% (0.0% stale) | 73.3% (0.0% stale) | 81.2% (0.0% stale) |
| change_debt | 86.4% (0.0% stale) | 81.8% (0.0% stale) | 85.0% (0.0% stale) | 86.4% (0.0% stale) |
| change_goal | 80.0% (0.0% stale) | 73.3% (0.0% stale) | 78.6% (7.1% stale) | 60.0% (0.0% stale) |
| change_one_time | 33.3% (16.7% stale) | 50.0% (0.0% stale) | 50.0% (16.7% stale) | 50.0% (16.7% stale) |
| change_recurring | 74.4% (5.1% stale) | 82.1% (2.6% stale) | 94.3% (0.0% stale) | 87.2% (0.0% stale) |
| new_job | 80.0% (0.0% stale) | 60.0% (0.0% stale) | 75.0% (0.0% stale) | 60.0% (0.0% stale) |
| remove_debt | 60.0% (20.0% stale) | 60.0% (20.0% stale) | 80.0% (20.0% stale) | 60.0% (0.0% stale) |
| remove_goal | 100.0% (0.0% stale) | 80.0% (0.0% stale) | 100.0% (0.0% stale) | 80.0% (0.0% stale) |
| remove_income | 100.0% (0.0% stale) | 87.5% (0.0% stale) | 85.7% (0.0% stale) | 75.0% (0.0% stale) |
| remove_one_time | 23.1% (76.9% stale) | 69.2% (30.8% stale) | 33.3% (66.7% stale) | 23.1% (69.2% stale) |
| remove_recurring | 86.4% (13.6% stale) | 90.9% (9.1% stale) | 80.0% (10.0% stale) | 95.5% (4.5% stale) |
| rent_change | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| scale_income | 40.0% (20.0% stale) | 46.7% (13.3% stale) | 35.7% (7.1% stale) | 26.7% (0.0% stale) |
| set_debt | 75.0% (0.0% stale) | 65.0% (0.0% stale) | 70.6% (0.0% stale) | 65.0% (0.0% stale) |
| set_goal | 88.2% (0.0% stale) | 88.2% (0.0% stale) | 86.7% (0.0% stale) | 88.2% (0.0% stale) |
| set_income | 80.0% (3.3% stale) | 73.3% (0.0% stale) | 67.9% (0.0% stale) | 76.7% (0.0% stale) |
| set_recurring | 84.0% (0.0% stale) | 91.0% (0.0% stale) | 89.4% (0.0% stale) | 87.8% (0.0% stale) |
| set_retirement | 86.7% (13.3% stale) | 80.0% (20.0% stale) | 81.8% (9.1% stale) | 80.0% (13.3% stale) |
| set_savings_balance | 55.2% (10.4% stale) | 53.7% (10.4% stale) | 69.5% (6.8% stale) | 53.7% (7.5% stale) |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| longform | 0.0% · -/-/- | 7.1% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |

## Most common failures

**deterministic / full_history**
- `e2e.50_30_20.savings` x14: long-01_commuter_diary (expected 3103.02, got 3021.3333); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x14: long-01_commuter_diary (expected 3103.02, got 3021.3333); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.want` x13: long-01_commuter_diary (expected 29.98, got 12.0); long-02_student_loans (expected 5.99, got 0.0)
- `e2e.50_30_20.want` x13: long-01_commuter_diary (expected 29.98, got 12.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.current.need` x12: long-03_card_overspender (expected 3136.6667, got 4495.0); long-04_goal_saver (expected 1617.0, got 4217.0)
- `e2e.50_30_20.need` x12: long-03_card_overspender (expected 3136.6667, got 4495.0); long-04_goal_saver (expected 1617.0, got 4217.0)
- `e2e.goals_5_3.need` x12: long-03_card_overspender (expected 3136.6667, got 4495.0); long-04_goal_saver (expected 1617.0, got 4217.0)
- `e2e.goals_5_3.want` x11: long-01_commuter_diary (expected 29.98, got 12.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.50_30_20.goal` x8: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.goals_5_3.goal` x7: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.50_30_20.feasible` x6: long-03_card_overspender (expected True, got False); long-04_goal_saver (expected True, got False)
- `e2e.goals_5_3.feasible` x6: long-06_freelancer_vague (expected False, got True); long-07_pre_retiree (expected True, got False)

**deterministic / rolling_summary**
- `e2e.50_30_20.savings` x13: long-02_student_loans (expected 223.0, got 0.0); long-03_card_overspender (expected 3743.9333, got 693.3833)
- `e2e.goals_5_3.savings` x13: long-02_student_loans (expected 223.0, got 0.0); long-03_card_overspender (expected 3743.9333, got 693.3833)
- `e2e.income` x10: long-02_student_loans (expected 1555.0, got 597.6667); long-03_card_overspender (expected 7165.6, got 7441.2)
- `e2e.current.want` x10: long-02_student_loans (expected 5.99, got 249.94); long-03_card_overspender (expected 285.0, got 302.45)
- `e2e.50_30_20.want` x10: long-03_card_overspender (expected 285.0, got 0.0); long-04_goal_saver (expected 11.99, got 212.59)
- `e2e.goals_5_3.want` x9: long-03_card_overspender (expected 285.0, got 0.0); long-05_young_family (expected 15.99, got 0.0)
- `e2e.goals_5_3.goal` x9: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.current.need` x8: long-02_student_loans (expected 1332.0, got 1459.56); long-03_card_overspender (expected 3136.6667, got 4437.8167)
- `e2e.50_30_20.need` x8: long-02_student_loans (expected 1332.0, got 1459.56); long-03_card_overspender (expected 3136.6667, got 4437.8167)
- `e2e.goals_5_3.need` x8: long-02_student_loans (expected 1332.0, got 1459.56); long-03_card_overspender (expected 3136.6667, got 4437.8167)
- `e2e.50_30_20.goal` x8: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.current.goal` x5: long-03_card_overspender (expected off_track, got None); long-09_long_memory (expected off_track, got None)

**deterministic / structured_temporal**
- `e2e.50_30_20.savings` x12: long-01_commuter_diary (expected 3103.02, got 2531.11); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x12: long-01_commuter_diary (expected 3103.02, got 2531.11); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.50_30_20.want` x9: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.current.need` x8: long-03_card_overspender (expected 3136.6667, got 4391.6667); long-06_freelancer_vague (expected 3119.99, got 2297.0)
- `e2e.50_30_20.need` x8: long-03_card_overspender (expected 3136.6667, got 4391.6667); long-06_freelancer_vague (expected 3119.99, got 2297.0)
- `e2e.goals_5_3.need` x8: long-03_card_overspender (expected 3136.6667, got 4391.6667); long-06_freelancer_vague (expected 3119.99, got 2297.0)
- `e2e.goals_5_3.want` x7: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.income` x7: long-02_student_loans (expected 1555.0, got 1190.0); long-05_young_family (expected 8471.6, got 5299.2)
- `e2e.current.want` x6: long-01_commuter_diary (expected 29.98, got 0.0); long-04_goal_saver (expected 11.99, got 0.0)
- `e2e.status` x6: long-02_student_loans (expected needs_attention, got at_risk); long-03_card_overspender (expected needs_attention, got at_risk)
- `e2e.50_30_20.goal` x6: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.goals_5_3.goal` x6: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- run errors: {'IncompleteRead': 1}

**deterministic / transcript_retrieval**
- `e2e.current.need` x14: long-01_commuter_diary (expected 1950.0, got 1850.0); long-02_student_loans (expected 1332.0, got 1027.0)
- `e2e.50_30_20.need` x14: long-01_commuter_diary (expected 1950.0, got 1850.0); long-02_student_loans (expected 1332.0, got 1027.0)
- `e2e.goals_5_3.need` x14: long-01_commuter_diary (expected 1950.0, got 1850.0); long-02_student_loans (expected 1332.0, got 1027.0)
- `e2e.current.want` x13: long-01_commuter_diary (expected 29.98, got 0.0); long-02_student_loans (expected 5.99, got 0.0)
- `e2e.50_30_20.want` x13: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.50_30_20.savings` x13: long-02_student_loans (expected 223.0, got 0.0); long-03_card_overspender (expected 3743.9333, got 7056.6)
- `e2e.goals_5_3.savings` x13: long-02_student_loans (expected 223.0, got 0.0); long-03_card_overspender (expected 3743.9333, got 7056.6)
- `e2e.income` x12: long-02_student_loans (expected 1555.0, got 74.0); long-04_goal_saver (expected 6552.0, got 8500.0)
- `e2e.goals_5_3.want` x11: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.current.goal` x10: long-03_card_overspender (expected off_track, got None); long-04_goal_saver (expected off_track, got None)
- `e2e.50_30_20.goal` x10: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got None)
- `e2e.goals_5_3.goal` x10: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got None)
