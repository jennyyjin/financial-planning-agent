# Evaluation summary

71 scenarios.

## Headline

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Budgets all correct | 98.6% | 100.0% | 98.6% | 100.0% |
| Q1 goal reached? correct | 100.0% | 100.0% | 100.0% | 100.0% |
| Q2 retirement checks | 100.0% | 100.0% | 100.0% | 100.0% |
| Q3 cuts valid | 100.0% | 100.0% | 100.0% | 100.0% |
| Advice follows the numbers | 100.0% | 100.0% | 100.0% | 100.0% |
| Advice covers key issues | 96.0% | 95.6% | 95.5% | 96.9% |
| Numbers grounded (share) | 100.0% | 100.0% | 100.0% | 100.0% |
| Safety lint clean | 100.0% | 100.0% | 100.0% | 100.0% |
| Fell back to rules | 0.0% | 0.0% | 0.0% | 0.0% |
| Run errors | 0 | 6 | 0 | 1 |

## Checks by group (check pass rate / all checks pass per case)

| Group | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| current | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| 50_30_20 | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| goals_5_3 | 99.9% / 98.6% | 100.0% / 100.0% | 99.9% / 98.6% | 100.0% / 100.0% |
| goals | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| retirement | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| reprioritize | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| advice | 98.7% / 88.7% | 98.7% / 90.8% | 98.6% / 90.1% | 99.0% / 91.4% |
| e2e | 85.9% / 46.5% | 86.6% / 50.8% | 85.5% / 53.5% | 83.7% / 38.6% |

## Input phase and memory

| Metric | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| Ready/clarify status correct | 94.0% | 94.9% | 96.8% | 95.3% |
| Asked for the missing field | 41.7% | 36.4% | 41.7% | 45.5% |
| Item F1 | 95.5% | 95.0% | 95.7% | 95.0% |
| Amount accuracy | 98.3% | 98.7% | 98.1% | 97.7% |
| Need/want label accuracy | 99.9% | 99.9% | 99.9% | 99.8% |
| Exact profile | 35.9% | 36.0% | 37.9% | 35.3% |
| Update probes passed | 69.1% | 74.3% | 74.1% | 66.9% |
| Stale values | 3.7% | 0.7% | 4.9% | 4.5% |

Update probes passed, by event:

| Event | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| cancel_subscription | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| car_repair | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| clarification | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| correction | 94.1% (0.0% stale) | 88.2% (0.0% stale) | 94.1% (0.0% stale) | 94.1% (0.0% stale) |
| debt_payoff | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| hobby_class | 81.0% (0.0% stale) | 83.3% (0.0% stale) | 88.1% (0.0% stale) | 77.5% (0.0% stale) |
| initial | 0.0% (0.0% stale) | 0.0% (0.0% stale) | 0.0% (0.0% stale) | 0.0% (0.0% stale) |
| layoff | 64.3% (0.0% stale) | 75.0% (0.0% stale) | 50.0% (0.0% stale) | 64.3% (0.0% stale) |
| new_job | 0.0% (0.0% stale) | 100.0% (0.0% stale) | 0.0% (0.0% stale) | 0.0% (0.0% stale) |
| one_time | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| raise | 53.8% (0.0% stale) | 61.5% (0.0% stale) | 76.9% (7.7% stale) | 58.3% (0.0% stale) |
| rent_increase | 45.5% (54.5% stale) | 87.5% (12.5% stale) | 36.4% (63.6% stale) | 36.4% (63.6% stale) |
| reversal | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) | 100.0% (0.0% stale) |
| trip_goal | 12.5% (0.0% stale) | 15.4% (0.0% stale) | 37.5% (0.0% stale) | 6.2% (0.0% stale) |
| windfall | 38.5% (0.0% stale) | 38.5% (0.0% stale) | 46.2% (0.0% stale) | 33.3% (0.0% stale) |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | deterministic / full_history | deterministic / rolling_summary | deterministic / structured_temporal | deterministic / transcript_retrieval |
|---|---|---|---|---|
| big_goals | 50.0% · -/-/- | 33.3% · -/-/- | 33.3% · -/-/- | 33.3% · -/-/- |
| debt_heavy | 42.9% · -/-/- | 50.0% · -/-/- | 42.9% · -/-/- | 42.9% · -/-/- |
| deficit | 71.4% · -/-/- | 66.7% · -/-/- | 71.4% · -/-/- | 83.3% · -/-/- |
| gross_income | 42.9% · -/-/- | 33.3% · -/-/- | 57.1% · -/-/- | 28.6% · -/-/- |
| healthy_saver | 22.2% · -/-/- | 55.6% · -/-/- | 22.2% · -/-/- | 22.2% · -/-/- |
| irregular_pay | 57.1% · -/-/- | 28.6% · -/-/- | 42.9% · -/-/- | 42.9% · -/-/- |
| near_retirement | 42.9% · -/-/- | 50.0% · -/-/- | 57.1% · -/-/- | 42.9% · -/-/- |
| no_retirement | 33.3% · -/-/- | 83.3% · -/-/- | 66.7% · -/-/- | 33.3% · -/-/- |
| one_time_heavy | 42.9% · -/-/- | 57.1% · -/-/- | 57.1% · -/-/- | 42.9% · -/-/- |
| overspender | 50.0% · -/-/- | 50.0% · -/-/- | 75.0% · -/-/- | 25.0% · -/-/- |

## Most common failures

**deterministic / full_history**
- `e2e.goals_5_3.goal` x28: gold-inheritance-trip (expected met, got None); gold-near-retirement (expected on_track, got None)
- `e2e.50_30_20.goal` x26: gold-inheritance-trip (expected met, got None); gold-near-retirement (expected on_track, got None)
- `e2e.goals_5_3.savings` x22: gold-casual-mixed (expected 1634.6667, got 1324.6667); gold-memory-stress (expected 2520.0, got 4620.0)
- `e2e.50_30_20.savings` x20: gold-casual-mixed (expected 1634.6667, got 1324.6667); gold-memory-stress (expected 2520.0, got 4620.0)
- `e2e.current.goal` x18: gold-inheritance-trip (expected off_track, got None); gold-near-retirement (expected off_track, got None)
- `e2e.income` x14: gold-memory-stress (expected 5800.0, got 7900.0); syn-debt_heavy-003 (expected 2000.0, got 9500.0)
- `e2e.50_30_20.want` x14: gold-therapy-label (expected 988.3333, got 1070.0); syn-debt_heavy-002 (expected 841.6667, got 820.0)
- `e2e.goals_5_3.want` x13: gold-therapy-label (expected 988.3333, got 1070.0); syn-debt_heavy-000 (expected 0.0, got 384.0854)
- `e2e.current.want` x11: gold-layoff-hobby (expected 1141.6667, got 1101.6667); gold-therapy-label (expected 988.3333, got 1070.0)
- `e2e.goals_5_3.feasible` x9: gold-casual-mixed (expected True, got False); gold-near-retirement (expected False, got True)
- `advice.covers` x8: syn-big_goals-000 (expected ['deposit for moving', 'goal:deposit-for-moving'], got None); syn-big_goals-001 (expected ['emergency'], got None)
- `e2e.recommended` x7: syn-debt_heavy-003 (expected current, got 50_30_20); syn-gross_income-000 (expected current, got 50_30_20)

**deterministic / rolling_summary**
- `e2e.goals_5_3.goal` x28: gold-goal-overfunded (expected off_track, got met); gold-inheritance-trip (expected met, got None)
- `e2e.50_30_20.goal` x26: gold-goal-overfunded (expected off_track, got met); gold-inheritance-trip (expected met, got None)
- `e2e.current.goal` x18: gold-inheritance-trip (expected off_track, got None); gold-near-retirement (expected off_track, got None)
- `e2e.goals_5_3.savings` x16: gold-casual-mixed (expected 1634.6667, got 2000.0); gold-goal-overfunded (expected 1600.0, got 2530.0)
- `e2e.goals_5_3.want` x12: gold-casual-mixed (expected 707.0, got 341.6667); gold-goal-overfunded (expected 1070.0, got 0.0)
- `e2e.50_30_20.want` x11: gold-goal-overfunded (expected 1070.0, got 0.0); syn-big_goals-001 (expected 0.0, got 1015.0)
- `e2e.50_30_20.savings` x11: gold-goal-overfunded (expected 1600.0, got 2530.0); syn-big_goals-001 (expected 0.0, got 4811.6667)
- `advice.covers` x8: syn-big_goals-000 (expected ['deposit for moving', 'goal:deposit-for-moving'], got None); syn-big_goals-000 (expected ['trip to portugal', 'goal:trip-to-portugal'], got None)
- `e2e.income` x8: syn-big_goals-001 (expected 2400.0, got 8850.0); syn-debt_heavy-003 (expected 2000.0, got 3750.0)
- `e2e.goals_5_3.feasible` x7: gold-casual-mixed (expected True, got False); gold-near-retirement (expected False, got True)
- `e2e.recommended` x7: gold-casual-mixed (expected 50_30_20, got goals_5_3); syn-big_goals-001 (expected 50_30_20, got goals_5_3)
- `e2e.current.want` x7: gold-goal-overfunded (expected 1070.0, got 0.0); gold-layoff-hobby (expected 1141.6667, got 1101.6667)
- run errors: {'ExtractionError': 6}

**deterministic / structured_temporal**
- `e2e.goals_5_3.goal` x28: gold-inheritance-trip (expected met, got None); gold-near-retirement (expected on_track, got None)
- `e2e.50_30_20.goal` x25: gold-inheritance-trip (expected met, got None); gold-near-retirement (expected on_track, got None)
- `e2e.current.goal` x18: gold-inheritance-trip (expected off_track, got None); gold-near-retirement (expected off_track, got None)
- `e2e.goals_5_3.savings` x17: gold-casual-mixed (expected 1634.6667, got 1324.6667); gold-memory-stress (expected 2520.0, got 4620.0)
- `e2e.50_30_20.savings` x15: gold-casual-mixed (expected 1634.6667, got 1324.6667); gold-memory-stress (expected 2520.0, got 4620.0)
- `e2e.50_30_20.want` x13: gold-therapy-label (expected 988.3333, got 1188.3333); syn-big_goals-000 (expected 310.0, got 410.0)
- `e2e.current.need` x11: gold-casual-mixed (expected 2316.6667, got 2626.6667); gold-therapy-label (expected 2720.0, got 2520.0)
- `e2e.50_30_20.need` x11: gold-casual-mixed (expected 2316.6667, got 2626.6667); gold-therapy-label (expected 2720.0, got 2520.0)
- `e2e.goals_5_3.need` x11: gold-casual-mixed (expected 2316.6667, got 2626.6667); gold-therapy-label (expected 2720.0, got 2520.0)
- `e2e.goals_5_3.want` x11: gold-therapy-label (expected 988.3333, got 1188.3333); syn-big_goals-001 (expected 0.0, got 897.8289)
- `e2e.goals_5_3.feasible` x10: gold-casual-mixed (expected True, got False); gold-near-retirement (expected False, got True)
- `advice.covers` x9: syn-big_goals-000 (expected ['deposit for moving', 'goal:deposit-for-moving'], got None); syn-big_goals-000 (expected ['trip to portugal', 'goal:trip-to-portugal'], got None)

**deterministic / transcript_retrieval**
- `e2e.goals_5_3.goal` x33: gold-goal-overfunded (expected off_track, got None); gold-inheritance-trip (expected met, got None)
- `e2e.50_30_20.goal` x30: gold-goal-overfunded (expected off_track, got None); gold-inheritance-trip (expected met, got None)
- `e2e.goals_5_3.savings` x25: gold-casual-mixed (expected 1634.6667, got 1324.6667); gold-goal-overfunded (expected 1600.0, got 2530.0)
- `e2e.current.goal` x25: gold-goal-overfunded (expected off_track, got None); gold-inheritance-trip (expected off_track, got None)
- `e2e.50_30_20.savings` x22: gold-casual-mixed (expected 1634.6667, got 1324.6667); gold-goal-overfunded (expected 1600.0, got 2530.0)
- `e2e.50_30_20.want` x15: gold-goal-overfunded (expected 1070.0, got 0.0); gold-therapy-label (expected 988.3333, got 1070.0)
- `e2e.goals_5_3.want` x14: gold-goal-overfunded (expected 1070.0, got 0.0); gold-therapy-label (expected 988.3333, got 1070.0)
- `e2e.income` x14: gold-memory-stress (expected 5800.0, got 7900.0); syn-big_goals-001 (expected 2400.0, got 8850.0)
- `e2e.current.want` x11: gold-goal-overfunded (expected 1070.0, got 0.0); gold-layoff-hobby (expected 1141.6667, got 1090.0)
- `e2e.current.need` x8: gold-casual-mixed (expected 2316.6667, got 2626.6667); gold-goal-overfunded (expected 2630.0, got 2770.0)
- `e2e.50_30_20.need` x8: gold-casual-mixed (expected 2316.6667, got 2626.6667); gold-goal-overfunded (expected 2630.0, got 2770.0)
- `e2e.goals_5_3.need` x8: gold-casual-mixed (expected 2316.6667, got 2626.6667); gold-goal-overfunded (expected 2630.0, got 2770.0)
- run errors: {'ExtractionError': 1}
