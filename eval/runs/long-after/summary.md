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
| e2e | 47.5% / 0.0% | 54.5% / 0.0% | 49.0% / 0.0% | 29.5% / 0.0% |

## Input phase and memory

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Ready/clarify status correct | 71.3% | 50.9% | 67.0% | 27.3% |
| Asked for the missing field | - | - | - | - |
| Item F1 | 71.5% | 66.7% | 60.1% | 49.0% |
| Amount accuracy | 87.2% | 95.3% | 95.9% | 63.5% |
| Need/want label accuracy | 96.3% | 94.9% | 98.5% | 99.0% |
| Exact profile | 5.3% | 4.6% | 5.6% | 3.4% |
| Update probes passed | 77.5% | 80.9% | 79.2% | 71.5% |
| Stale values | 5.7% | 4.4% | 4.0% | 2.7% |

Update probes passed, by event:

| Event | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| add_one_time | 72.7% (0.0% stale) | 72.7% (0.0% stale) | 72.7% (0.0% stale) | 81.8% (0.0% stale) |
| change_debt | 91.7% (8.3% stale) | 91.7% (0.0% stale) | 91.7% (0.0% stale) | 100.0% (0.0% stale) |
| change_goal | 100.0% (0.0% stale) | 90.9% (0.0% stale) | 45.5% (9.1% stale) | 9.1% (0.0% stale) |
| change_one_time | 66.7% (16.7% stale) | 66.7% (16.7% stale) | 50.0% (16.7% stale) | 50.0% (0.0% stale) |
| change_recurring | 82.1% (3.6% stale) | 85.7% (3.6% stale) | 85.7% (0.0% stale) | 85.7% (3.6% stale) |
| new_job | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| remove_debt | 40.0% (20.0% stale) | 40.0% (20.0% stale) | 60.0% (20.0% stale) | 60.0% (0.0% stale) |
| remove_goal | 100.0% (0.0% stale) | 50.0% (0.0% stale) | 100.0% (0.0% stale) | 50.0% (0.0% stale) |
| remove_income | 100.0% (0.0% stale) | 75.0% (25.0% stale) | 100.0% (0.0% stale) | 25.0% (0.0% stale) |
| remove_one_time | 37.5% (62.5% stale) | 62.5% (37.5% stale) | 37.5% (62.5% stale) | 0.0% (75.0% stale) |
| remove_recurring | 90.9% (9.1% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 90.9% (0.0% stale) |
| rent_change | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 50.0% (0.0% stale) |
| scale_income | 27.3% (9.1% stale) | 54.5% (9.1% stale) | 45.5% (9.1% stale) | 36.4% (0.0% stale) |
| set_debt | 76.9% (0.0% stale) | 69.2% (0.0% stale) | 69.2% (0.0% stale) | 69.2% (0.0% stale) |
| set_goal | 90.9% (0.0% stale) | 90.9% (0.0% stale) | 90.9% (0.0% stale) | 100.0% (0.0% stale) |
| set_income | 76.2% (0.0% stale) | 81.0% (0.0% stale) | 76.2% (0.0% stale) | 61.9% (0.0% stale) |
| set_recurring | 88.3% (0.0% stale) | 88.3% (0.0% stale) | 88.3% (0.0% stale) | 91.5% (0.0% stale) |
| set_retirement | 71.4% (14.3% stale) | 71.4% (14.3% stale) | 71.4% (0.0% stale) | 57.1% (0.0% stale) |
| set_savings_balance | 57.5% (12.5% stale) | 72.5% (10.0% stale) | 77.5% (7.5% stale) | 50.0% (2.5% stale) |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| longform | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |

## Most common failures

**deterministic / full_history**
- `e2e.50_30_20.savings` x10: long-01_commuter_diary (expected 3103.02, got 3033.3333); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x10: long-01_commuter_diary (expected 3103.02, got 3033.3333); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.want` x9: long-01_commuter_diary (expected 29.98, got 0.0); long-02_student_loans (expected 5.99, got 0.0)
- `e2e.50_30_20.want` x9: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.current.need` x8: long-03_card_overspender (expected 3136.6667, got 4425.0); long-04_goal_saver (expected 1617.0, got 1582.0)
- `e2e.50_30_20.need` x8: long-03_card_overspender (expected 3136.6667, got 4425.0); long-04_goal_saver (expected 1617.0, got 1582.0)
- `e2e.goals_5_3.need` x8: long-03_card_overspender (expected 3136.6667, got 4425.0); long-04_goal_saver (expected 1617.0, got 1582.0)
- `e2e.goals_5_3.want` x7: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.50_30_20.goal` x7: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.goals_5_3.goal` x7: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.income` x6: long-02_student_loans (expected 1555.0, got 638.0); long-03_card_overspender (expected 7165.6, got 6635.0)
- `e2e.status` x4: long-01_commuter_diary (expected needs_attention, got on_track); long-02_student_loans (expected needs_attention, got at_risk)

**deterministic / rolling_summary**
- `e2e.50_30_20.savings` x10: long-01_commuter_diary (expected 3103.02, got 2684.58); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x10: long-01_commuter_diary (expected 3103.02, got 2684.58); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.need` x9: long-02_student_loans (expected 1332.0, got 1404.71); long-03_card_overspender (expected 3136.6667, got 4125.0)
- `e2e.50_30_20.need` x9: long-02_student_loans (expected 1332.0, got 1404.71); long-03_card_overspender (expected 3136.6667, got 4125.0)
- `e2e.goals_5_3.need` x9: long-02_student_loans (expected 1332.0, got 1404.71); long-03_card_overspender (expected 3136.6667, got 4125.0)
- `e2e.current.want` x8: long-02_student_loans (expected 5.99, got 166.4533); long-04_goal_saver (expected 11.99, got 92.48)
- `e2e.50_30_20.want` x8: long-03_card_overspender (expected 285.0, got 0.0); long-04_goal_saver (expected 11.99, got 92.48)
- `e2e.income` x7: long-02_student_loans (expected 1555.0, got 785.2667); long-03_card_overspender (expected 7165.6, got 6890.0)
- `e2e.goals_5_3.want` x6: long-05_young_family (expected 15.99, got 0.0); long-06_freelancer_vague (expected 0.0, got 346.99)
- `e2e.50_30_20.goal` x4: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.goals_5_3.goal` x4: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.current.savings` x3: long-02_student_loans (expected 0.0, got 117.79); long-03_card_overspender (expected 1500.0, got 0.0)

**deterministic / structured_temporal**
- `e2e.50_30_20.savings` x10: long-01_commuter_diary (expected 3103.02, got 2409.15); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x10: long-01_commuter_diary (expected 3103.02, got 2409.15); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.want` x9: long-01_commuter_diary (expected 29.98, got 0.0); long-02_student_loans (expected 5.99, got 0.0)
- `e2e.50_30_20.want` x9: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.current.need` x8: long-02_student_loans (expected 1332.0, got 1032.75); long-03_card_overspender (expected 3136.6667, got 4225.0)
- `e2e.50_30_20.need` x8: long-02_student_loans (expected 1332.0, got 1032.75); long-03_card_overspender (expected 3136.6667, got 4225.0)
- `e2e.goals_5_3.need` x8: long-02_student_loans (expected 1332.0, got 1032.75); long-03_card_overspender (expected 3136.6667, got 4225.0)
- `e2e.goals_5_3.want` x6: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.income` x5: long-02_student_loans (expected 1555.0, got 450.0); long-05_young_family (expected 8471.6, got 5299.2)
- `e2e.status` x5: long-02_student_loans (expected needs_attention, got at_risk); long-03_card_overspender (expected needs_attention, got at_risk)
- `e2e.current.savings` x5: long-03_card_overspender (expected 1500.0, got 0.0); long-04_goal_saver (expected 2600.0, got 1700.0)
- `e2e.50_30_20.goal` x5: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)

**deterministic / transcript_retrieval**
- `e2e.current.need` x10: long-01_commuter_diary (expected 1950.0, got 0.0); long-02_student_loans (expected 1332.0, got 1027.0)
- `e2e.current.want` x10: long-01_commuter_diary (expected 29.98, got 0.0); long-02_student_loans (expected 5.99, got 0.0)
- `e2e.50_30_20.need` x10: long-01_commuter_diary (expected 1950.0, got 0.0); long-02_student_loans (expected 1332.0, got 1027.0)
- `e2e.50_30_20.savings` x10: long-01_commuter_diary (expected 3103.02, got 4935.0333); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.need` x10: long-01_commuter_diary (expected 1950.0, got 0.0); long-02_student_loans (expected 1332.0, got 1027.0)
- `e2e.goals_5_3.savings` x10: long-01_commuter_diary (expected 3103.02, got 4935.0333); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.50_30_20.want` x9: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.income` x9: long-02_student_loans (expected 1555.0, got 74.0); long-03_card_overspender (expected 7165.6, got 0.0)
- `e2e.current.goal` x9: long-03_card_overspender (expected off_track, got None); long-03_card_overspender (expected off_track, got None)
- `e2e.50_30_20.goal` x9: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got None)
- `e2e.goals_5_3.goal` x9: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got None)
- `e2e.goals_5_3.want` x8: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 0.0)
