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
| Advice covers key issues | 96.7% | 100.0% | 100.0% | 96.2% |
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
| advice | 99.2% / 92.9% | 100.0% / 100.0% | 100.0% / 100.0% | 99.2% / 92.9% |
| e2e | 48.7% / 0.0% | 45.5% / 0.0% | 56.7% / 7.1% | 40.1% / 0.0% |

## Input phase and memory

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Ready/clarify status correct | 61.8% | 42.5% | 47.1% | 23.4% |
| Asked for the missing field | - | - | - | - |
| Item F1 | 80.1% | 76.8% | 78.7% | 71.3% |
| Amount accuracy | 90.9% | 91.3% | 96.3% | 72.0% |
| Need/want label accuracy | 96.4% | 97.4% | 96.3% | 97.6% |
| Exact profile | 6.6% | 4.1% | 5.6% | 6.6% |
| Update probes passed | 74.9% | 76.6% | 76.6% | 75.9% |
| Stale values | 7.1% | 4.8% | 4.6% | 4.8% |

Update probes passed, by event:

| Event | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| add_one_time | 62.5% (0.0% stale) | 68.8% (0.0% stale) | 75.0% (0.0% stale) | 81.2% (0.0% stale) |
| change_debt | 81.8% (4.5% stale) | 90.9% (0.0% stale) | 72.7% (0.0% stale) | 90.9% (0.0% stale) |
| change_goal | 73.3% (6.7% stale) | 86.7% (6.7% stale) | 80.0% (6.7% stale) | 53.3% (0.0% stale) |
| change_one_time | 50.0% (16.7% stale) | 50.0% (16.7% stale) | 50.0% (16.7% stale) | 66.7% (16.7% stale) |
| change_recurring | 87.2% (2.6% stale) | 84.6% (2.6% stale) | 92.3% (0.0% stale) | 84.6% (2.6% stale) |
| new_job | 80.0% (0.0% stale) | 80.0% (0.0% stale) | 80.0% (0.0% stale) | 60.0% (0.0% stale) |
| remove_debt | 40.0% (60.0% stale) | 40.0% (40.0% stale) | 20.0% (60.0% stale) | 40.0% (20.0% stale) |
| remove_goal | 100.0% (0.0% stale) | 80.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| remove_income | 100.0% (0.0% stale) | 87.5% (0.0% stale) | 50.0% (0.0% stale) | 62.5% (0.0% stale) |
| remove_one_time | 30.8% (69.2% stale) | 53.8% (46.2% stale) | 38.5% (61.5% stale) | 15.4% (76.9% stale) |
| remove_recurring | 86.4% (13.6% stale) | 77.3% (22.7% stale) | 86.4% (9.1% stale) | 90.9% (9.1% stale) |
| rent_change | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| scale_income | 20.0% (20.0% stale) | 40.0% (0.0% stale) | 40.0% (13.3% stale) | 20.0% (6.7% stale) |
| set_debt | 70.0% (0.0% stale) | 70.0% (0.0% stale) | 55.0% (0.0% stale) | 70.0% (0.0% stale) |
| set_goal | 88.2% (0.0% stale) | 82.4% (0.0% stale) | 88.2% (0.0% stale) | 88.2% (0.0% stale) |
| set_income | 83.3% (0.0% stale) | 70.0% (0.0% stale) | 80.0% (0.0% stale) | 76.7% (3.3% stale) |
| set_recurring | 83.3% (0.0% stale) | 88.5% (0.0% stale) | 87.8% (0.0% stale) | 88.5% (0.0% stale) |
| set_retirement | 73.3% (26.7% stale) | 80.0% (13.3% stale) | 80.0% (0.0% stale) | 80.0% (6.7% stale) |
| set_savings_balance | 58.2% (11.9% stale) | 55.2% (7.5% stale) | 61.2% (7.5% stale) | 59.7% (7.5% stale) |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| longform | 0.0% · -/-/- | 0.0% · -/-/- | 7.1% · -/-/- | 0.0% · -/-/- |

## Most common failures

**deterministic / full_history**
- `e2e.50_30_20.savings` x14: long-01_commuter_diary (expected 3103.02, got 2296.32); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x14: long-01_commuter_diary (expected 3103.02, got 2296.32); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.need` x13: long-02_student_loans (expected 1332.0, got 1637.0); long-03_card_overspender (expected 3136.6667, got 4495.0)
- `e2e.50_30_20.need` x13: long-02_student_loans (expected 1332.0, got 1637.0); long-03_card_overspender (expected 3136.6667, got 4495.0)
- `e2e.goals_5_3.need` x13: long-02_student_loans (expected 1332.0, got 1637.0); long-03_card_overspender (expected 3136.6667, got 4495.0)
- `e2e.50_30_20.want` x11: long-03_card_overspender (expected 285.0, got 0.0); long-04_goal_saver (expected 11.99, got 803.0)
- `e2e.income` x10: long-01_commuter_diary (expected 5083.0, got 4600.0); long-02_student_loans (expected 1555.0, got 638.0)
- `e2e.current.want` x10: long-02_student_loans (expected 5.99, got 13.98); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.goals_5_3.want` x10: long-03_card_overspender (expected 285.0, got 0.0); long-05_young_family (expected 15.99, got 0.0)
- `e2e.50_30_20.goal` x6: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.status` x5: long-02_student_loans (expected needs_attention, got at_risk); long-04_goal_saver (expected needs_attention, got at_risk)
- `e2e.50_30_20.feasible` x5: long-03_card_overspender (expected True, got False); long-04_goal_saver (expected True, got False)

**deterministic / rolling_summary**
- `e2e.50_30_20.savings` x14: long-01_commuter_diary (expected 3103.02, got 2962.5533); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.need` x13: long-01_commuter_diary (expected 1950.0, got 2075.6667); long-02_student_loans (expected 1332.0, got 1404.71)
- `e2e.50_30_20.need` x13: long-01_commuter_diary (expected 1950.0, got 2075.6667); long-02_student_loans (expected 1332.0, got 1404.71)
- `e2e.goals_5_3.need` x13: long-01_commuter_diary (expected 1950.0, got 2075.6667); long-02_student_loans (expected 1332.0, got 1404.71)
- `e2e.goals_5_3.savings` x13: long-01_commuter_diary (expected 3103.02, got 2962.5533); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.want` x12: long-02_student_loans (expected 5.99, got 127.1467); long-03_card_overspender (expected 285.0, got 353.0)
- `e2e.50_30_20.want` x12: long-03_card_overspender (expected 285.0, got 0.0); long-04_goal_saver (expected 11.99, got 113.3067)
- `e2e.income` x10: long-02_student_loans (expected 1555.0, got 597.6667); long-03_card_overspender (expected 7165.6, got 6890.0)
- `e2e.goals_5_3.want` x10: long-03_card_overspender (expected 285.0, got 0.0); long-05_young_family (expected 15.99, got 94.49)
- `e2e.current.savings` x5: long-02_student_loans (expected 0.0, got 89.65); long-03_card_overspender (expected 1500.0, got 0.0)
- `e2e.50_30_20.goal` x5: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.goals_5_3.goal` x5: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)

**deterministic / structured_temporal**
- `e2e.50_30_20.savings` x13: long-01_commuter_diary (expected 3103.02, got 2359.33); long-02_student_loans (expected 223.0, got 97.58)
- `e2e.goals_5_3.savings` x13: long-01_commuter_diary (expected 3103.02, got 2359.33); long-02_student_loans (expected 223.0, got 97.58)
- `e2e.current.need` x10: long-03_card_overspender (expected 3136.6667, got 4210.0); long-05_young_family (expected 6616.6667, got 8796.6667)
- `e2e.50_30_20.need` x10: long-03_card_overspender (expected 3136.6667, got 4210.0); long-05_young_family (expected 6616.6667, got 8796.6667)
- `e2e.goals_5_3.need` x10: long-03_card_overspender (expected 3136.6667, got 4210.0); long-05_young_family (expected 6616.6667, got 8796.6667)
- `e2e.50_30_20.want` x8: long-03_card_overspender (expected 285.0, got 0.0); long-06_freelancer_vague (expected 261.99, got 0.0)
- `e2e.income` x7: long-02_student_loans (expected 1555.0, got 1657.6); long-05_young_family (expected 8471.6, got 11158.4)
- `e2e.goals_5_3.want` x7: long-03_card_overspender (expected 285.0, got 0.0); long-07_pre_retiree (expected 425.0, got 275.0)
- `e2e.50_30_20.goal` x5: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.50_30_20.retirement` x5: long-07_pre_retiree (expected True, got False); long-09_long_memory (expected True, got None)
- `e2e.goals_5_3.retirement` x5: long-07_pre_retiree (expected True, got False); long-09_long_memory (expected True, got None)
- `e2e.goals_5_3.goal` x4: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)

**deterministic / transcript_retrieval**
- `e2e.current.need` x13: long-01_commuter_diary (expected 1950.0, got 1850.0); long-02_student_loans (expected 1332.0, got 950.0)
- `e2e.50_30_20.need` x13: long-01_commuter_diary (expected 1950.0, got 1850.0); long-02_student_loans (expected 1332.0, got 950.0)
- `e2e.goals_5_3.need` x13: long-01_commuter_diary (expected 1950.0, got 1850.0); long-02_student_loans (expected 1332.0, got 950.0)
- `e2e.50_30_20.savings` x13: long-02_student_loans (expected 223.0, got 0.0); long-03_card_overspender (expected 3743.9333, got 3535.3333)
- `e2e.goals_5_3.savings` x13: long-02_student_loans (expected 223.0, got 0.0); long-03_card_overspender (expected 3743.9333, got 3535.3333)
- `e2e.current.want` x12: long-01_commuter_diary (expected 29.98, got 11.99); long-02_student_loans (expected 5.99, got 0.0)
- `e2e.50_30_20.want` x12: long-01_commuter_diary (expected 29.98, got 11.99); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.income` x12: long-02_student_loans (expected 1555.0, got 74.0); long-03_card_overspender (expected 7165.6, got 6890.0)
- `e2e.goals_5_3.want` x10: long-01_commuter_diary (expected 29.98, got 11.99); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.50_30_20.goal` x10: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.goals_5_3.goal` x10: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.current.savings` x8: long-03_card_overspender (expected 1500.0, got 0.0); long-04_goal_saver (expected 2600.0, got 1400.0)
