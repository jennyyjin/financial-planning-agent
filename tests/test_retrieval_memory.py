"""Transcript retrieval memory."""

from datetime import datetime

from finagent.input_pipeline import process_message
from finagent.memory import TranscriptRetrieval, make_memory
from finagent.memory.retrieval import bm25, exchanges, tokenize
from finagent.schema import MemoryMethod
from finagent.store import Store

from test_input_pipeline import COMPLETE, RoutedModel, with_rent

T = [datetime(2026, 11, d, 9, 0) for d in range(1, 10)]


def test_bm25_prefers_matching_docs():
    docs = [tokenize("rent is 1650 a month"), tokenize("I love my cat"), tokenize("the credit card apr is 24%")]
    scores = bm25("what's my credit card apr", docs)
    assert scores[2] > scores[0] == scores[1] == 0


def test_exchanges_attach_follow_up_questions_to_the_answer():
    m = TranscriptRetrieval()
    m.add_user_turn("I make 85k", T[0])
    m.add_assistant_turn("Is that before or after tax?", T[0])
    m.add_user_turn("before tax", T[1])
    groups = exchanges(m.turns)
    assert [[t.index for t in g] for g in groups] == [[1], [2, 3]]


def test_short_conversations_show_everything():
    m = TranscriptRetrieval(top_k=4)
    for i, text in enumerate(["I take home 4k", "rent is 1650", "new goal: Japan trip"]):
        m.add_user_turn(text, T[i])
    text = m.extraction_context()[0].content
    assert all(s in text for s in ["take home 4k", "rent is 1650", "Japan trip"])


def test_long_conversations_keep_relevant_and_per_section_evidence():
    m = TranscriptRetrieval(top_k=3)
    msgs = ["My salary is 5000 a month take home", "I adopted a cat named Miso", "The weather is nice",
            "My credit card has a balance of 3000 at 24% apr", "I watched a movie", "Rent went up to 1900"]
    for i, text in enumerate(msgs):
        m.add_user_turn(text, T[i])
    text = m.extraction_context()[0].content
    assert "Rent went up to 1900" in text.split("Latest messages:")[1]
    assert "salary" in text and "credit card" in text
    assert "weather" not in text and "cat" not in text  # the free slot goes to the newest message ("movie")
    assert m.stats()["retrieved_turns"] and m.stats()["total_turns"] == 6


def test_retrieval_state_round_trip():
    m = TranscriptRetrieval(top_k=2)
    m.add_user_turn("hello", T[0])
    restored = make_memory(MemoryMethod.transcript_retrieval, None, m.state())
    assert restored.state() == m.state() and restored.extraction_context() == m.extraction_context()


def test_retrieval_through_the_pipeline(tmp_path):
    store = Store(tmp_path)
    model = RoutedModel(extract=[COMPLETE, with_rent(COMPLETE, 1950)])
    process_message("u1", "start", "transcript_retrieval", T[0], model=model, store=store)
    result = process_message("u1", "Rent went up to $1,950.", "transcript_retrieval", T[1], model=model, store=store)
    assert "User: start" in model.sent("extract")[1][1].content
    assert result.memory_stats["total_turns"] == 3  # counted before the reply is recorded
