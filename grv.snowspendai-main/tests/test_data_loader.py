import pandas as pd

from types import SimpleNamespace

from snowspendai.data_loader import load_usage_data


def test_load_usage_data_converts_date():
    # Create a fake session where sql().to_pandas() returns a DataFrame
    data = {
        "USAGE_DATE": ["2026-01-01", "2026-01-02"],
        "USAGE_IN_CURRENCY": [10, 20],
    }
    df = pd.DataFrame(data)

    class FakeResult:
        def to_pandas(self):
            return df

    class FakeSession:
        def sql(self, _query):
            return FakeResult()

    session = FakeSession()
    out = load_usage_data(session)
    assert pd.api.types.is_datetime64_any_dtype(out["USAGE_DATE"]) or out["USAGE_DATE"].dtype == "datetime64[ns]"
    assert len(out) == 2
