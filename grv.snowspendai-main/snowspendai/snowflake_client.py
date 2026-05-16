import logging

from snowflake.snowpark import Session
from snowflake.snowpark.context import get_active_session

from .config import get_snowflake_config

logger = logging.getLogger(__name__)


def get_snowflake_session() -> Session:
    """Get or create a Snowflake session."""
    try:
        active_session = get_active_session()
        if active_session is not None:
            logger.info("Using active Snowflake session")
            return active_session
    except Exception as exc:
        logger.debug("Active session not available: %s", exc)

    config = get_snowflake_config()
    logger.info("Creating new Snowflake session from credentials")
    return Session.builder.configs(config).create()
