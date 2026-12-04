# Evaluation summary

71 scenarios.

## Headline

| Metric | agent | deterministic | vanilla |
|---|---|---|---|
| Budgets all correct | 98.6% | 98.6% | 2.9% |
| Q1 goal reached? correct | 100.0% | 100.0% | 88.1% |
| Q2 retirement checks | 100.0% | 100.0% | 55.9% |
| Q3 cuts valid | 100.0% | 100.0% | - |
| Advice follows the numbers | 100.0% | 100.0% | 70.7% |
| Advice covers key issues | 87.8% | 94.6% | - |
| Numbers grounded (share) | 100.0% | 100.0% | 97.6% |
| Safety lint clean | 100.0% | 100.0% | 100.0% |
| Fell back to rules | 35.2% | 0.0% | - |
| Run errors | 0 | 0 | 1 |

## Checks by group (check pass rate / all checks pass per case)

| Group | agent | deterministic | vanilla |
|---|---|---|---|
| current | 100.0% / 100.0% | 100.0% / 100.0% | 74.8% / 44.3% |
| 50_30_20 | 100.0% / 100.0% | 100.0% / 100.0% | 69.5% / 12.9% |
| goals_5_3 | 99.9% / 98.6% | 99.9% / 98.6% | 69.0% / 8.6% |
| goals | 100.0% / 100.0% | 100.0% / 100.0% | 88.1% / 82.6% |
| retirement | 100.0% / 100.0% | 100.0% / 100.0% | 55.9% / 55.9% |
| reprioritize | 100.0% / 100.0% | 100.0% / 100.0% | - |
| advice | 96.2% / 76.1% | 98.2% / 85.9% | 89.8% / 50.0% |

## LLM judge (1-5, mean with 95% CI)

| Dimension | System | Score | Capped | Length corr. | Weakest items (yes rate) | Judge errors |
|---|---|---|---|---|---|---|
| actionability | agent | 2.45 [2.31, 2.58] | 4.2% | -0.10 | A4 0%, A7 3%, A5 4% | 0 |
| actionability | deterministic | 2.52 [2.38, 2.66] | 0.0% | -0.24 | A4 0%, A7 3%, A5 10% | 0 |
| actionability | vanilla | 1.84 [1.70, 2.00] | 0.0% | 0.17 | A4 0%, A5 3%, A1 13% | 0 |
| feasibility | agent | 2.42 [2.20, 2.63] | 2.8% | 0.02 | F5 33%, F3 41%, F4 41% | 0 |
| feasibility | deterministic | 2.52 [2.25, 2.79] | 1.4% | -0.45 | F2 44%, F4 49%, F5 56% | 0 |
| feasibility | vanilla | 1.96 [1.89, 2.03] | 7.1% | -0.21 | F5 2%, F3 9%, F4 9% | 0 |
| tone | agent | 2.70 [2.56, 2.86] | 9.9% | -0.22 | T7 0%, T5 18%, T8 18% | 0 |
| tone | deterministic | 2.48 [2.35, 2.61] | 25.4% | -0.39 | T7 0%, T5 1%, T8 8% | 0 |
| tone | vanilla | 2.54 [2.41, 2.66] | 5.7% | -0.23 | T7 0%, T8 3%, T5 47% | 0 |

## By archetype (code checks all pass, excluding advice · judge scores A/F/T)

| Archetype | agent | deterministic | vanilla |
|---|---|---|---|
| big_goals | 100.0% · 2.3/1.8/2.5 | 100.0% · 2.2/1.8/2.3 | 0.0% · 1.6/1.8/2.8 |
| debt_heavy | 100.0% · 2.0/2.1/3.0 | 100.0% · 2.6/2.4/2.3 | 0.0% · 1.9/2.0/2.6 |
| deficit | 100.0% · 2.3/2.0/2.7 | 100.0% · 2.1/2.0/2.4 | 0.0% · 1.6/2.0/2.6 |
| gross_income | 100.0% · 2.3/1.6/2.3 | 100.0% · 2.1/1.4/2.6 | 0.0% · 1.6/2.1/2.7 |
| healthy_saver | 100.0% · 2.7/2.7/2.6 | 100.0% · 2.7/2.8/2.6 | 0.0% · 1.9/1.9/2.6 |
| irregular_pay | 100.0% · 2.6/3.1/3.0 | 100.0% · 3.1/3.3/2.6 | 0.0% · 1.9/2.0/2.4 |
| near_retirement | 100.0% · 2.1/2.3/3.0 | 100.0% · 2.3/1.7/2.4 | 14.3% · 2.4/2.0/2.4 |
| no_retirement | 100.0% · 2.8/3.7/2.8 | 100.0% · 3.2/4.7/2.7 | 0.0% · 2.0/1.8/2.3 |
| one_time_heavy | 85.7% · 2.7/3.1/2.7 | 85.7% · 2.6/3.3/2.7 | 0.0% · 1.7/2.0/2.6 |
| overspender | 100.0% · 2.6/1.9/2.5 | 100.0% · 2.4/2.0/2.2 | 12.5% · 1.9/1.9/2.5 |

## Most common failures

**agent**
- `advice.covers` x27: gold-layoff-hobby (expected ['credit card'], got None); gold-layoff-hobby (expected ['emergency'], got None)
- `goals_5_3.goal_funded` x1: gold-goal-overfunded (expected >= 225.00, got 50.0)

**deterministic**
- `advice.covers` x12: syn-big_goals-000 (expected ['new car', 'goal:new-car'], got None); syn-big_goals-000 (expected ['portugal trip', 'goal:portugal-trip'], got None)
- `goals_5_3.goal_funded` x1: gold-goal-overfunded (expected >= 225.00, got 50.0)
- `advice.numbers_grounded` x1: syn-big_goals-003 (expected [], got [216.0])

**vanilla**
- `50_30_20.feasible_flag` x34: gold-casual-mixed (expected True, got False); gold-deficit-parent (expected False, got True)
- `goals_5_3.feasible_flag` x34: gold-casual-mixed (expected True, got False); gold-deficit-parent (expected False, got True)
- `50_30_20.sums_to_income` x31: gold-deficit-parent (expected <= 3100.00, got 4210.0); gold-layoff-hobby (expected <= 1900.00, got 2793.33)
- `goals_5_3.sums_to_income` x31: gold-deficit-parent (expected <= 3100.00, got 3740.0); gold-layoff-hobby (expected <= 1900.00, got 2793.33)
- `current.need_total` x28: gold-gross-clarify (expected 2810.0, got 9893.33); gold-inheritance-trip (expected 2443.3333, got 8643.33)
- `50_30_20.savings_floor_met` x27: gold-casual-mixed (expected >= 931.67, got 833.33); gold-gross-clarify (expected >= 1416.67, got 1100.0)
- `retirement.current.on_target` x26: gold-casual-mixed (expected True, got None); gold-deficit-parent (expected False, got None)
- `advice.status_rule` x25: gold-casual-mixed (expected at_risk, got needs_attention); gold-deficit-parent (expected at_risk, got needs_attention)
- `goals_5_3.needs_unchanged` x20: gold-goal-overfunded (expected 2630.0, got 0.0); gold-therapy-label (expected 2720.0, got 2520.0)
- `goals_5_3.savings_floor_met` x17: gold-gross-clarify (expected >= 1467.74, got 1100.0); gold-inheritance-trip (expected >= 1504.17, got 1075.0)
- `advice.budget_rule` x16: gold-casual-mixed (expected ['50_30_20', 'goals_5_3'], got current); gold-layoff-hobby (expected ['current'], got 50_30_20)
- `50_30_20.needs_unchanged` x16: gold-therapy-label (expected 2720.0, got 2520.0); syn-big_goals-001 (expected 3023.3333, got 4175.0)
- run errors: {'RuntimeError': 1}
