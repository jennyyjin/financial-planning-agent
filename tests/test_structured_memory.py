"""Structured temporal memory."""

import json
from datetime import datetime

from finagent.input_pipeline import process_message
from finagent.memory import StructuredMemory, make_memory
from finagent.schema import FinancialProfile, MemoryMethod
from finagent.store import Store

from test_input_pipeline import COMPLETE, RoutedModel, with_rent

T = [datetime(2026, 11, d, 9, 0) for d in range(1, 10)]


def profile(body, version=1):
    meta = {"user_id": "u", "as_of": "2026-11-01T09:00:00", "profile_version": version,
            "memory_method": "structured_temporal"}
    return FinancialProfile.model_validate({**body, "meta": meta})


def test_ledger_records_corrections_and_removals():
    m = StructuredMemory()
    m.add_user_turn("my finances...", T[0])
    m.observe_profile(profile(COMPLETE))
    first = m.stats()
    assert first["current_facts"] > 0 and first["superseded_facts"] == first["removed_facts"] == 0

    m.add_user_turn("rent is actually 1950", T[1])
    m.observe_profile(profile(with_rent(COMPLETE, 1950), 2))
    rent = [f for f in m.facts if f["name"] == COMPLETE["recurring_expenses"][0]["name"]]
    assert [(f["status"], f["value"]["amount"], f["source_turn"]) for f in rent] == \
        [("superseded", 1800, 1), ("current", 1950, 2)]
    assert rent[0]["ended_turn"] == 2

    smaller = json.loads(json.dumps(COMPLETE))
    gone = smaller["recurring_expenses"].pop()["name"]
    m.add_user_turn(f"I cancelled {gone}", T[2])
    m.observe_profile(profile(smaller, 3))
    assert next(f for f in m.facts if f["name"] == gone)["status"] == "removed"


def test_context_shows_current_facts_history_and_latest_messages():
    m = StructuredMemory()
    m.add_user_turn("my finances...", T[0])
    m.observe_profile(profile(COMPLETE))
    m.add_assistant_turn("Got it.", T[0])
    m.add_user_turn("rent is actually 1950", T[1])
    m.observe_profile(profile(with_rent(COMPLETE, 1950), 2))
    m.add_user_turn("I got a raise", T[2])
    text = m.extraction_context()[0].content
    known, rest = text.split("Earlier values")
    assert '"amount":1950' in known and '"amount":1800' not in known
    assert '"amount":1800' in rest and "superseded at message 3" in rest
    latest = text.split("Latest messages")[1]
    assert "I got a raise" in latest and "rent is actually" not in latest


def test_effective_dates_are_kept():
    body = json.loads(json.dumps(COMPLETE))
    body["recurring_expenses"][0]["effective_date"] = "2027-01-01"
    m = StructuredMemory()
    m.add_user_turn("rent goes up in January", T[0])
    m.observe_profile(profile(body))
    assert "takes effect 2027-01-01" in m.extraction_context()[0].content


def test_structured_state_round_trip():
    m = StructuredMemory()
    m.add_user_turn("start", T[0])
    m.observe_profile(profile(COMPLETE))
    restored = make_memory(MemoryMethod.structured_temporal, None, json.loads(json.dumps(m.state())))
    assert restored.state() == m.state() and restored.extraction_context() == m.extraction_context()


def test_structured_memory_through_the_pipeline(tmp_path):
    store = Store(tmp_path)
    model = RoutedModel(extract=[COMPLETE, with_rent(COMPLETE, 1950)])
    process_message("u1", "start", "structured_temporal", T[0], model=model, store=store)
    result = process_message("u1", "Rent went up to $1,950.", "structured_temporal", T[1], model=model, store=store)
    context = model.sent("extract")[1][1].content
    assert "Known facts" in context and '"amount":1800' in context and "User: start" not in context
    assert result.memory_stats["superseded_facts"] == 1
    assert [u["tag"] for u in result.usage] == ["extract"]  # no extra LLM calls
