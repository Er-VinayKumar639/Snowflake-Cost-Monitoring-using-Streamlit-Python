import os

from snowspendai.config import get_snowflake_config


def test_get_snowflake_config_success(monkeypatch):
    monkeypatch.setenv("SNOWFLAKE_ACCOUNT", "acct")
    monkeypatch.setenv("SNOWFLAKE_USER", "user")
    monkeypatch.setenv("SNOWFLAKE_PASSWORD", "pass")

    cfg = get_snowflake_config()
    assert cfg["account"] == "acct"
    assert cfg["user"] == "user"
    assert cfg["password"] == "pass"


def test_get_snowflake_config_missing(monkeypatch):
    # ensure missing raises RuntimeError
    monkeypatch.delenv("SNOWFLAKE_ACCOUNT", raising=False)
    monkeypatch.delenv("SNOWFLAKE_USER", raising=False)
    monkeypatch.delenv("SNOWFLAKE_PASSWORD", raising=False)

    try:
        get_snowflake_config()
        raised = False
    except RuntimeError:
        raised = True

    assert raised
