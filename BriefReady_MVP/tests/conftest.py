import pytest


@pytest.fixture(autouse=True)
def no_live_ai_in_unit_tests(monkeypatch):
    monkeypatch.delenv('GEMINI_API_KEY', raising=False)
    from app import rate
    rate.clear()
