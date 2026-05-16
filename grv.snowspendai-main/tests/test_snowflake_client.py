from types import SimpleNamespace

import snowspendai.snowflake_client as client


def test_get_snowflake_session_uses_active(monkeypatch):
    monkeypatch.setattr(client, "get_active_session", lambda: "ACTIVE")

    res = client.get_snowflake_session()
    assert res == "ACTIVE"


def test_get_snowflake_session_creates(monkeypatch):
    # simulate get_active_session returning None and Session.builder.configs().create()
    monkeypatch.setattr(client, "get_active_session", lambda: None)

    class DummyBuilder:
        def __init__(self):
            self._cfg = None

        def configs(self, cfg):
            self._cfg = cfg
            return self

        def create(self):
            return "CREATED"

    class DummySessionModule:
        builder = DummyBuilder()

    # monkeypatch Session in module
    monkeypatch.setattr(client, "Session", DummySessionModule)

    # also need envs for config
    import os
    os.environ["SNOWFLAKE_ACCOUNT"] = "acct"
    os.environ["SNOWFLAKE_USER"] = "user"
    os.environ["SNOWFLAKE_PASSWORD"] = "pass"

    res = client.get_snowflake_session()
    assert res == "CREATED"
