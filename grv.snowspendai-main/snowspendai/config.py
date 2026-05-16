import os

from dotenv import load_dotenv

load_dotenv()

PAGE_CONFIG = {
    "page_title": "Snowflake Organization Usage Dashboard",
    "page_icon": "❄️",
    "layout": "wide",
    "initial_sidebar_state": "expanded",
    "menu_items": {
        "Get help": "https://docs.snowflake.com",
        "Report a bug": None,
        "About": "Snowflake Organization Usage Dashboard v2.0",
    },
}

SNOWFLAKE_ENV_MAP = {
    "account": ["SNOWFLAKE_ACCOUNT", "SF_ACCOUNT", "ACCOUNT"],
    "user": ["SNOWFLAKE_USER", "SF_USER", "USER"],
    "password": ["SNOWFLAKE_PASSWORD", "SF_PASSWORD", "PASSWORD"],
    "role": ["SNOWFLAKE_ROLE", "SF_ROLE"],
    "warehouse": ["SNOWFLAKE_WAREHOUSE", "SF_WAREHOUSE"],
    "database": ["SNOWFLAKE_DATABASE", "SF_DATABASE", "DATABASE"],
    "schema": ["SNOWFLAKE_SCHEMA", "SF_SCHEMA", "SCHEMA"],
    "region": ["SNOWFLAKE_REGION", "SF_REGION"],
}

REQUIRED_SNOWFLAKE_KEYS = ["account", "user", "password"]


def get_snowflake_config() -> dict:
    """Return Snowflake configuration from environment variables."""
    cfg = {}

    for key, env_names in SNOWFLAKE_ENV_MAP.items():
        for env_name in env_names:
            value = os.getenv(env_name)
            if value:
                cfg[key] = value
                break

    missing = [key for key in REQUIRED_SNOWFLAKE_KEYS if key not in cfg]
    if missing:
        raise RuntimeError(
            "Missing Snowflake credentials: "
            f"{', '.join(missing).upper()}. "
            "Set SNOWFLAKE_ACCOUNT, SNOWFLAKE_USER, and SNOWFLAKE_PASSWORD."
        )

    return cfg
