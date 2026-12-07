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
| Run errors | 3 | 11 | 1 | 2 |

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
| e2e | 51.4% / 0.0% | 42.4% / 0.0% | 50.6% / 0.0% | 27.9% / 0.0% |

## Input phase and memory

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Ready/clarify status correct | 54.7% | 74.6% | 53.1% | 13.9% |
| Asked for the missing field | - | - | - | - |
| Item F1 | 71.8% | 72.6% | 65.0% | 46.6% |
| Amount accuracy | 89.2% | 89.4% | 95.4% | 63.9% |
| Need/want label accuracy | 92.6% | 100.0% | 97.9% | 96.5% |
| Exact profile | 5.1% | 5.6% | 4.4% | 3.0% |
| Update probes passed | 70.0% | 80.0% | 71.5% | 70.4% |
| Stale values | 6.9% | 7.1% | 7.9% | 3.5% |

Update probes passed, by event:

| Event | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| add_one_time | 76.9% (0.0% stale) | 66.7% (0.0% stale) | 60.0% (0.0% stale) | 71.4% (0.0% stale) |
| change_debt | 93.8% (0.0% stale) | 100.0% (0.0% stale) | 90.0% (0.0% stale) | 89.5% (0.0% stale) |
| change_goal | 81.8% (9.1% stale) | 71.4% (0.0% stale) | 92.9% (7.1% stale) | 21.4% (0.0% stale) |
| change_one_time | 40.0% (20.0% stale) | 100.0% (0.0% stale) | 50.0% (16.7% stale) | 60.0% (0.0% stale) |
| change_recurring | 78.8% (3.0% stale) | 80.0% (0.0% stale) | 82.9% (2.9% stale) | 82.9% (2.9% stale) |
| new_job | 33.3% (0.0% stale) | - | 25.0% (0.0% stale) | 50.0% (0.0% stale) |
| remove_debt | 40.0% (20.0% stale) | - | 40.0% (20.0% stale) | 40.0% (20.0% stale) |
| remove_goal | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 75.0% (0.0% stale) |
| remove_income | 0.0% (33.3% stale) | - | 71.4% (14.3% stale) | 28.6% (14.3% stale) |
| remove_one_time | 33.3% (55.6% stale) | 100.0% (0.0% stale) | 25.0% (75.0% stale) | 33.3% (50.0% stale) |
| remove_recurring | 86.7% (13.3% stale) | 100.0% (0.0% stale) | 85.0% (10.0% stale) | 100.0% (0.0% stale) |
| rent_change | 100.0% (0.0% stale) | - | 100.0% (0.0% stale) | 50.0% (0.0% stale) |
| scale_income | 25.0% (16.7% stale) | 0.0% (50.0% stale) | 14.3% (21.4% stale) | 7.7% (23.1% stale) |
| set_debt | 71.4% (0.0% stale) | 100.0% (0.0% stale) | 76.5% (0.0% stale) | 72.2% (0.0% stale) |
| set_goal | 71.4% (0.0% stale) | 83.3% (0.0% stale) | 93.3% (0.0% stale) | 80.0% (0.0% stale) |
| set_income | 76.2% (0.0% stale) | 50.0% (0.0% stale) | 75.0% (0.0% stale) | 73.1% (0.0% stale) |
| set_recurring | 85.0% (0.0% stale) | 100.0% (0.0% stale) | 83.0% (0.0% stale) | 91.2% (0.0% stale) |
| set_retirement | 76.9% (15.4% stale) | - | 72.7% (18.2% stale) | 78.6% (0.0% stale) |
| set_savings_balance | 36.7% (16.3% stale) | 60.0% (26.7% stale) | 42.4% (22.0% stale) | 39.6% (3.8% stale) |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| longform | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- | 0.0% · -/-/- |

## Most common failures

**deterministic / full_history**
- `e2e.50_30_20.savings` x11: long-01_commuter_diary (expected 3103.02, got 2655.7033); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.goals_5_3.savings` x11: long-01_commuter_diary (expected 3103.02, got 2655.7033); long-02_student_loans (expected 223.0, got 0.0)
- `e2e.current.need` x10: long-02_student_loans (expected 1332.0, got 1637.0); long-03_card_overspender (expected 3136.6667, got 4495.0)
- `e2e.50_30_20.need` x10: long-02_student_loans (expected 1332.0, got 1637.0); long-03_card_overspender (expected 3136.6667, got 4495.0)
- `e2e.goals_5_3.need` x10: long-02_student_loans (expected 1332.0, got 1637.0); long-03_card_overspender (expected 3136.6667, got 4495.0)
- `e2e.50_30_20.want` x9: long-03_card_overspender (expected 285.0, got 0.0); long-04_goal_saver (expected 11.99, got 1890.0)
- `e2e.income` x8: long-02_student_loans (expected 1555.0, got 1198.0); long-03_card_overspender (expected 7165.6, got 6890.0)
- `e2e.current.want` x8: long-03_card_overspender (expected 285.0, got 0.0); long-04_goal_saver (expected 11.99, got 2300.0)
- `e2e.goals_5_3.want` x7: long-03_card_overspender (expected 285.0, got 0.0); long-07_pre_retiree (expected 425.0, got 0.0)
- `e2e.50_30_20.goal` x4: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.goals_5_3.goal` x4: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.50_30_20.feasible` x3: long-03_card_overspender (expected True, got False); long-11_barista_career_switch (expected False, got True)
- run errors: {'ExtractionError': 3}

**deterministic / rolling_summary**
- `e2e.current.need` x3: long-02_student_loans (expected 1332.0, got 1426.35); long-03_card_overspender (expected 3136.6667, got 4451.25)
- `e2e.current.want` x3: long-02_student_loans (expected 5.99, got 45.99); long-03_card_overspender (expected 285.0, got 487.8)
- `e2e.50_30_20.need` x3: long-02_student_loans (expected 1332.0, got 1426.35); long-03_card_overspender (expected 3136.6667, got 4451.25)
- `e2e.50_30_20.want` x3: long-02_student_loans (expected 0.0, got 45.99); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.50_30_20.savings` x3: long-02_student_loans (expected 223.0, got 3609.77); long-03_card_overspender (expected 3743.9333, got 0.0)
- `e2e.goals_5_3.need` x3: long-02_student_loans (expected 1332.0, got 1426.35); long-03_card_overspender (expected 3136.6667, got 4451.25)
- `e2e.goals_5_3.savings` x3: long-02_student_loans (expected 223.0, got 3609.77); long-03_card_overspender (expected 3743.9333, got 0.0)
- `e2e.50_30_20.goal` x3: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.goals_5_3.goal` x3: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- `e2e.income` x2: long-02_student_loans (expected 1555.0, got 5193.6); long-03_card_overspender (expected 7165.6, got 6890.0)
- `e2e.current.savings` x2: long-02_student_loans (expected 0.0, got 779.04); long-03_card_overspender (expected 1500.0, got 0.0)
- `e2e.50_30_20.feasible` x2: long-02_student_loans (expected False, got True); long-03_card_overspender (expected True, got False)
- run errors: {'ExtractionError': 11}

**deterministic / structured_temporal**
- `e2e.50_30_20.savings` x13: long-01_commuter_diary (expected 3103.02, got 2406.08); long-02_student_loans (expected 223.0, got 4121.61)
- `e2e.goals_5_3.savings` x13: long-01_commuter_diary (expected 3103.02, got 2406.08); long-02_student_loans (expected 223.0, got 4121.61)
- `e2e.current.need` x11: long-02_student_loans (expected 1332.0, got 1072.0); long-03_card_overspender (expected 3136.6667, got 4431.4)
- `e2e.50_30_20.need` x11: long-02_student_loans (expected 1332.0, got 1072.0); long-03_card_overspender (expected 3136.6667, got 4431.4)
- `e2e.50_30_20.want` x11: long-02_student_loans (expected 0.0, got 5.99); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.goals_5_3.need` x11: long-02_student_loans (expected 1332.0, got 1072.0); long-03_card_overspender (expected 3136.6667, got 4431.4)
- `e2e.goals_5_3.want` x11: long-02_student_loans (expected 0.0, got 5.99); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.income` x10: long-02_student_loans (expected 1555.0, got 5199.6); long-03_card_overspender (expected 7165.6, got 6890.0)
- `e2e.current.want` x9: long-04_goal_saver (expected 11.99, got 0.0); long-05_young_family (expected 15.99, got 0.0)
- `e2e.50_30_20.feasible` x6: long-02_student_loans (expected False, got True); long-03_card_overspender (expected True, got False)
- `e2e.goals_5_3.feasible` x4: long-02_student_loans (expected False, got True); long-06_freelancer_vague (expected False, got True)
- `e2e.50_30_20.goal` x4: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got off_track)
- run errors: {'IncompleteRead': 1}

**deterministic / transcript_retrieval**
- `e2e.current.want` x12: long-01_commuter_diary (expected 29.98, got 0.0); long-02_student_loans (expected 5.99, got 0.0)
- `e2e.50_30_20.savings` x12: long-01_commuter_diary (expected 3103.02, got 4938.5333); long-02_student_loans (expected 223.0, got 406.4667)
- `e2e.goals_5_3.savings` x12: long-01_commuter_diary (expected 3103.02, got 4938.5333); long-02_student_loans (expected 223.0, got 406.4667)
- `e2e.current.need` x11: long-01_commuter_diary (expected 1950.0, got 0.0); long-02_student_loans (expected 1332.0, got 0.0)
- `e2e.50_30_20.need` x11: long-01_commuter_diary (expected 1950.0, got 0.0); long-02_student_loans (expected 1332.0, got 0.0)
- `e2e.50_30_20.want` x11: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.goals_5_3.need` x11: long-01_commuter_diary (expected 1950.0, got 0.0); long-02_student_loans (expected 1332.0, got 0.0)
- `e2e.goals_5_3.want` x11: long-01_commuter_diary (expected 29.98, got 0.0); long-03_card_overspender (expected 285.0, got 0.0)
- `e2e.income` x11: long-02_student_loans (expected 1555.0, got 406.4667); long-03_card_overspender (expected 7165.6, got 6360.0)
- `e2e.50_30_20.goal` x11: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got None)
- `e2e.goals_5_3.goal` x11: long-03_card_overspender (expected met, got None); long-03_card_overspender (expected on_track, got None)
- `e2e.status` x10: long-01_commuter_diary (expected needs_attention, got on_track); long-02_student_loans (expected needs_attention, got on_track)
- run errors: {'ExtractionError': 2}
