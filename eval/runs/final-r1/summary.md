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
| e2e | 47.7% / 0.0% | 47.3% / 0.0% | 54.9% / 7.1% | 34.3% / 0.0% |

## Input phase and memory

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Ready/clarify status correct | 66.0% | 42.9% | 44.3% | 26.6% |
| Asked for the missing field | - | - | - | - |
| Item F1 | 81.1% | 74.5% | 78.1% | 76.3% |
| Amount accuracy | 89.9% | 89.8% | 95.6% | 75.1% |
| Need/want label accuracy | 95.0% | 97.1% | 96.2% | 97.6% |
| Exact profile | 7.9% | 4.8% | 5.4% | 7.6% |
| Update probes passed | 74.1% | 76.8% | 77.2% | 76.3% |
| Stale values | 6.4% | 4.8% | 5.2% | 4.1% |

Update probes passed, by event:

| Event | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| add_one_time | 62.5% (0.0% stale) | 68.8% (0.0% stale) | 75.0% (0.0% stale) | 75.0% (0.0% stale) |
| change_debt | 81.8% (0.0% stale) | 90.9% (0.0% stale) | 77.3% (0.0% stale) | 86.4% (0.0% stale) |
| change_goal | 80.0% (6.7% stale) | 66.7% (6.7% stale) | 80.0% (6.7% stale) | 46.7% (0.0% stale) |
| change_one_time | 50.0% (33.3% stale) | 66.7% (0.0% stale) | 50.0% (16.7% stale) | 50.0% (16.7% stale) |
| change_recurring | 84.6% (0.0% stale) | 79.5% (2.6% stale) | 92.3% (0.0% stale) | 84.6% (5.1% stale) |
| new_job | 40.0% (0.0% stale) | 60.0% (0.0% stale) | 80.0% (0.0% stale) | 80.0% (0.0% stale) |
| remove_debt | 40.0% (40.0% stale) | 40.0% (20.0% stale) | 40.0% (60.0% stale) | 20.0% (40.0% stale) |
| remove_goal | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 80.0% (0.0% stale) |
| remove_income | 75.0% (0.0% stale) | 87.5% (0.0% stale) | 87.5% (0.0% stale) | 75.0% (0.0% stale) |
| remove_one_time | 30.8% (61.5% stale) | 46.2% (53.8% stale) | 7.7% (84.6% stale) | 30.8% (61.5% stale) |
| remove_recurring | 86.4% (13.6% stale) | 86.4% (13.6% stale) | 90.9% (9.1% stale) | 86.4% (9.1% stale) |
| rent_change | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 83.3% (0.0% stale) |
| scale_income | 46.7% (20.0% stale) | 33.3% (13.3% stale) | 33.3% (6.7% stale) | 40.0% (0.0% stale) |
| set_debt | 70.0% (0.0% stale) | 60.0% (0.0% stale) | 60.0% (0.0% stale) | 70.0% (0.0% stale) |
| set_goal | 88.2% (0.0% stale) | 82.4% (0.0% stale) | 82.4% (0.0% stale) | 88.2% (0.0% stale) |
| set_income | 73.3% (6.7% stale) | 73.3% (0.0% stale) | 73.3% (0.0% stale) | 80.0% (0.0% stale) |
| set_recurring | 82.7% (0.0% stale) | 91.7% (0.0% stale) | 88.5% (0.0% stale) | 91.7% (0.0% stale) |
| set_retirement | 80.0% (13.3% stale) | 80.0% (13.3% stale) | 80.0% (0.0% stale) | 80.0% (13.3% stale) |
| set_savings_balance | 56.7% (11.9% stale) | 56.7% (9.0% stale) | 65.7% (9.0% stale) | 55.2% (4.5% stale) |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| longform | 0.0% · -/-/- | 0.0% · -/-/- | 7.1% · -/-/- | 0.0% · -/-/- |

## Most common failures

**deterministic / full_history**
- `e2e.50_30_20.savings` x14: long-01_commuter_diary (expected 3103.02, got 2914.9533); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x14: long-01_commuter_diary (expected 3103.02, got 2914.9533); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.need` x13: long-02_student_loans (expected 1332.0, got 1637.0); long-03_card_overspender (expected 3136.6667, got 4495.0)
- `e2e.50_30_20.need` x13: long-02_student_loans (expected 1332.0, got 1637.0); long-03_card_overspender (expected 3136.6667, got 4495.0)
- `e2e.goals_5_3.need` x13: long-02_student_loans (expected 1332.0, got 1637.0); long-03_card_overspender (expected 3136.6667, got 4495.0)
- `e2e.50_30_20.want` x12: long-03_card_overspender (expected 285.0, got 0.0); long-04_goal_saver (expected 11.99, got 911.99)
- `e2e.goals_5_3.want` x11: long-03_card_overspender (expected 285.0, got 0.0); long-05_young_family (expected 15.99, got 0.0)
- `e2e.current.want` x10: long-02_student_loans (expected 5.99, got 13.98); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.50_30_20.goal` x9: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.goals_5_3.goal` x8: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.income` x6: long-02_student_loans (expected 1555.0, got 638.0); long-05_young_family (expected 8471.6, got 8233.0)
- `e2e.status` x4: long-02_student_loans (expected needs_attention, got at_risk); long-05_young_family (expected needs_attention, got at_risk)

**deterministic / rolling_summary**
- `e2e.50_30_20.savings` x14: long-01_commuter_diary (expected 3103.02, got 3003.3533); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x14: long-01_commuter_diary (expected 3103.02, got 3003.3533); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.need` x13: long-02_student_loans (expected 1332.0, got 1816.8833); long-03_card_overspender (expected 3136.6667, got 4383.6)
- `e2e.50_30_20.need` x13: long-02_student_loans (expected 1332.0, got 1816.8833); long-03_card_overspender (expected 3136.6667, got 4383.6)
- `e2e.goals_5_3.need` x13: long-02_student_loans (expected 1332.0, got 1816.8833); long-03_card_overspender (expected 3136.6667, got 4383.6)
- `e2e.income` x10: long-02_student_loans (expected 1555.0, got 1006.96); long-05_young_family (expected 8471.6, got 8300.0)
- `e2e.current.want` x10: long-02_student_loans (expected 5.99, got 278.92); long-04_goal_saver (expected 11.99, got 17.74)
- `e2e.50_30_20.want` x10: long-04_goal_saver (expected 11.99, got 17.74); long-05_young_family (expected 15.99, got 0.0)
- `e2e.goals_5_3.want` x8: long-06_freelancer_vague (expected 0.0, got 346.99); long-07_pre_retiree (expected 425.0, got 225.0)
- `e2e.current.savings` x5: long-02_student_loans (expected 0.0, got 151.044); long-03_card_overspender (expected 1500.0, got 0.0)
- `e2e.50_30_20.goal` x5: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.goals_5_3.goal` x5: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)

**deterministic / structured_temporal**
- `e2e.50_30_20.savings` x12: long-01_commuter_diary (expected 3103.02, got 2418.29); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x12: long-01_commuter_diary (expected 3103.02, got 2418.29); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.need` x8: long-03_card_overspender (expected 3136.6667, got 4225.0); long-06_freelancer_vague (expected 3119.99, got 2297.0)
- `e2e.50_30_20.need` x8: long-03_card_overspender (expected 3136.6667, got 4225.0); long-06_freelancer_vague (expected 3119.99, got 2297.0)
- `e2e.50_30_20.goal` x8: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.goals_5_3.need` x8: long-03_card_overspender (expected 3136.6667, got 4225.0); long-06_freelancer_vague (expected 3119.99, got 2297.0)
- `e2e.goals_5_3.want` x8: long-03_card_overspender (expected 285.0, got 0.0); long-05_young_family (expected 15.99, got 0.0)
- `e2e.goals_5_3.goal` x8: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.income` x7: long-02_student_loans (expected 1555.0, got 450.0); long-05_young_family (expected 8471.6, got 2719.2)
- `e2e.50_30_20.want` x7: long-03_card_overspender (expected 285.0, got 0.0); long-05_young_family (expected 15.99, got 0.0)
- `e2e.50_30_20.feasible` x6: long-03_card_overspender (expected True, got False); long-06_freelancer_vague (expected False, got True)
- `e2e.status` x5: long-02_student_loans (expected needs_attention, got at_risk); long-05_young_family (expected needs_attention, got at_risk)

**deterministic / transcript_retrieval**
- `e2e.current.need` x14: long-01_commuter_diary (expected 1950.0, got 1850.0); long-02_student_loans (expected 1332.0, got 1027.0)
- `e2e.50_30_20.need` x14: long-01_commuter_diary (expected 1950.0, got 1850.0); long-02_student_loans (expected 1332.0, got 1027.0)
- `e2e.50_30_20.savings` x14: long-01_commuter_diary (expected 3103.02, got 3027.0433); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.need` x14: long-01_commuter_diary (expected 1950.0, got 1850.0); long-02_student_loans (expected 1332.0, got 1027.0)
- `e2e.goals_5_3.savings` x14: long-01_commuter_diary (expected 3103.02, got 3027.0433); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.want` x13: long-01_commuter_diary (expected 29.98, got 15.0); long-02_student_loans (expected 5.99, got 0.0)
- `e2e.50_30_20.want` x12: long-01_commuter_diary (expected 29.98, got 15.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.goals_5_3.want` x12: long-01_commuter_diary (expected 29.98, got 15.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.income` x12: long-02_student_loans (expected 1555.0, got 74.0); long-04_goal_saver (expected 6552.0, got 8560.0)
- `e2e.status` x8: long-02_student_loans (expected needs_attention, got at_risk); long-05_young_family (expected needs_attention, got on_track)
- `e2e.current.savings` x8: long-03_card_overspender (expected 1500.0, got 0.0); long-04_goal_saver (expected 2600.0, got 2300.0)
- `e2e.50_30_20.goal` x8: long-03_card_overspender (expected met, got None); long-05_young_family (expected on_track, got None)
