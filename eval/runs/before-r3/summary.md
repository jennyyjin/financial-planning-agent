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
| Advice covers key issues | 96.0% | 100.0% | 100.0% | 100.0% |
| Numbers grounded (share) | 100.0% | 99.5% | 100.0% | 100.0% |
| Safety lint clean | 100.0% | 100.0% | 100.0% | 100.0% |
| Fell back to rules | 0.0% | 0.0% | 0.0% | 0.0% |
| Run errors | 3 | 10 | 0 | 4 |

## Checks by group (check pass rate / all checks pass per case)

| Group | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| current | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| 50_30_20 | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| goals_5_3 | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| goals | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| retirement | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| reprioritize | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| advice | 99.0% / 90.9% | 97.1% / 75.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| e2e | 52.7% / 0.0% | 45.8% / 0.0% | 48.4% / 0.0% | 27.0% / 0.0% |

## Input phase and memory

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Ready/clarify status correct | 59.6% | 64.7% | 39.1% | 12.4% |
| Asked for the missing field | - | - | - | - |
| Item F1 | 71.7% | 74.7% | 65.2% | 46.0% |
| Amount accuracy | 89.8% | 91.1% | 93.6% | 57.8% |
| Need/want label accuracy | 93.4% | 99.8% | 98.0% | 98.8% |
| Exact profile | 5.0% | 5.8% | 3.9% | 4.1% |
| Update probes passed | 69.3% | 75.2% | 69.9% | 69.0% |
| Stale values | 7.7% | 6.8% | 8.1% | 3.6% |

Update probes passed, by event:

| Event | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| add_one_time | 78.6% (0.0% stale) | 75.0% (0.0% stale) | 62.5% (0.0% stale) | 80.0% (0.0% stale) |
| change_debt | 88.9% (0.0% stale) | 70.0% (0.0% stale) | 86.4% (4.5% stale) | 87.5% (0.0% stale) |
| change_goal | 66.7% (8.3% stale) | 85.7% (0.0% stale) | 93.3% (6.7% stale) | 16.7% (0.0% stale) |
| change_one_time | 60.0% (20.0% stale) | 100.0% (0.0% stale) | 50.0% (16.7% stale) | 60.0% (0.0% stale) |
| change_recurring | 78.8% (6.1% stale) | 77.8% (0.0% stale) | 82.1% (5.1% stale) | 88.9% (3.7% stale) |
| new_job | 25.0% (0.0% stale) | - | 20.0% (0.0% stale) | 75.0% (0.0% stale) |
| remove_debt | 60.0% (20.0% stale) | 33.3% (33.3% stale) | 40.0% (20.0% stale) | 33.3% (33.3% stale) |
| remove_goal | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 75.0% (0.0% stale) |
| remove_income | 33.3% (0.0% stale) | - | 12.5% (12.5% stale) | 57.1% (0.0% stale) |
| remove_one_time | 20.0% (70.0% stale) | 100.0% (0.0% stale) | 23.1% (76.9% stale) | 22.2% (66.7% stale) |
| remove_recurring | 75.0% (25.0% stale) | 100.0% (0.0% stale) | 77.3% (13.6% stale) | 100.0% (0.0% stale) |
| rent_change | 100.0% (0.0% stale) | - | 100.0% (0.0% stale) | 50.0% (0.0% stale) |
| scale_income | 25.0% (41.7% stale) | 0.0% (50.0% stale) | 13.3% (20.0% stale) | 11.1% (22.2% stale) |
| set_debt | 69.2% (0.0% stale) | 80.0% (0.0% stale) | 65.0% (0.0% stale) | 73.3% (0.0% stale) |
| set_goal | 78.6% (0.0% stale) | 66.7% (0.0% stale) | 88.2% (0.0% stale) | 69.2% (0.0% stale) |
| set_income | 73.7% (0.0% stale) | 66.7% (0.0% stale) | 70.0% (3.3% stale) | 87.0% (0.0% stale) |
| set_recurring | 83.9% (0.0% stale) | 91.2% (0.0% stale) | 85.3% (0.0% stale) | 82.2% (0.0% stale) |
| set_retirement | 90.9% (9.1% stale) | 66.7% (33.3% stale) | 73.3% (13.3% stale) | 69.2% (0.0% stale) |
| set_savings_balance | 34.0% (13.2% stale) | 58.8% (23.5% stale) | 43.3% (19.4% stale) | 40.0% (4.4% stale) |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| longform | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |

## Most common failures

**deterministic / full_history**
- `e2e.50_30_20.savings` x11: long-01_commuter_diary (expected 3103.02, got 2513.17); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x10: long-01_commuter_diary (expected 3103.02, got 2513.17); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.50_30_20.want` x9: long-03_card_overspender (expected 285.0, got 0.0); long-04_goal_saver (expected 11.99, got 0.0)
- `e2e.current.want` x8: long-02_student_loans (expected 5.99, got 0.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.income` x7: long-01_commuter_diary (expected 5083.0, got 4600.0); long-02_student_loans (expected 1555.0, got 638.0)
- `e2e.current.need` x7: long-02_student_loans (expected 1332.0, got 1637.0); long-03_card_overspender (expected 3136.6667, got 4495.0)
- `e2e.50_30_20.need` x7: long-02_student_loans (expected 1332.0, got 1637.0); long-03_card_overspender (expected 3136.6667, got 4495.0)
- `e2e.goals_5_3.need` x7: long-02_student_loans (expected 1332.0, got 1637.0); long-03_card_overspender (expected 3136.6667, got 4495.0)
- `e2e.goals_5_3.want` x7: long-03_card_overspender (expected 285.0, got 0.0); long-07_pre_retiree (expected 425.0, got 0.0)
- `e2e.50_30_20.goal` x4: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.goals_5_3.goal` x4: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.current.goal` x3: long-03_card_overspender (expected off_track, got None); long-13_teacher_side_gig (expected off_track, got None)
- run errors: {'ExtractionError': 3}

**deterministic / rolling_summary**
- `e2e.current.need` x4: long-02_student_loans (expected 1332.0, got 1547.19); long-03_card_overspender (expected 3136.6667, got 4227.45)
- `e2e.50_30_20.need` x4: long-02_student_loans (expected 1332.0, got 1547.19); long-03_card_overspender (expected 3136.6667, got 4227.45)
- `e2e.50_30_20.savings` x4: long-02_student_loans (expected 223.0, got 3565.8833); long-03_card_overspender (expected 3743.9333, got 2377.55)
- `e2e.goals_5_3.need` x4: long-02_student_loans (expected 1332.0, got 1547.19); long-03_card_overspender (expected 3136.6667, got 4227.45)
- `e2e.goals_5_3.savings` x4: long-02_student_loans (expected 223.0, got 3565.8833); long-03_card_overspender (expected 3743.9333, got 2377.55)
- `e2e.income` x3: long-02_student_loans (expected 1555.0, got 5193.6); long-03_card_overspender (expected 7165.6, got 6890.0)
- `e2e.current.want` x3: long-02_student_loans (expected 5.99, got 80.5267); long-04_goal_saver (expected 11.99, got 88.39)
- `e2e.50_30_20.want` x3: long-02_student_loans (expected 0.0, got 80.5267); long-04_goal_saver (expected 11.99, got 88.39)
- `e2e.50_30_20.feasible` x2: long-02_student_loans (expected False, got True); long-03_card_overspender (expected True, got False)
- `e2e.goals_5_3.want` x2: long-02_student_loans (expected 0.0, got 80.5267); long-07_pre_retiree (expected 425.0, got 2933.0)
- `e2e.50_30_20.goal` x2: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.goals_5_3.goal` x2: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- run errors: {'ExtractionError': 10}

**deterministic / structured_temporal**
- `e2e.50_30_20.savings` x14: long-01_commuter_diary (expected 3103.02, got 2270.3); long-02_student_loans (expected 223.0, got 3861.61)
- `e2e.goals_5_3.savings` x14: long-01_commuter_diary (expected 3103.02, got 2270.3); long-02_student_loans (expected 223.0, got 3861.61)
- `e2e.income` x11: long-02_student_loans (expected 1555.0, got 5199.6); long-03_card_overspender (expected 7165.6, got 6890.0)
- `e2e.50_30_20.want` x11: long-02_student_loans (expected 0.0, got 5.99); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.goals_5_3.want` x11: long-02_student_loans (expected 0.0, got 5.99); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.current.want` x10: long-03_card_overspender (expected 285.0, got 0.0); long-04_goal_saver (expected 11.99, got 0.0)
- `e2e.current.need` x10: long-04_goal_saver (expected 1617.0, got 1730.25); long-06_freelancer_vague (expected 3119.99, got 2470.79)
- `e2e.50_30_20.need` x10: long-04_goal_saver (expected 1617.0, got 1730.25); long-06_freelancer_vague (expected 3119.99, got 2470.79)
- `e2e.goals_5_3.need` x10: long-04_goal_saver (expected 1617.0, got 1730.25); long-06_freelancer_vague (expected 3119.99, got 2470.79)
- `e2e.50_30_20.feasible` x7: long-02_student_loans (expected False, got True); long-03_card_overspender (expected True, got False)
- `e2e.goals_5_3.feasible` x6: long-02_student_loans (expected False, got True); long-06_freelancer_vague (expected False, got True)
- `e2e.50_30_20.goal` x6: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)

**deterministic / transcript_retrieval**
- `e2e.income` x10: long-01_commuter_diary (expected 5083.0, got 4600.0); long-03_card_overspender (expected 7165.6, got 6360.0)
- `e2e.current.want` x10: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 49.0)
- `e2e.50_30_20.want` x10: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 49.0)
- `e2e.50_30_20.savings` x10: long-01_commuter_diary (expected 3103.02, got 4600.0); long-03_card_overspender (expected 3743.9333, got 6261.0)
- `e2e.goals_5_3.want` x10: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 49.0)
- `e2e.goals_5_3.savings` x10: long-01_commuter_diary (expected 3103.02, got 4600.0); long-03_card_overspender (expected 3743.9333, got 6261.0)
- `e2e.current.need` x9: long-01_commuter_diary (expected 1950.0, got 0.0); long-03_card_overspender (expected 3136.6667, got 50.0)
- `e2e.50_30_20.need` x9: long-01_commuter_diary (expected 1950.0, got 0.0); long-03_card_overspender (expected 3136.6667, got 50.0)
- `e2e.goals_5_3.need` x9: long-01_commuter_diary (expected 1950.0, got 0.0); long-03_card_overspender (expected 3136.6667, got 50.0)
- `e2e.current.goal` x9: long-03_card_overspender (expected off_track, got None); long-03_card_overspender (expected off_track, got None)
- `e2e.50_30_20.goal` x9: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got None)
- `e2e.goals_5_3.goal` x9: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got None)
- run errors: {'ExtractionError': 4}
