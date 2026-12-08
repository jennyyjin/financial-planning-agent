# RQ1: plan validity by memory method

Mean over scenarios [95% bootstrap CI]. * p<0.05, ** p<0.01, exact Wilcoxon signed-rank against structured temporal over paired scenarios (n in last column). Friedman test across the four methods.
Turns per method: 696; change turns: 157; truly at-risk turns: 11; probes with a previous value: {'structured_temporal': 115, 'full_history': 115, 'rolling_summary': 115, 'transcript_retrieval': 115}.

| Metric | structured_temporal | full_history | rolling_summary | transcript_retrieval | Friedman p | n |
|---|---|---|---|---|---|---|
| Strictly valid plans (% of turns) | **12.6 [4.5, 24.9]** | 8.7 [3.6, 14.4] | 6.7 [4.2, 9.3] | 4.8 [3.0, 6.8] | 0.425 | 10 |
| Decision-valid plans (% of turns) | 47.0 [27.4, 67.6] | 44.9 [28.7, 62.2] | **51.9 [33.1, 71.3]** | 16.5 [8.7, 25.1]* | 0.0858 | 10 |
| Headline-valid plans (% of turns) | 87.2 [75.9, 96.7] | 72.3 [54.6, 87.9] | **93.1 [86.9, 98.3]** | 41.5 [27.0, 58.1]** | 0.00121 | 10 |
| Decision-valid plans on change turns (%) | 53.7 [37.6, 71.3] | 56.0 [42.8, 70.4] | **59.6 [43.3, 75.1]** | 35.2 [27.3, 43.8] | 0.145 | 10 |
| Headline-valid plans on change turns (%) | 87.9 [75.8, 96.6] | 79.4 [66.0, 90.7] | **93.9 [89.6, 97.7]** | 58.4 [48.0, 69.9]** | 0.00289 | 10 |
| At-risk detected when truly at risk (%) | 50.0 [0.0, 100.0] | 60.0 [20.0, 100.0] | 50.0 [0.0, 100.0] | **85.0 [70.0, 100.0]** | 0.985 | 2 |
| At-risk claimed when truly not at risk (%) | 2.3 [0.0, 6.9] | 10.1 [1.8, 19.5] | **1.2 [0.0, 3.5]** | 33.7 [15.4, 53.2]* | 0.0314 | 10 |
| Updates left at the old value (% of probes with a previous value) | 10.6 [5.5, 15.5] | 18.1 [12.2, 23.6] | 21.7 [16.0, 27.5] | **1.5 [0.0, 3.8]*** | 0.00114 | 10 |
| Updates applied correctly (% of probes with a previous value) | **62.6 [50.3, 75.1]** | 52.0 [37.9, 65.9]* | 50.5 [35.2, 64.9]* | 52.5 [40.3, 64.6] | 0.143 | 10 |
