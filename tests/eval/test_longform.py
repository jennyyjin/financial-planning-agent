from pathlib import Path

import pytest

from finagent.eval.longform import SRC, convert, keywords

LONG = SRC / "09_long_memory.csv"
pytestmark = pytest.mark.skipif(not LONG.exists(), reason="hand-written long conversations not present")


def test_keywords_drop_generic_words():
    assert keywords("Rent (Seattle apartment)") == ["rent"]
    assert keywords("Car insurance") == ["car"]
    assert keywords("Iceland trip fund") == ["iceland"]


def test_long_conversation_converts_with_probes():
    s = convert(LONG)
    assert len(s.turns) == 147 and all(t.expected_status == "ready" for t in s.turns)
    raises = [p for t in s.turns if t.event == "scale_income" for p in t.probes]
    assert raises and all(p.path == "derived.income_monthly" and p.stale is not None for p in raises)
    # The Sacramento rent is removed while the Seattle rent stays, so no "rent is gone" probe is made.
    assert not any(p.kind == "item_absent" and p.match == ["rent"] for t in s.turns for p in t.probes)
