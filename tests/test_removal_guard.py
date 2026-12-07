from datetime import datetime

from finagent.removal_guard import apply, restore_unmentioned, words
from finagent.schema import FinancialProfile


def profile(recurring=(), one_time=(), income=(), as_of="2026-11-16T09:00"):
    return FinancialProfile.model_validate({
        "meta": {"user_id": "u", "as_of": as_of, "profile_version": 1, "memory_method": "full_history"},
        "income": [{"source": s, "amount": 3000, "frequency": "monthly"} for s in income],
        "recurring_expenses": [{"name": n, "amount": 100, "frequency": "monthly"} for n in recurring],
        "one_time_expenses": [{"name": n, "amount": 50, "expected_date": d} for n, d in one_time],
    })


SETTLED = profile(["Rent", "Hulu", "Climbing gym membership (Granite Room)"], income=["Fernwood Coffee"])


def names(p):
    return sorted(i.name for i in p.recurring_expenses)


def test_unmentioned_dropout_is_restored():
    dropped = profile(["Hulu", "Climbing gym membership (Granite Room)"], income=["Fernwood Coffee"])
    fixed, restored = restore_unmentioned(dropped, [SETTLED, SETTLED], "applied to six jobs tonight")
    assert "Rent" in names(fixed) and restored == ["recurring_expenses:Rent"]


def test_removal_the_message_talks_about_is_kept():
    cancelled = profile(["Rent"], income=["Fernwood Coffee"])
    fixed, restored = restore_unmentioned(
        cancelled, [SETTLED, SETTLED], "cancelled hulu. and granite room wanted $15 a month, so i cancelled it")
    assert names(fixed) == ["Rent"] and restored == []


def test_renamed_item_is_not_duplicated():
    renamed = profile(["Rent (new apartment)", "Hulu", "Climbing gym membership (Granite Room)"])
    fixed, _ = restore_unmentioned(renamed, [SETTLED, SETTLED], "nothing new")
    assert names(fixed) == sorted(["Rent (new apartment)", "Hulu", "Climbing gym membership (Granite Room)"])


def test_income_and_unsettled_items_are_not_restored():
    laid_off = profile(["Rent", "Hulu", "Climbing gym membership (Granite Room)"])
    fixed, _ = restore_unmentioned(laid_off, [SETTLED, SETTLED], "today was my last shift")
    assert fixed.income == []
    once = profile(["Rent", "Pie from bakery"])
    fixed, restored = restore_unmentioned(profile(["Rent"]), [once, profile(["Rent"])], "hi")
    assert restored == []  # seen in only one earlier profile


def test_past_one_time_cost_may_go():
    before = profile(one_time=[("Vet visit", "2026-11-01"), ("Car registration", "2027-02-01")])
    now = profile()
    fixed, _ = restore_unmentioned(now, [before, before], "hello")
    assert [o.name for o in fixed.one_time_expenses] == ["Car registration"]


def test_switch_off(monkeypatch):
    monkeypatch.setenv("FINAGENT_REMOVAL_GUARD", "0")
    dropped = profile(["Hulu"])
    fixed, restored = apply(dropped, [SETTLED, SETTLED], "hi")
    assert fixed is dropped and restored == []


def test_words_skip_generic_parts():
    assert words("Phone plan") == {"phone"} and "granite" in words("Climbing gym membership (Granite Room)")
