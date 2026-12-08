# Memory for long-horizon financial planning: which method needs the fewest repairs and replans?

> **Status (2026-12-07):** complete run, 40 of 40 cases (10 scenarios × 4 methods, 2,784 turns).

| Folder | Contents |
|---|---|
| `figures/` | Figures 1–8 as PDF (vector, for LaTeX) and PNG (300 dpi); `table_main.tex` / `.md`; `stats.json` (CIs and tests); `repair_types.json` |
| `figures/slides/` | Six 16:9 slide figures (PNG 8000×4500 at 600 dpi, plus vector PDF), one message each with a takeaway headline; `no_titles/` has the same figures without headline, for use under the deck's own slide title |
| `results/` | `turns.csv` (one row per scenario × method × turn); `analysis.json` (probes, final-profile metrics); `scenarios/` (the 10 CSV scenarios converted to the harness format); `run/` (raw per-turn agent output and the harness's case files) |
| `scripts/` | The pipeline in §8 |

**Claim.** Across 10 long, diary-style conversations (47–147 turns), **structured temporal memory** needs
**2.5× fewer repairs** and **4× fewer spurious replans** than full history or a rolling summary, and 3–6× fewer than
transcript retrieval. Snapshot accuracy (how many repairs are outstanding at a given turn) is statistically
indistinguishable between structured memory, full history and rolling summary. The difference is **stability**. Methods
that rebuild the profile from text every turn keep dropping correct facts and restoring them, and every such swing is a
repair the user would have to make and a change to their plan. Snapshot metrics, which is how input phases are usually
evaluated, do not show this.

All numbers below are means over scenarios with 95% bootstrap CIs. Paired tests are exact Wilcoxon signed-rank over
scenarios. Ground truth is replayed from hand-annotated operations, so it involves no LLM judgment.

---

## 1. Setup

**Task.** A user writes free-text messages about their money over weeks or months. Examples: "rent went up $100",
"GOT A RAISE. 4%!!!", "cancelled Hulu", a coffee, a vague "made a few hundred on the side". After every message the agent
rebuilds a structured `FinancialProfile` (income, recurring and planned expenses, goals, debts, savings, retirement). A
deterministic planner turns that profile into three budgets, goal and retirement forecasts and a recommendation. The
memory method decides what the extractor (gpt-4o-mini, temperature 0) sees of the conversation:

| Method | What the extractor sees each turn |
|---|---|
| **Full history** | The whole transcript (up to 14.5k tokens at turn 147) |
| **Rolling summary** | A ≤400-word LLM-written summary, updated each turn, plus the latest exchange |
| **Transcript retrieval** | The latest exchange plus the top-4 earlier exchanges by BM25 (one best match per profile section) |
| **Structured temporal** | A ledger of current facts, each with its source turn, when it was observed, its effective date and status (current, superseded or removed); the last 20 replaced facts; and the latest exchange |

**Scenarios.** 10 hand-written personas, 696 turns in total. Examples: a commuter with daily spending; a student with
loans; a card overspender with need/want traps; a wedding saver; a young family; a vague freelancer; a pre-retiree; a
job loss and rehire; a 147-turn relocation designed to stress memory; formal prose with amounts written in words. Every
turn is annotated with the operation it should cause (22 types, from `set_income` to `clarify` and `none`). Replaying
these gives the true profile after every turn, and replaying it through the same planner gives the true plan. The run
covers 2,784 agent turns and cost about $4.40.

**Protocol.** Each scenario is run once per method through the project's eval harness (`finagent.eval`, episode mode,
deterministic planner) in a fresh store. Network errors are retried. A turn whose extraction fails schema validation
after the extractor's own retries is a *failed turn*. Its message is lost and the profile carries over unchanged, as it
would for a real user.

## 2. Metrics

Let $P_t$ and $T_t$ be the agent's and the true profile after turn $t$, and $\pi(\cdot)$ the deterministic planner.

* **Repair set** $E(P_t, T_t)$: the edits a user would have to make so that $P_t$ matches $T_t$. Each is one of: an
  item missing or not updated; a spurious item (a one-off purchase stored as a plan item, or anything else); a wrong
  amount (1% tolerance, compared as monthly amounts); a wrong need/want label; or a wrong scalar (savings balance,
  retirement fields, savings target). Items are paired by name similarity and value (`match_items`). A spurious item is
  keyed by its value, so renaming it does not count as a new repair.
* **Outstanding repairs** $R_t = |E_t|$, the snapshot accuracy.
* **Repair events** $N_t = |E_t \setminus E_{t-1}|$: repairs that appear at turn $t$, either because the agent broke
  something or because it failed to apply an update. Reported per 100 turns.
* **Replan** $\Delta\pi_t = 1[\pi(P_t) \neq \pi(P_{t-1})]$. Plans differ if any of the checks below changes:
  * income;
  * the need, want or savings total of any budget (2% tolerance);
  * feasibility;
  * any goal or retirement verdict;
  * the recommended budget;
  * the overall status.
* **Spurious replan**: $\Delta\pi_t = 1$ but $\Delta\pi^*_t = 0$, where $\pi^*$ is the true plan. **Missed replan**: the reverse.
  A **decision flip** is a replan that changes the recommended budget or the overall status.

Repair events and spurious replans are the two costs the user pays: each is a moment where they must correct the agent,
or where their plan changes when nothing about their finances did.

## 3. Main result

![Figure 1](figures/fig1_headline.png)

**Figure 1.** *Repairs and replanning per memory method (10 long conversations, 696 turns). Large markers: mean over
scenarios with 95% bootstrap CI. Small dots: individual scenarios. (a) New repairs needed per 100 turns. (b) Plan changes
when the true plan did not change. (c) Repairs outstanding at a typical turn. Structured temporal memory has the fewest
repairs and spurious replans in every scenario, while its snapshot accuracy matches the other methods.*

| Metric (lower is better) | Structured temporal | Full history | Rolling summary | Transcript retrieval |
|---|---|---|---|---|
| Repair events / 100 turns | **40.8** [33.5, 48.7] | 102.0** [86.4, 118.0] | 97.3** [78.5, 115.0] | 139.3** [118.7, 165.0] |
| Spurious replans / 100 turns | **8.0** [4.6, 11.9] | 34.0** [27.0, 41.5] | 32.6** [24.0, 41.4] | 48.5** [43.7, 53.4] |
| Decision flips / 100 turns (truth: 5.0) | **3.9** [2.6, 5.5] | 13.7* [7.1, 20.8] | 5.1 [2.3, 9.0] | 20.0** [13.5, 27.8] |
| Missed replans / 100 turns | 3.7 [2.0, 5.7] | **2.7** [1.6, 3.9] | 4.6 [1.6, 9.0] | 2.8 [1.8, 4.3] |
| Outstanding repairs per turn | 10.1 [7.6, 12.7] | **9.1** [7.3, 10.9] | 10.0 [8.1, 12.1] | 12.0 [9.6, 14.5] |
| Plan checks wrong per turn | **6.4** [4.6, 7.8] | 6.7 [5.2, 8.1] | 8.0* [6.7, 9.2] | 11.0** [9.5, 12.9] |
| Unneeded follow-up questions / 100 turns | 25.1 [6.6, 47.6] | **19.7** [4.6, 37.9] | 22.2 [7.8, 38.7] | 58.7 [35.5, 78.8] |
| Failed turns / 100 turns | 0.4 [0.0, 0.9] | 1.8 [0.2, 4.1] | 12.9** [3.3, 28.1] | **0.3** [0.0, 0.7] |
| LLM tokens per turn (thousands) | 7.0 [6.7, 7.3] | 10.0** [9.0, 11.0] | 7.4 [5.9, 8.7] | **6.0**** [5.9, 6.1] |

*\* p<0.05, \*\* p<0.01, exact Wilcoxon signed-rank against structured temporal over the 10 paired scenarios (the
smallest possible p is 0.002). Friedman test across the four methods: repair events p=3.6e-5, spurious replans
p=8.9e-5, outstanding repairs p=0.21 (n.s.). LaTeX version: `figures/table_main.tex`.*

* **Repairs.** Structured memory has the fewest repair events in all 10 scenarios (one tie, with rolling summary
  on 08). That is 57–99 fewer per 100 turns than each alternative (p ≤ 0.004 against each).
* **Replanning.** Structured memory changes the plan 28.4 times per 100 turns against a true rate of 24.2, so 8.0 of
  its changes are spurious. Full history changes it 55.5 times (34.0 spurious), rolling summary 52.2 times (32.6)
  and transcript retrieval 69.8 times (48.5). Structured memory has the fewest spurious replans in all 10 scenarios
  (p = 0.002 against each). The recommendation itself (decision flips) flips at close to the true rate under structured memory
  (3.9 vs. 5.0) and 2.7× too often under full history (13.7).
* **Cost.** The extra stability does not come from missing real changes. Missed replans do not differ significantly
  (Friedman p=0.89), and structured memory uses 30% fewer tokens per turn than full history.

## 4. Why: snapshot accuracy hides instability

![Figure 2](figures/fig2_stability_over_time.png)

**Figure 2.** *(a) Outstanding repairs grow at about the same rate for every method; transcript retrieval rises faster
early on. (b, c)
Repair events and spurious replans accumulate 2.5–4× faster for the three methods that rebuild the profile from text
each turn. The x-axis is normalised conversation position, and bands are 95% bootstrap CIs over scenarios.*

![Figure 8](figures/fig8_flicker.png)

**Figure 8.** *Each method's repair events split into those still outstanding at the end of the conversation
(persistent, solid) and those that later resolve (transient, hatched). Persistent errors accrue at the same rate for
every method (23–25 per 100 turns). The methods differ almost entirely in transient errors: 75–83% of repair events
under full history, rolling summary and retrieval are flicker, compared with 38% under structured memory.*

The mechanism is direct. Full history, rolling summary and transcript retrieval all ask the LLM to *re-derive the whole
profile from text* every turn. Even at temperature 0, a small change in context means some facts that were right a turn
ago are now missing, renamed, re-labelled or re-computed. The next turn often restores them. Each such swing is two
profile edits: one repair event, then one resolution. It also usually changes the plan, and changes it back.
Structured memory instead carries facts forward as data ("keep each one unless the latest messages change or end it"),
so the LLM only has to make the edit the new message calls for.

This also shows the cost of structured memory. Its errors are *sticky*: once a wrong fact is in the ledger it is
rarely corrected (15 resolutions per 100 turns, vs. 74–116 for the others). By the end of a conversation it has
slightly more outstanding repairs (16.9 vs. 14.4–14.9; Wilcoxon p ≥ 0.28, not significant), so it is not more accurate at any one
moment. What it gives is far fewer repairs and changes for the user along the way.

![Figure 3](figures/fig3_replan_timeline.png)

**Figure 3.** *Plan changes over the 147-turn relocation scenario. Top row: turns where the true plan changes (26). Grey
ticks: agent replans that match a real change. Coloured ticks: spurious replans. Triangles: missed replans. Structured
memory replans spuriously 10 times, full history 26, rolling summary 55 and transcript retrieval 72.*

## 5. What the repairs are

![Figure 4](figures/fig4_repair_types.png)

**Figure 4.** *Repair events per 100 turns by type. The largest category for every method is (c), a one-off purchase
(a coffee, a dinner) stored as a planned one-time cost. Structured memory has the fewest of every type.*

* **One-off purchases stored as plan items** are the single largest source of repairs for every method: 23 per 100
  turns under structured memory, 37–50 under the others. The profile has no field for spending that has already
  happened, so the extractor puts it in `one_time_expenses`. In structured memory, the ledger then keeps it as a
  known fact.
* **Dropped or missed items** separate transcript retrieval from the rest: 39 per 100 turns, against 5–14 for the
  others. Retrieval shows the extractor only 4 earlier exchanges, so any fact not retrieved is silently dropped from the
  rebuilt profile (32% item recall at the end of the conversation). With short conversations, 4 exchanges cover almost
  everything, which is why this failure does not show up in short-scenario evaluations.
* **Wrong need/want labels** are rare for every method (under 4 per 100 turns), including deliberately misleading ones
  ("my ADHD meds are such a waste", "I NEED this bag for client meetings").

![Figure 5](figures/fig5_update_success.png)

**Figure 5.** *Share of annotated updates that are reflected in the profile at the turn they happen (300 probes,
grouped by operation). Easy: debts, cancellations, savings targets. Hard for every method: changes to income (13–33%),
paying or changing a planned cost (25–50%), and savings deposits (39–46%).*

The hardest updates are relative changes the LLM has to compute: "4% raise", "deposited $300", "the Patterson girl
finished, so I'm down to one student". In most methods a percentage raise leaves the old salary in place (stale). These
failures are shared across memory methods, so they reflect the extractor more than the memory.

![Figure 6](figures/fig6_per_scenario.png)

**Figure 6.** *Repair events per 100 turns for each scenario (length in parentheses). Bold: the lowest per row.
Structured memory is lowest, or tied for lowest, in every scenario.*

![Figure 7](figures/fig7_cost.png)

**Figure 7.** *Tokens per turn against repair events per 100 turns (means, 95% CIs). Structured memory costs about the
same as rolling summary and 30% less than full history.*

## 6. Other observations

* **Rolling summary fails on 13% of turns** (vs. 0.3–1.8% for the others). Most are schema failures, where the
  extractor writes a value outside the schema's enums and all three attempts fail: an expense category (45 turns) or a
  pay or expense frequency (32). A pre-validation step mapping near-miss values to the enum would
  remove most of them. Because the profile carries over on a failed turn, these failures slightly *reduce* rolling
  summary's spurious replans, so its replanning cost is, if anything, underestimated.
* **Unneeded follow-up questions** depend on the method. Full history records freelance project payments as income
  with no net/gross status. Rolling summary loses a loan's APR or minimum payment from the summary. Structured memory
  keeps a retirement entry with no age and asks for the age on 131 turns of 09. Transcript retrieval asks on 59 turns
  per 100 because items rebuilt from partial context lack amounts and frequencies.

## 7. Limitations and threats to validity

* **One extraction model, one run per case.** All results use gpt-4o-mini at temperature 0, with one run per
  (scenario, method). CIs cover variation across scenarios, not run-to-run noise. Before submission: 3+ seeds at
  temperature > 0, and at least one stronger extractor, to test whether the stability gap is specific to a small model.
* **10 scenarios, written by the authors** (LLM-assisted, then checked by a replay checker). They are long and varied
  but not drawn from real users. Paired tests over 10 scenarios have limited power: the smallest possible Wilcoxon p is
  0.002, and the headline comparisons reach it.
* **The simulated user never repairs anything.** The script does not react to the agent, so "repair events" counts the
  repairs a user *would* need, not what happens after they make them. A closed-loop study with a simulated user that
  corrects errors would measure the real repair burden.
* **Network failures.** 17 of 2,784 turns (0.6%) still failed on network timeouts after 4 retries: 11 in rolling
  summary, 4 in full history, 2 in structured memory. They count as failed turns, as a lost message would in
  deployment. Rerunning just those turns would remove this confound.
* **Grading pairs items by name similarity.** This produces a few false missing/extra pairs (for example "HOA dues" vs.
  "Homeowners Association Dues"). The same grader is used for every method, and the update probes do not depend on it.
* **Fixed format limits** (documented in `examples/scenarios/README.md`): one value per item, so a future-dated change
  overwrites the current value, and no field for spending that has already happened. The second inflates the "one-off
  purchase stored" repairs for every method equally, and arguably belongs to the schema rather than the memory.

## 8. Reproduce

The eval harness and the memory methods are on `main`, not on `feature/output-phase`. Run everything with `main`'s
`src/` on `PYTHONPATH` and the `.env` model settings exported. `figures.py` also needs `matplotlib` and `scipy`, which
are not project dependencies. `A=analysis/long_horizon_memory`:

```bash
python $A/scripts/convert_to_eval.py examples/scenarios $A/results/scenarios    # CSV scenarios -> harness format + probes
FINAGENT_DATA_DIR=/tmp/finagent_eval \
python $A/scripts/run_long.py $A/results/scenarios $A/results/run --workers 40  # 40 cases, ~1-2 h, ~$4.40 (gpt-4o-mini)
python $A/scripts/analyse.py $A/results/scenarios $A/results/run                 # probes, final-profile metrics
python $A/scripts/metrics.py $A/results/scenarios $A/results/run examples/scenarios $A/results   # per-turn repairs, replans
python $A/scripts/figures.py $A/results $A/results/run/analysis.json $A/figures  # figures, tables, stats.json
python $A/scripts/fig_overview.py $A/results $A/figures                          # overview figure (graphical abstract); needs stats.json
python $A/scripts/extra_numbers.py $A/results/turns.csv                          # numbers quoted in §3-4
python $A/scripts/slides.py $A/results $A/figures/slides                          # 16:9 slide figures
python $A/scripts/slides.py $A/results $A/figures/slides/no_titles --no-titles    # same, without headlines
python $A/scripts/rq1_validity.py $A/results/scenarios $A/results/run $A/results/analysis.json \
    $A/results/rq1_validity                                                    # RQ1: plan validity, update probes
python $A/scripts/slides_rq1.py $A/results/rq1_validity $A/figures/slides       # RQ1 slide figures 7-10 (add --no-titles)
python $A/scripts/replay_dependency_check.py $A/results/scenarios $A/results/run examples/scenarios $A/results/dependency_check  # §9, no LLM calls, ~1.5 min
```

`run_long.py` skips cases that already have a file in `results/run/cases/`, so rerunning the same command runs only
the unfinished case (from its first turn). To start over, pass a new run directory. `results/turns.csv` has one row per
(scenario, method, turn) with every quantity above, so each number in this document can be recomputed from it.

## 9. RQ2: does a dependency check reduce unnecessary replanning?

**Design.** An offline replay over the saved per-turn profiles (`scripts/replay_dependency_check.py`, no LLM calls).
The extractor's output is fixed; only the replanning policy changes. Because the planner is deterministic, a check that
only asks "did a field the plan depends on change in the profile?" can never block a replan: the plan changes only
when such a field changes. We confirmed this: `profile_diff` matches always-replanning except on 7 of 2,784 turns,
where the plan changed because the forecast start month (from `meta.as_of`) rolled over, a dependency the
profile diff ignores. The check therefore records evidence for each fact the plan depends on. The plan is built
from a *committed* profile, and each change the extractor proposes (an item added, removed or edited; a scalar set) is
accepted only if the latest user message supports it: it mentions a content word of the item's name, a keyword for its
section (e.g. "raise" for income), or one of its new numbers. Otherwise the committed fact is kept. The rules were fixed
before the replay was run. `evidence_w2` uses the last two messages; `oracle_turn` (not deployable) accepts every
change on turns where the true profile changes and none elsewhere.

**Result** (`evidence_w1` minus always-replanning, paired over the 10 scenarios; full tables in
`results/dependency_check/summary.md`):

| Per 100 turns unless noted | Structured temporal | Full history | Rolling summary | Transcript retrieval |
|---|---|---|---|---|
| Spurious replans | 8.0 → 7.0 (p=0.06) | 34.0 → **10.1** (p=0.002) | 32.6 → **16.1** (p=0.004) | 48.5 → **22.9** (p=0.002) |
| Missed replans | 3.7 → 4.0 (p=0.50) | 2.7 → 4.1 (p=0.13) | 4.6 → 5.0 (p=0.75) | 2.8 → 3.1 (p=0.56) |
| Plan checks wrong per turn | 6.4 → 6.6 (p=0.13) | 6.7 → 6.5 (p=0.30) | 8.0 → 7.7 (p=0.30) | 11.0 → **10.1** (p=0.014) |
| Outstanding repairs per turn | 10.1 → 10.4 (p=0.95) | 9.1 → 10.3 (p=0.014) | 10.0 → 10.7 (p=0.85) | 12.0 → 13.2 (p=0.32) |
| Repair events | 40.8 → 39.1 (p=0.03) | 102.0 → **44.7** (p=0.002) | 97.3 → **51.1** (p=0.002) | 139.3 → **68.6** (p=0.002) |

* **Yes, for memories that rebuild the profile from text.** The check removes 51–70% of spurious replans for full
  history, rolling summary and transcript retrieval (lower in 9–10 of 10 scenarios), and roughly halves repair events.
  With it, full history replans spuriously about as rarely as structured memory without it (10.1 vs. 8.0).
* **Plans do not get measurably less valid.** Plan checks wrong per turn do not rise for any method (and fall for
  retrieval). Missed replans rise slightly (+0.3 to +1.5 per 100 turns, none significant): the check sometimes rejects
  a real update the message expresses indirectly ("4% raise" is caught by "raise"; a change stated one turn late is
  not). For full history, outstanding profile repairs rise by 1.3 per turn (p=0.014), but these do not reach the plan.
* **No effect on structured temporal memory** (8.0 → 7.0, n.s.): its ledger already keeps facts unless a message
  changes them, which is the same check done inside the memory.
* A wider evidence window (`evidence_w2`) lets more noise through (e.g. full history 13.8 spurious replans). The
  turn-level oracle reaches 4.1–11.7, so a better check (e.g. an LLM verifier of each change) has headroom left.

**Limitations.** The replay is open-loop: in deployment the committed profile would feed back into the memory, which
this replay does not model. The evidence rules are lexical and English-only. "Invalid plan" is measured as plan checks
wrong against the true plan; the any-check-wrong rate is near 90% for every policy, so it is not informative. Same
caveats as §7 (one extractor, one run, 10 authored scenarios).
