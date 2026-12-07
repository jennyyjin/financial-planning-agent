"""Run main's eval harness (episode mode, deterministic planner) on the long scenarios.

Two changes from `python -m finagent.eval run`, both made by patching, not by editing main:
  1. The plan is built from the profile after the LAST turn, not the last turn expected to be "ready"
     (in 08 and 10 the expected profile stays incomplete, so the last "ready" turn is turn 5 / turn 1).
  2. Every turn's raw result (status, profile, questions, tokens, memory stats) is saved to raw/, and a
     turn whose extraction fails is recorded as an error and the episode carries on with the last profile.

    python run_long.py <scenarios_dir> <out_dir> [--memory a,b] [--filter id] [--workers N]
"""

from __future__ import annotations

import argparse
import json
import time
import traceback
import uuid
from pathlib import Path

import finagent.eval.run as run_mod
from finagent.eval.data import Scenario, load_scenarios
from finagent.eval.report import write_report
from finagent.schema import MemoryMethod

p = argparse.ArgumentParser()
p.add_argument("scenarios")
p.add_argument("out")
p.add_argument("--memory", default=",".join(m.value for m in MemoryMethod))
p.add_argument("--filter")
p.add_argument("--workers", type=int, default=8)
a = p.parse_args()
OUT = Path(a.out)
RAW = OUT / "raw"
RAW.mkdir(parents=True, exist_ok=True)

Scenario.final_turn = lambda self: self.turns[-1]

import http.client  # noqa: E402
import urllib.error  # noqa: E402

NETWORK_ERRORS = (TimeoutError, http.client.IncompleteRead, urllib.error.URLError, ConnectionError)
NETWORK_RETRIES: list = []


def run_input_phase(scenario, memory, process_message):
    user_id = f"eval-{scenario.id}-{memory}-{uuid.uuid4().hex[:6]}"
    out, raw, last = [], [], None
    raw_path = RAW / f"{scenario.id}__{memory}.json"
    for i, turn in enumerate(scenario.turns):
        t0 = time.time()
        try:
            for attempt in range(4):  # network errors are retried; process_message saves nothing on failure
                try:
                    res = process_message(user_id, turn.text, MemoryMethod(memory), timestamp=turn.timestamp)
                    break
                except NETWORK_ERRORS:
                    if attempt == 3:
                        raise
                    NETWORK_RETRIES.append((scenario.id, memory, i + 1))
                    time.sleep(15 * (attempt + 1))
            last = res.profile
            out.append({"status": res.status, "profile": res.profile, "questions": list(res.follow_up_questions)})
            raw.append({"turn": i + 1, "status": res.status, "profile": res.profile.model_dump(mode="json"),
                        "questions": res.follow_up_questions, "usage_totals": res.usage_totals,
                        "memory_stats": res.memory_stats, "seconds": round(time.time() - t0, 2)})
        except Exception as e:  # keep going; the message is lost, as it would be for a real user
            out.append({"status": "error", "profile": last, "questions": []})
            raw.append({"turn": i + 1, "status": "error", "error": f"{type(e).__name__}: {e}"[:500],
                        "traceback": traceback.format_exc(limit=3), "seconds": round(time.time() - t0, 2)})
        raw_path.write_text(json.dumps(raw, indent=0))
    return out


run_mod.run_input_phase = run_input_phase

scenarios = load_scenarios(a.scenarios)
if a.filter:
    scenarios = [s for s in scenarios if a.filter in s.id]
cfg = run_mod.RunConfig(systems=["deterministic"], mode="episode", memory_methods=a.memory.split(","),
                        workers=a.workers)
(OUT / "config.json").write_text(json.dumps({"scenarios": [s.id for s in scenarios], "memory": cfg.memory_methods,
                                             "mode": "episode", "systems": ["deterministic"]}, indent=1))
print(f"Report: {write_report(run_mod.run(scenarios, cfg, OUT), OUT)}")
(OUT / "network_retries.json").write_text(json.dumps(NETWORK_RETRIES))
print(f"{len(NETWORK_RETRIES)} network retries")
