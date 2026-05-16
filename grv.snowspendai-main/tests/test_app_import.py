import importlib


def test_app_importable():
    mod = importlib.import_module("snowspendai.app")
    assert hasattr(mod, "main")
    assert callable(mod.main)
