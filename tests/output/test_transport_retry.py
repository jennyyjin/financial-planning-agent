import io
import urllib.error

import pytest

from finagent.output.agents import runtime


class FakeResponse(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def fake_urlopen(outcomes):
    calls = []

    def urlopen(req, timeout):
        calls.append(req)
        out = outcomes.pop(0)
        if isinstance(out, Exception):
            raise out
        return FakeResponse(out.encode())

    return urlopen, calls


def http_error(code):
    return urllib.error.HTTPError("u", code, "x", {}, io.BytesIO(b'{"error": "x"}'))


def test_timeouts_and_rate_limits_are_retried(monkeypatch):
    urlopen, calls = fake_urlopen([TimeoutError("read timed out"), http_error(429), '{"ok": 1}'])
    monkeypatch.setattr(runtime.urllib.request, "urlopen", urlopen)
    send = runtime._urllib_transport(5, sleep=lambda s: None)
    assert send("https://x.test/v1", {}, {}) == {"ok": 1} and len(calls) == 3


def test_billing_errors_fail_at_once(monkeypatch):
    urlopen, calls = fake_urlopen([http_error(402)])
    monkeypatch.setattr(runtime.urllib.request, "urlopen", urlopen)
    with pytest.raises(RuntimeError, match="402"):
        runtime._urllib_transport(5, sleep=lambda s: None)("https://x.test/v1", {}, {})
    assert len(calls) == 1


def test_gives_up_after_three_timeouts(monkeypatch):
    urlopen, calls = fake_urlopen([TimeoutError()] * 3)
    monkeypatch.setattr(runtime.urllib.request, "urlopen", urlopen)
    with pytest.raises(TimeoutError):
        runtime._urllib_transport(5, sleep=lambda s: None)("https://x.test/v1", {}, {})
    assert len(calls) == 3
