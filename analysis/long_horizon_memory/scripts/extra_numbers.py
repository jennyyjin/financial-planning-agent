"""Numbers quoted in the write-up that are not in the main table."""
import csv, json, sys
from collections import defaultdict
import numpy as np
rows = list(csv.DictReader(open(sys.argv[1])))
C = defaultdict(list)
for r in rows:
    C[(r["scenario"], r["method"])].append(r)
M = ["structured_temporal", "full_history", "rolling_summary", "transcript_retrieval"]
S = sorted({s for s, _ in C})
paired = [s for s in S if all((s, m) in C for m in M)]
f = lambda rs, k: 100 * sum(float(r[k]) for r in rs) / len(rs)
out = {"scenarios": len(S), "paired": len(paired)}
for k in ("repair_events", "spurious_replan"):
    wins = sum(min(M, key=lambda m: f(C[(s, m)], k)) == "structured_temporal" for s in paired)
    ties = sum(sorted(f(C[(s, m)], k) for m in M)[0] == sorted(f(C[(s, m)], k) for m in M)[1] for s in paired)
    out[f"structured_lowest_{k}"] = f"{wins}/{len(paired)} (ties {ties})"
for m in M:
    rs_all = [C[(s, m)] for s in S if (s, m) in C]
    ev = np.mean([f(rs, "repair_events") for rs in rs_all]); un = np.mean([f(rs, "repairs_resolved") for rs in rs_all])
    out[m] = {"repair_events": round(ev, 1), "repairs_undone": round(un, 1), "undone_share": round(un / ev, 2),
              "net_new_errors": round(ev - un, 1),
              "plan_changes": round(np.mean([f(rs, "pred_plan_changed") for rs in rs_all]), 1),
              "profile_changes": round(np.mean([f(rs, "pred_profile_changed") for rs in rs_all]), 1),
              "truth_profile_changes": round(np.mean([f(rs, "truth_profile_changed") for rs in rs_all]), 1),
              "final_outstanding": round(np.mean([float(rs[-1]["outstanding"]) for rs in rs_all]), 1),
              "turns": sum(len(rs) for rs in rs_all)}
print(json.dumps(out, indent=1))
