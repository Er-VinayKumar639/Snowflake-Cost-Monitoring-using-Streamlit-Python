import logging
import sys
from pathlib import Path
import streamlit as st

sf_user = st.secrets["snowflake"]["user"]
sf_password = st.secrets["snowflake"]["password"]
if __package__ is None:  # pragma: no cover
    root_dir = Path(__file__).resolve().parent.parent
    if str(root_dir) not in sys.path:
        sys.path.insert(0, str(root_dir))

from snowspendai.data_loader import load_usage_data
from snowspendai.dashboard import render_filters, render_key_metrics, render_visualizations
from snowspendai.layout import configure_page, render_header, render_theme_toggle
from snowspendai.snowflake_client import get_snowflake_session
from snowspendai.theme import get_theme_colors, init_session_state, apply_theme_styles

logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger(__name__)


@st.cache_resource
def cached_snowflake_session():
    return get_snowflake_session()


@st.cache_data(ttl=3600, show_spinner=False)
def cached_usage_data():
    session = cached_snowflake_session()
    return load_usage_data(session)


def render_error(exc: Exception) -> None:
    logger.error("Application error: %s", exc, exc_info=True)
    error_msg = str(exc)
    st.markdown(
        f"""
        <div class="error-box">
            <strong>⚠️ Error Loading Dashboard</strong><br>
            {error_msg}
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("📋 Troubleshooting Steps"):
        st.markdown(
            """
            1. **Verify Snowflake Credentials**: Ensure all environment variables are set correctly
               - `SNOWFLAKE_ACCOUNT` - Your Snowflake account identifier
               - `SNOWFLAKE_USER` - Your Snowflake username
               - `SNOWFLAKE_PASSWORD` - Your Snowflake password
               - Optional: `SNOWFLAKE_ROLE`, `SNOWFLAKE_WAREHOUSE`, `SNOWFLAKE_DATABASE`, `SNOWFLAKE_SCHEMA`

            2. **Check User Permissions**: Your role must have access to:
               - `SNOWFLAKE.ORGANIZATION_USAGE` views
               - (Typically requires `ACCOUNTADMIN` or `OrgAdmin` role)

            3. **Network Connectivity**: Ensure your network can reach Snowflake's API

            4. **View Documentation**: [Snowflake Organization Usage Views](https://docs.snowflake.com/en/sql-reference/organization-usage)
            """
        )
    st.code(f"Error Details:\n{error_msg}")


def main() -> None:
    configure_page()
    init_session_state()
    # Apply theme early before rendering to avoid flash
    apply_theme_styles()
    render_theme_toggle()

    try:
        with st.spinner("Loading Snowflake data..."):
            df = cached_usage_data()

        if df.empty:
            st.warning(
                "⚠️ No data available in the usage view. Please check your Snowflake credentials and permissions."
            )
            return

        # Render header and content
        render_header()

        df_filtered = render_filters(df)
        render_key_metrics(df_filtered, get_theme_colors())
        render_visualizations(df_filtered, get_theme_colors())

    except Exception as exc:
        render_error(exc)


if __name__ == "__main__":
    main()
