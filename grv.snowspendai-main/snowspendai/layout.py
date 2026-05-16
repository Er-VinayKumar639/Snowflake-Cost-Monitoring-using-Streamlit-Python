import streamlit as st

from .config import PAGE_CONFIG


def configure_page() -> None:
    """Configure the Streamlit page before any rendering occurs."""
    st.set_page_config(**PAGE_CONFIG)


def render_header() -> None:
    """Render the dashboard header and branding."""
    header_col1, header_col2, header_col3 = st.columns([1, 2, 1])
    with header_col2:
        st.markdown(
            """
            <div class="header-container">
                <div class="header-brand">
                    <div class="brand-icon">❄️</div>
                    <div>
                        <div class="brand-title">GRV.SNOWSPEND.AI</div>
                        <div class="brand-subtitle">Snowflake Usage Dashboard</div>
                    </div>
                </div>
                <div class="header-tagline">
                    Monitor Organization-wide Cloud Costs & Credits
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_theme_toggle() -> None:
    """Render the theme switcher inside the sidebar."""
    with st.sidebar:
        st.divider()
        col1, col2 = st.columns([1, 1])
        with col1:
            st.write("🎨 **Theme**")
        with col2:
            theme_options = ["☀️ Light", "🌙 Dark"]
            current_index = 0 if st.session_state.theme == "light" else 1
            theme_choice = st.radio(
                "Select Theme",
                theme_options,
                index=current_index,
                key="theme_selector",
                label_visibility="collapsed",
            )
        new_theme = "dark" if theme_choice == theme_options[1] else "light"
        if st.session_state.theme != new_theme:
            st.session_state.theme = new_theme