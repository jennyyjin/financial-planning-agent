| Metric | Structured temporal | Full history | Rolling summary | Transcript retrieval |
|---|---|---|---|---|
| Repair events / 100 turns | **40.8 [33.5, 48.7]** | 102.0 [86.4, 118.0]** | 97.3 [78.5, 115.0]** | 139.3 [118.7, 165.0]** |
| Spurious replans / 100 turns | **8.0 [4.6, 11.9]** | 34.0 [27.0, 41.5]** | 32.6 [24.0, 41.4]** | 48.5 [43.7, 53.4]** |
| Decision flips / 100 turns | **3.9 [2.6, 5.5]** | 13.7 [7.1, 20.8]* | 5.1 [2.3, 9.0] | 20.0 [13.5, 27.8]** |
| Missed replans / 100 turns | 3.7 [2.0, 5.7] | **2.7 [1.6, 3.9]** | 4.6 [1.6, 9.0] | 2.8 [1.8, 4.3] |
| Outstanding repairs (mean per turn) | 10.1 [7.6, 12.7] | **9.1 [7.3, 10.9]** | 10.0 [8.1, 12.1] | 12.0 [9.6, 14.5] |
| Plan checks wrong (mean per turn) | **6.4 [4.6, 7.8]** | 6.7 [5.2, 8.1] | 8.0 [6.7, 9.2]* | 11.0 [9.5, 12.9]** |
| Unneeded questions / 100 turns | 25.1 [6.6, 47.6] | **19.7 [4.6, 37.9]** | 22.2 [7.8, 38.7] | 58.7 [35.5, 78.8] |
| Failed turns / 100 turns | 0.4 [0.0, 0.9] | 1.8 [0.2, 4.1] | 12.9 [3.3, 28.1]** | **0.3 [0.0, 0.7]** |
| LLM tokens per turn (k) | 7.0 [6.7, 7.3] | 10.0 [9.0, 11.0]** | 7.4 [5.9, 8.7] | **6.0 [5.9, 6.1]**** |

Mean over 10 scenarios [95% bootstrap CI]. Bold: best (lowest). * p<0.05, ** p<0.01, exact Wilcoxon signed-rank vs. structured temporal over 10 paired scenarios. Ground-truth rates: plan changes 24.2, decision flips 5.0 per 100 turns.
