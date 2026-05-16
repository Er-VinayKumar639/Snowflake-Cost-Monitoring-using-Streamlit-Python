import pandas as pd

USAGE_QUERY = """
SELECT 
    ORGANIZATION_NAME,
    CONTRACT_NUMBER,
    ACCOUNT_NAME,
    ACCOUNT_LOCATOR,
    REGION,
    SERVICE_LEVEL,
    USAGE_DATE,
    USAGE_TYPE,
    USAGE,
    CURRENCY,
    USAGE_IN_CURRENCY,
    BALANCE_SOURCE,
    BILLING_TYPE,
    RATING_TYPE,
    SERVICE_TYPE,
    IS_ADJUSTMENT
FROM SNOWFLAKE.ORGANIZATION_USAGE.USAGE_IN_CURRENCY_DAILY
ORDER BY USAGE_DATE DESC
"""


def load_usage_data(session):
    """Load usage data from Snowflake and normalize timestamps."""
    df = session.sql(USAGE_QUERY).to_pandas()
    df["USAGE_DATE"] = pd.to_datetime(df["USAGE_DATE"])
    return df
