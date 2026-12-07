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
| Advice covers key issues | 100.0% | 96.2% | 100.0% | 100.0% |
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
| advice | 100.0% / 100.0% | 99.2% / 92.9% | 100.0% / 100.0% | 99.2% / 92.9% |
| e2e | 54.2% / 7.1% | 50.2% / 7.1% | 56.7% / 14.3% | 37.2% / 0.0% |

## Input phase and memory

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Ready/clarify status correct | 58.9% | 52.3% | 48.7% | 24.7% |
| Asked for the missing field | - | - | - | - |
| Item F1 | 79.3% | 75.3% | 78.6% | 75.7% |
| Amount accuracy | 91.1% | 92.1% | 95.7% | 76.4% |
| Need/want label accuracy | 95.4% | 96.3% | 97.6% | 98.4% |
| Exact profile | 8.0% | 4.2% | 5.4% | 7.6% |
| Update probes passed | 74.7% | 78.2% | 76.3% | 75.1% |
| Stale values | 5.0% | 5.4% | 5.0% | 4.1% |

Update probes passed, by event:

| Event | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| add_one_time | 50.0% (0.0% stale) | 87.5% (0.0% stale) | 81.2% (0.0% stale) | 87.5% (0.0% stale) |
| change_debt | 81.8% (0.0% stale) | 86.4% (0.0% stale) | 81.8% (0.0% stale) | 86.4% (0.0% stale) |
| change_goal | 86.7% (0.0% stale) | 93.3% (0.0% stale) | 80.0% (6.7% stale) | 40.0% (0.0% stale) |
| change_one_time | 50.0% (16.7% stale) | 66.7% (0.0% stale) | 50.0% (16.7% stale) | 33.3% (33.3% stale) |
| change_recurring | 76.9% (7.7% stale) | 89.7% (2.6% stale) | 89.7% (0.0% stale) | 87.2% (0.0% stale) |
| new_job | 80.0% (0.0% stale) | 60.0% (0.0% stale) | 80.0% (0.0% stale) | 80.0% (0.0% stale) |
| remove_debt | 20.0% (40.0% stale) | 20.0% (60.0% stale) | 20.0% (60.0% stale) | 20.0% (40.0% stale) |
| remove_goal | 100.0% (0.0% stale) | 60.0% (20.0% stale) | 100.0% (0.0% stale) | 80.0% (0.0% stale) |
| remove_income | 100.0% (0.0% stale) | 87.5% (0.0% stale) | 87.5% (0.0% stale) | 62.5% (0.0% stale) |
| remove_one_time | 46.2% (53.8% stale) | 46.2% (53.8% stale) | 38.5% (61.5% stale) | 38.5% (61.5% stale) |
| remove_recurring | 86.4% (13.6% stale) | 77.3% (22.7% stale) | 86.4% (9.1% stale) | 86.4% (9.1% stale) |
| rent_change | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 83.3% (0.0% stale) | 100.0% (0.0% stale) |
| scale_income | 46.7% (6.7% stale) | 40.0% (6.7% stale) | 33.3% (6.7% stale) | 26.7% (0.0% stale) |
| set_debt | 70.0% (0.0% stale) | 65.0% (0.0% stale) | 60.0% (0.0% stale) | 70.0% (0.0% stale) |
| set_goal | 88.2% (0.0% stale) | 88.2% (0.0% stale) | 88.2% (0.0% stale) | 88.2% (0.0% stale) |
| set_income | 80.0% (0.0% stale) | 76.7% (0.0% stale) | 73.3% (0.0% stale) | 80.0% (0.0% stale) |
| set_recurring | 83.3% (0.0% stale) | 89.7% (0.0% stale) | 87.2% (0.0% stale) | 88.5% (0.0% stale) |
| set_retirement | 80.0% (20.0% stale) | 80.0% (13.3% stale) | 80.0% (6.7% stale) | 80.0% (6.7% stale) |
| set_savings_balance | 55.2% (6.0% stale) | 58.2% (9.0% stale) | 58.2% (10.4% stale) | 53.7% (7.5% stale) |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| longform | 7.1% · -/-/- | 7.1% · -/-/- | 14.3% · -/-/- | 0.0% · -/-/- |

## Most common failures

**deterministic / full_history**
- `e2e.50_30_20.savings` x13: long-01_commuter_diary (expected 3103.02, got 2489.3133); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x12: long-01_commuter_diary (expected 3103.02, got 2489.3133); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.need` x11: long-02_student_loans (expected 1332.0, got 1277.0); long-03_card_overspender (expected 3136.6667, got 4495.0)
- `e2e.current.want` x11: long-02_student_loans (expected 5.99, got 13.98); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.50_30_20.need` x11: long-02_student_loans (expected 1332.0, got 1277.0); long-03_card_overspender (expected 3136.6667, got 4495.0)
- `e2e.goals_5_3.need` x11: long-02_student_loans (expected 1332.0, got 1277.0); long-03_card_overspender (expected 3136.6667, got 4495.0)
- `e2e.50_30_20.want` x11: long-03_card_overspender (expected 285.0, got 0.0); long-04_goal_saver (expected 11.99, got 1890.0)
- `e2e.goals_5_3.want` x9: long-03_card_overspender (expected 285.0, got 0.0); long-05_young_family (expected 15.99, got 0.0)
- `e2e.income` x5: long-02_student_loans (expected 1555.0, got 638.0); long-04_goal_saver (expected 6552.0, got 6300.0)
- `e2e.50_30_20.goal` x5: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.goals_5_3.goal` x5: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.status` x4: long-02_student_loans (expected needs_attention, got at_risk); long-05_young_family (expected needs_attention, got at_risk)

**deterministic / rolling_summary**
- `e2e.current.need` x13: long-02_student_loans (expected 1332.0, got 1543.2933); long-03_card_overspender (expected 3136.6667, got 3334.25)
- `e2e.50_30_20.need` x13: long-02_student_loans (expected 1332.0, got 1543.2933); long-03_card_overspender (expected 3136.6667, got 3334.25)
- `e2e.50_30_20.savings` x13: long-02_student_loans (expected 223.0, got 0.0); long-03_card_overspender (expected 3743.9333, got 0.0)
- `e2e.goals_5_3.need` x13: long-02_student_loans (expected 1332.0, got 1543.2933); long-03_card_overspender (expected 3136.6667, got 3334.25)
- `e2e.goals_5_3.savings` x13: long-02_student_loans (expected 223.0, got 0.0); long-03_card_overspender (expected 3743.9333, got 0.0)
- `e2e.income` x11: long-02_student_loans (expected 1555.0, got 1185.2667); long-05_young_family (expected 8471.6, got 7010.0)
- `e2e.50_30_20.want` x10: long-03_card_overspender (expected 285.0, got 0.0); long-05_young_family (expected 15.99, got 0.0)
- `e2e.goals_5_3.want` x10: long-03_card_overspender (expected 285.0, got 0.0); long-05_young_family (expected 15.99, got 0.0)
- `e2e.current.want` x9: long-02_student_loans (expected 5.99, got 166.3533); long-03_card_overspender (expected 285.0, got 327.8)
- `e2e.50_30_20.goal` x7: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.goals_5_3.goal` x7: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.50_30_20.feasible` x5: long-03_card_overspender (expected True, got False); long-06_freelancer_vague (expected False, got True)

**deterministic / structured_temporal**
- `e2e.50_30_20.savings` x12: long-01_commuter_diary (expected 3103.02, got 2458.29); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x12: long-01_commuter_diary (expected 3103.02, got 2458.29); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.need` x9: long-02_student_loans (expected 1332.0, got 1032.75); long-03_card_overspender (expected 3136.6667, got 4210.0)
- `e2e.50_30_20.need` x9: long-02_student_loans (expected 1332.0, got 1032.75); long-03_card_overspender (expected 3136.6667, got 4210.0)
- `e2e.goals_5_3.need` x9: long-02_student_loans (expected 1332.0, got 1032.75); long-03_card_overspender (expected 3136.6667, got 4210.0)
- `e2e.50_30_20.want` x7: long-03_card_overspender (expected 285.0, got 0.0); long-05_young_family (expected 15.99, got 0.0)
- `e2e.50_30_20.goal` x7: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.income` x6: long-02_student_loans (expected 1555.0, got 450.0); long-05_young_family (expected 8471.6, got 4009.2)
- `e2e.goals_5_3.want` x6: long-03_card_overspender (expected 285.0, got 0.0); long-05_young_family (expected 15.99, got 0.0)
- `e2e.goals_5_3.goal` x6: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.current.savings` x5: long-03_card_overspender (expected 1500.0, got 0.0); long-07_pre_retiree (expected 2708.33, got 0.0)
- `e2e.current.retirement` x5: long-07_pre_retiree (expected True, got False); long-09_long_memory (expected True, got None)

**deterministic / transcript_retrieval**
- `e2e.50_30_20.savings` x14: long-01_commuter_diary (expected 3103.02, got 2660.4533); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x14: long-01_commuter_diary (expected 3103.02, got 2660.4533); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.want` x12: long-01_commuter_diary (expected 29.98, got 11.99); long-02_student_loans (expected 5.99, got 0.0)
- `e2e.current.need` x12: long-02_student_loans (expected 1332.0, got 1027.0); long-03_card_overspender (expected 3136.6667, got 1606.6667)
- `e2e.50_30_20.need` x12: long-02_student_loans (expected 1332.0, got 1027.0); long-03_card_overspender (expected 3136.6667, got 1606.6667)
- `e2e.goals_5_3.need` x12: long-02_student_loans (expected 1332.0, got 1027.0); long-03_card_overspender (expected 3136.6667, got 1606.6667)
- `e2e.50_30_20.want` x11: long-01_commuter_diary (expected 29.98, got 11.99); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.goals_5_3.want` x11: long-01_commuter_diary (expected 29.98, got 11.99); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.income` x10: long-02_student_loans (expected 1555.0, got 375.2); long-03_card_overspender (expected 7165.6, got 6890.0)
- `e2e.50_30_20.goal` x10: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.goals_5_3.goal` x10: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.goals_5_3.feasible` x8: long-03_card_overspender (expected False, got True); long-06_freelancer_vague (expected False, got True)
