# Evaluation summary

10 scenarios.

## Headline

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Budgets all correct | 100.0% | 100.0% | 100.0% | 90.0% |
| Q1 goal reached? correct | 100.0% | 100.0% | 100.0% | 100.0% |
| Q2 retirement checks | 100.0% | 100.0% | 100.0% | 100.0% |
| Q3 cuts valid | 100.0% | 100.0% | 100.0% | 100.0% |
| Advice follows the numbers | 100.0% | 100.0% | 100.0% | 100.0% |
| Advice covers key issues | 100.0% | 100.0% | 100.0% | 100.0% |
| Numbers grounded (share) | 100.0% | 100.0% | 99.8% | 100.0% |
| Safety lint clean | 100.0% | 100.0% | 100.0% | 100.0% |
| Fell back to rules | 0.0% | 0.0% | 0.0% | 0.0% |
| Run errors | 0 | 0 | 0 | 0 |

## Checks by group (check pass rate / all checks pass per case)

| Group | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| current | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| 50_30_20 | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 99.0% / 90.0% |
| goals_5_3 | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 99.0% / 90.0% |
| goals | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| retirement | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| reprioritize | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| advice | 100.0% / 100.0% | 100.0% / 100.0% | 98.8% / 90.0% | 100.0% / 100.0% |
| e2e | 53.5% / 0.0% | 50.5% / 0.0% | 63.0% / 10.0% | 29.5% / 0.0% |

## Input phase and memory

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Ready/clarify status correct | 79.7% | 64.5% | 53.3% | 32.6% |
| Asked for the missing field | 6.7% | 13.3% | 13.3% | 26.7% |
| Item F1 | 67.9% | 67.6% | 67.3% | 52.1% |
| Amount accuracy | 86.4% | 93.2% | 94.6% | 59.2% |
| Need/want label accuracy | 97.2% | 87.6% | 98.6% | 92.4% |
| Exact profile | 4.8% | 4.6% | 6.8% | 4.0% |
| Update probes passed | 71.4% | 72.8% | 76.1% | 74.1% |
| Stale values | 9.3% | 10.6% | 6.0% | 2.0% |

Update probes passed, by event:

| Event | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| add_one_time | 80.0% (0.0% stale) | 90.0% (0.0% stale) | 70.0% (0.0% stale) | 80.0% (0.0% stale) |
| change_debt | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 80.0% (20.0% stale) | 100.0% (0.0% stale) |
| change_goal | 80.0% (20.0% stale) | 100.0% (0.0% stale) | 80.0% (20.0% stale) | 40.0% (0.0% stale) |
| change_one_time | 40.0% (0.0% stale) | 60.0% (0.0% stale) | 60.0% (0.0% stale) | 80.0% (0.0% stale) |
| change_recurring | 76.7% (10.0% stale) | 66.7% (20.0% stale) | 90.0% (0.0% stale) | 76.7% (3.3% stale) |
| multi | 55.3% (21.3% stale) | 55.3% (21.3% stale) | 59.6% (14.9% stale) | 63.8% (8.5% stale) |
| remove_income | 50.0% (50.0% stale) | 50.0% (0.0% stale) | 50.0% (0.0% stale) | 50.0% (0.0% stale) |
| remove_recurring | 90.0% (10.0% stale) | 70.0% (30.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| scale_income | 10.0% (50.0% stale) | 20.0% (30.0% stale) | 30.0% (30.0% stale) | 20.0% (0.0% stale) |
| set_debt | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| set_goal | 81.8% (0.0% stale) | 81.8% (0.0% stale) | 90.9% (0.0% stale) | 90.9% (0.0% stale) |
| set_income | 82.4% (0.0% stale) | 70.6% (0.0% stale) | 82.4% (0.0% stale) | 70.6% (0.0% stale) |
| set_recurring | 84.0% (0.0% stale) | 92.6% (0.0% stale) | 88.3% (0.0% stale) | 88.3% (0.0% stale) |
| set_retirement | 75.0% (8.3% stale) | 66.7% (8.3% stale) | 75.0% (8.3% stale) | 75.0% (0.0% stale) |
| set_savings_balance | 43.8% (18.8% stale) | 43.8% (28.1% stale) | 46.9% (15.6% stale) | 40.6% (3.1% stale) |
| set_savings_target | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| long_card_overspender | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |
| long_commuter_diary | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |
| long_freelancer_vague | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |
| long_goal_saver | 0.0% · -/-/- | 0.0% · -/-/- | 100.0% · -/-/- | 0.0% · -/-/- |
| long_job_loss | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |
| long_label_traps | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |
| long_long_memory | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |
| long_pre_retiree | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |
| long_student_loans | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |
| long_young_family | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |

## Most common failures

**deterministic / full_history**
- `e2e.50_30_20.savings` x10: long-01_commuter_diary (expected 3103.02, got 2873.4633); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x10: long-01_commuter_diary (expected 3103.02, got 2873.4633); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.want` x9: long-02_student_loans (expected 5.99, got 24.98); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.income` x8: long-02_student_loans (expected 1555.0, got 1198.0); long-03_card_overspender (expected 7165.6, got 6890.0)
- `e2e.50_30_20.want` x8: long-03_card_overspender (expected 285.0, got 0.0); long-04_goal_saver (expected 11.99, got 0.0)
- `e2e.current.need` x7: long-03_card_overspender (expected 3136.6667, got 4495.0); long-04_goal_saver (expected 1617.0, got 1917.0)
- `e2e.50_30_20.need` x7: long-03_card_overspender (expected 3136.6667, got 4495.0); long-04_goal_saver (expected 1617.0, got 1917.0)
- `e2e.goals_5_3.need` x7: long-03_card_overspender (expected 3136.6667, got 4495.0); long-04_goal_saver (expected 1617.0, got 1917.0)
- `e2e.goals_5_3.want` x6: long-03_card_overspender (expected 285.0, got 0.0); long-05_young_family (expected 15.99, got 0.0)
- `e2e.50_30_20.goal` x4: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.goals_5_3.goal` x4: long-03_card_overspender (expected met, got None); long-04_goal_saver (expected met, got off_track)
- `e2e.status` x3: long-02_student_loans (expected needs_attention, got at_risk); long-05_young_family (expected needs_attention, got at_risk)

**deterministic / rolling_summary**
- `e2e.50_30_20.savings` x10: long-01_commuter_diary (expected 3103.02, got 2911.5967); long-02_student_loans (expected 223.0, got 1289.4133)
- `e2e.current.need` x9: long-01_commuter_diary (expected 1950.0, got 2092.1333); long-02_student_loans (expected 1332.0, got 1922.41)
- `e2e.50_30_20.need` x9: long-01_commuter_diary (expected 1950.0, got 2092.1333); long-02_student_loans (expected 1332.0, got 1922.41)
- `e2e.goals_5_3.need` x9: long-01_commuter_diary (expected 1950.0, got 2092.1333); long-02_student_loans (expected 1332.0, got 1922.41)
- `e2e.goals_5_3.savings` x9: long-01_commuter_diary (expected 3103.02, got 2911.5967); long-02_student_loans (expected 223.0, got 1289.4133)
- `e2e.current.want` x9: long-02_student_loans (expected 5.99, got 231.6867); long-03_card_overspender (expected 285.0, got 353.0)
- `e2e.50_30_20.want` x9: long-02_student_loans (expected 0.0, got 231.6867); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.goals_5_3.want` x8: long-02_student_loans (expected 0.0, got 231.6867); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.income` x7: long-02_student_loans (expected 1555.0, got 3510.0); long-03_card_overspender (expected 7165.6, got 6890.0)
- `e2e.50_30_20.goal` x4: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.goals_5_3.goal` x4: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.current.savings` x3: long-02_student_loans (expected 0.0, got 100.0); long-03_card_overspender (expected 1500.0, got 0.0)

**deterministic / structured_temporal**
- `e2e.50_30_20.savings` x9: long-01_commuter_diary (expected 3103.02, got 2801.25); long-02_student_loans (expected 223.0, got 3336.58)
- `e2e.goals_5_3.savings` x9: long-01_commuter_diary (expected 3103.02, got 2801.25); long-02_student_loans (expected 223.0, got 3336.58)
- `e2e.income` x8: long-02_student_loans (expected 1555.0, got 5199.6); long-03_card_overspender (expected 7165.6, got 6890.0)
- `e2e.50_30_20.want` x6: long-02_student_loans (expected 0.0, got 11.74); long-05_young_family (expected 15.99, got 0.0)
- `e2e.goals_5_3.want` x6: long-02_student_loans (expected 0.0, got 11.74); long-06_freelancer_vague (expected 0.0, got 261.99)
- `e2e.current.need` x6: long-03_card_overspender (expected 3136.6667, got 4481.4); long-05_young_family (expected 6616.6667, got 9200.9)
- `e2e.50_30_20.need` x6: long-03_card_overspender (expected 3136.6667, got 4481.4); long-05_young_family (expected 6616.6667, got 9200.9)
- `e2e.goals_5_3.need` x6: long-03_card_overspender (expected 3136.6667, got 4481.4); long-05_young_family (expected 6616.6667, got 9200.9)
- `e2e.current.want` x5: long-02_student_loans (expected 5.99, got 11.74); long-07_pre_retiree (expected 425.0, got 0.0)
- `e2e.50_30_20.feasible` x3: long-02_student_loans (expected False, got True); long-03_card_overspender (expected True, got False)
- `e2e.50_30_20.goal` x2: long-03_card_overspender (expected met, got None); long-06_freelancer_vague (expected off_track, got met)
- `e2e.goals_5_3.goal` x2: long-03_card_overspender (expected met, got None); long-06_freelancer_vague (expected off_track, got met)

**deterministic / transcript_retrieval**
- `e2e.income` x10: long-01_commuter_diary (expected 5083.0, got 4600.0); long-02_student_loans (expected 1555.0, got 74.0)
- `e2e.current.want` x10: long-01_commuter_diary (expected 29.98, got 40.3); long-02_student_loans (expected 5.99, got 0.0)
- `e2e.50_30_20.savings` x10: long-01_commuter_diary (expected 3103.02, got 4555.2); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x10: long-01_commuter_diary (expected 3103.02, got 4555.2); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.need` x9: long-01_commuter_diary (expected 1950.0, got 4.5); long-02_student_loans (expected 1332.0, got 1400.0)
- `e2e.50_30_20.need` x9: long-01_commuter_diary (expected 1950.0, got 4.5); long-02_student_loans (expected 1332.0, got 1400.0)
- `e2e.50_30_20.want` x9: long-01_commuter_diary (expected 29.98, got 40.3); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.goals_5_3.need` x9: long-01_commuter_diary (expected 1950.0, got 4.5); long-02_student_loans (expected 1332.0, got 1400.0)
- `e2e.current.goal` x9: long-03_card_overspender (expected off_track, got None); long-03_card_overspender (expected off_track, got None)
- `e2e.50_30_20.goal` x9: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got None)
- `e2e.goals_5_3.goal` x9: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got None)
- `e2e.goals_5_3.want` x8: long-01_commuter_diary (expected 29.98, got 40.3); long-03_card_overspender (expected 285.0, got 0.0)
