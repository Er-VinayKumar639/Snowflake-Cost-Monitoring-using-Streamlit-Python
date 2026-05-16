import streamlit as st


@st.cache_data(show_spinner=False)
def get_cached_theme_colors(theme_name: str) -> dict:
    """Cached theme colors for better performance."""
    # Light theme colors
    LIGHT_THEME = {
    "primary": "#0066CC",
    "secondary": "#666666",
    "accent": "#FF6B35",
    "success": "#22C55E",
    "warning": "#F59E0B",
    "danger": "#EF4444",
    "background": "#FFFFFF",
    "surface": "#F3F4F6",
    "text": "#1F2937",
    "border": "#E5E7EB",
    }

    # Dark theme colors
    DARK_THEME = {
    "primary": "#3B82F6",
    "secondary": "#9CA3AF",
    "accent": "#FF8C42",
    "success": "#10B981",
    "warning": "#FBBF24",
    "danger": "#F87171",
    "background": "#0F172A",
    "surface": "#1E293B",
    "text": "#F1F5F9",
    "border": "#334155",
    }
    
    return LIGHT_THEME if theme_name == "light" else DARK_THEME


def init_session_state() -> None:
    """Initialize session state with default values."""
    if "theme" not in st.session_state:
        st.session_state.theme = "light"


def get_theme_colors() -> dict:
    """Get the current theme colors based on session state."""
    theme = getattr(st.session_state, "theme", "light")
    return get_cached_theme_colors(theme)


@st.cache_data(show_spinner=False)
def _cached_css_styles(theme_name: str) -> str:
    """Generate and cache CSS styles for performance."""
    theme = get_cached_theme_colors(theme_name)

    css = f"""
    <style>
    :root {{
        --primary: {theme['primary']};
        --secondary: {theme['secondary']};
        --accent: {theme['accent']};
        --success: {theme['success']};
        --warning: {theme['warning']};
        --danger: {theme['danger']};
        --background: {theme['background']};
        --surface: {theme['surface']};
        --text: {theme['text']};
        --border: {theme['border']};
    }}

    /* Header Styles */
    .header-container {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 20px;
        background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
        border-radius: 10px;
        color: white;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }}

    .header-brand {{
        display: flex;
        align-items: center;
        gap: 15px;
    }}

    .brand-icon {{
        font-size: 40px;
    }}

    .brand-title {{
        font-size: 24px;
        font-weight: bold;
        letter-spacing: 1px;
    }}

    .brand-subtitle {{
        font-size: 14px;
        opacity: 0.9;
    }}

    .header-tagline {{
        font-size: 12px;
        opacity: 0.8;
    }}

    /* Section Headers */
    .section-header {{
        font-size: 20px;
        font-weight: bold;
        color: var(--text);
        margin: 20px 0 15px 0;
        padding-bottom: 10px;
        border-bottom: 2px solid var(--primary);
    }}

    /* Filter Styles */
    .filter-title {{
        font-size: 16px;
        font-weight: bold;
        color: var(--primary);
        margin-bottom: 15px;
    }}

    /* Metric Cards */
    .metric-card {{
        background: var(--surface);
        border: 1px solid var(--border);
        border-radius: 8px;
        padding: 15px;
        text-align: center;
        transition: all 0.3s ease;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
    }}

    .metric-card:hover {{
        border-color: var(--primary);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
        transform: translateY(-2px);
    }}

    .stat-label {{
        font-size: 12px;
        color: var(--secondary);
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 8px;
    }}

    .stat-value {{
        font-size: 24px;
        font-weight: bold;
        color: var(--primary);
    }}

    /* Error Box */
    .error-box {{
        background-color: var(--danger);
        color: white;
        padding: 20px;
        border-radius: 8px;
        border-left: 4px solid var(--danger);
        margin: 20px 0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }}

    /* Tab Styling */
    [data-baseweb="tab"] {{
        border-bottom: 2px solid transparent;
        color: var(--secondary);
    }}

    [data-baseweb="tab"][aria-selected="true"] {{
        border-bottom-color: var(--primary);
        color: var(--primary);
    }}

    /* Divider */
    hr {{
        border-color: var(--border);
    }}

    /* Overall Text Color */
    body {{
        color: var(--text);
    }}
    </style>
    """
    return css


def apply_theme_styles() -> None:
    """Apply CSS styling for the current theme."""
    theme = getattr(st.session_state, "theme", "light")
    css = _cached_css_styles(theme)
    st.markdown(css, unsafe_allow_html=True)
