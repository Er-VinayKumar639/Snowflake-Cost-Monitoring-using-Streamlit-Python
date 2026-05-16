from datetime import datetime, date
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


@st.cache_data(show_spinner=False)
def _cache_unique_values(df: pd.DataFrame, column: str) -> list:
    """Cache unique values from DataFrame column."""
    return sorted(df[column].unique().tolist())


def show_error_modal(error_msg: str) -> None:
    """Display error message in a styled modal popup."""
    st.error(
        f"⚠️ **Error Loading Dashboard**\n\n{error_msg}",
        icon="🚨"
    )
    st.info(
        "**Troubleshooting Tips:**\n\n"
        "1. **Check date selection** - Ensure end date is after start date\n"
        "2. **Verify credentials** - Check Snowflake connection\n"
        "3. **Reload page** - Click 'R' or refresh browser\n"
        "4. **Check permissions** - Ensure your role has access to ORGANIZATION_USAGE",
        icon="💡"
    )


def validate_date_range(start_date, end_date) -> tuple:
    """Validate date range and return clean dates or raise error."""
    try:
        # Handle tuple/list inputs
        if isinstance(start_date, (tuple, list)):
            raise ValueError("Invalid date selection. Please select a valid date range.")
        if isinstance(end_date, (tuple, list)):
            raise ValueError("Invalid date selection. Please select a valid date range.")
        
        # Convert to date objects if needed
        if isinstance(start_date, datetime):
            start_date = start_date.date()
        if isinstance(end_date, datetime):
            end_date = end_date.date()
        
        # Validate date order
        if start_date > end_date:
            raise ValueError(f"Start date ({start_date}) cannot be after end date ({end_date})")
        
        return start_date, end_date
    except (TypeError, ValueError) as e:
        raise ValueError(f"Date validation error: {str(e)}") from e

TAB_LABELS = [
    "📈 Trends",
    "🏢 Accounts",
    "🌍 Regions",
    "⚙️ Service Types",
    "📋 Data",
]

def render_filters(df: pd.DataFrame) -> pd.DataFrame:
    """Render sidebar filters and return a filtered DataFrame."""
    try:
        with st.sidebar:
            st.markdown('<div class="filter-title">🔍 Dashboard Filters</div>', unsafe_allow_html=True)

            min_date = df["USAGE_DATE"].min().date()
            max_date = df["USAGE_DATE"].max().date()
            default_start = max(min_date, max_date - pd.Timedelta(days=30))
            default_end = max_date

            date_range = st.date_input(
                "📅 Date Range",
                value=(default_start, default_end),
                min_value=min_date,
                max_value=max_date,
            )

            # Validate and parse date range
            if isinstance(date_range, (list, tuple)) and len(date_range) == 2:
                start_date, end_date = validate_date_range(date_range[0], date_range[1])
            else:
                start_date = end_date = date_range
                start_date, end_date = validate_date_range(start_date, end_date)

            df_filtered = df[(df["USAGE_DATE"].dt.date >= start_date) &
                             (df["USAGE_DATE"].dt.date <= end_date)]

            accounts = ["All Accounts"] + sorted(df_filtered["ACCOUNT_NAME"].unique().tolist())
            selected_account = st.selectbox("🏢 Account", accounts)
            if selected_account != "All Accounts":
                df_filtered = df_filtered[df_filtered["ACCOUNT_NAME"] == selected_account]

            service_types = ["All Services"] + sorted(df_filtered["SERVICE_TYPE"].unique().tolist())
            selected_service_type = st.multiselect(
                "⚙️ Service Type",
                service_types,
                default=["All Services"],
            )
            if "All Services" not in selected_service_type:
                df_filtered = df_filtered[df_filtered["SERVICE_TYPE"].isin(selected_service_type)]

            regions = ["All Regions"] + sorted(df_filtered["REGION"].unique().tolist())
            selected_region = st.selectbox("🌍 Region", regions)
            if selected_region != "All Regions":
                df_filtered = df_filtered[df_filtered["REGION"] == selected_region]

            service_levels = ["All Levels"] + sorted(df_filtered["SERVICE_LEVEL"].unique().tolist())
            selected_service_level = st.selectbox("📊 Service Level", service_levels)
            if selected_service_level != "All Levels":
                df_filtered = df_filtered[df_filtered["SERVICE_LEVEL"] == selected_service_level]

            exclude_adjustments = st.checkbox("✓ Exclude Adjustments", value=True)
            if exclude_adjustments:
                df_filtered = df_filtered[df_filtered["IS_ADJUSTMENT"] == False]

            st.divider()
            st.markdown(f"**Filtered Records:** {len(df_filtered):,}")

        return df_filtered
    except ValueError as e:
        show_error_modal(str(e))
        return df.iloc[0:0]  # Return empty DataFrame
        st.markdown(f"**Filtered Records:** {len(df_filtered):,}")

    return df_filtered


def render_key_metrics(df_filtered: pd.DataFrame, colors: dict) -> None:
    """Render the top metric cards."""
    st.markdown('<div class="section-header">📊 Key Metrics</div>', unsafe_allow_html=True)
    metric_cols = st.columns(5)

    total_cost = df_filtered["USAGE_IN_CURRENCY"].sum()
    unique_accounts = df_filtered["ACCOUNT_NAME"].nunique()
    total_usage = df_filtered["USAGE"].sum()
    avg_daily_cost = df_filtered.groupby("USAGE_DATE")["USAGE_IN_CURRENCY"].sum().mean()
    unique_regions = df_filtered["REGION"].nunique()

    metric_values = [
        ("Total Cost", f"${total_cost:,.0f}"),
        ("Accounts", f"{unique_accounts}"),
        ("Total Credits", f"{total_usage:,.0f}"),
        ("Avg Daily Cost", f"${avg_daily_cost:,.0f}"),
        ("Regions", f"{unique_regions}"),
    ]

    for column, (label, value) in zip(metric_cols, metric_values):
        column.markdown(
            f"""
            <div class="metric-card">
                <div class="stat-label">{label}</div>
                <div class="stat-value">{value}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()


def render_visualizations(df_filtered: pd.DataFrame, colors: dict) -> None:
    """Render the dashboard tabs and charts."""
    plotly_template = "plotly_dark" if st.session_state.theme == "dark" else "plotly_white"
    tab1, tab2, tab3, tab4, tab5 = st.tabs(TAB_LABELS)

    with tab1:
        render_trends_tab(df_filtered, plotly_template, colors)

    with tab2:
        render_accounts_tab(df_filtered, plotly_template)

    with tab3:
        render_regions_tab(df_filtered, plotly_template)

    with tab4:
        render_service_types_tab(df_filtered, plotly_template)

    with tab5:
        render_data_tab(df_filtered)


def render_trends_tab(df_filtered: pd.DataFrame, plotly_template: str, colors: dict) -> None:
    st.markdown('### Usage & Cost Trends')

    daily_cost = df_filtered.groupby("USAGE_DATE")["USAGE_IN_CURRENCY"].sum().reset_index()
    daily_cost.columns = ["Date", "Cost"]

    # Create line chart with shadow effect
    fig_daily = go.Figure()
    
    # Add shadow layer (thicker, lower opacity line)
    fig_daily.add_trace(go.Scatter(
        x=daily_cost["Date"],
        y=daily_cost["Cost"],
        mode='lines',
        name='Shadow',
        line=dict(
            color=colors["primary"],
            width=12,
        ),
        opacity=0.2,
        hoverinfo='skip',
        showlegend=False,
    ))
    
    # Add main line with markers
    fig_daily.add_trace(go.Scatter(
        x=daily_cost["Date"],
        y=daily_cost["Cost"],
        mode='lines+markers',
        name='Daily Cost',
        line=dict(
            color=colors["primary"],
            width=3,
        ),
        marker=dict(
            size=6,
            color=colors["accent"],
            line=dict(color=colors["primary"], width=2),
        ),
        hovertemplate='<b>Date:</b> %{x|%Y-%m-%d}<br><b>Cost:</b> $%{y:,.2f}<extra></extra>',
    ))
    
    # Update layout
    fig_daily.update_layout(
        title="Daily Cost Trend",
        xaxis_title="Date",
        yaxis_title="Cost ($)",
        template=plotly_template,
        hovermode="x unified",
        height=400,
    )
    
    st.plotly_chart(
        fig_daily, 
        width="stretch",
        config={
            "displaylogo": False,
            "responsive": True,
        },
    )

    col1, col2 = st.columns(2)

    with col1:
        service_trend = df_filtered.groupby(["USAGE_DATE", "SERVICE_TYPE"])["USAGE_IN_CURRENCY"].sum().reset_index()
        fig_service = px.area(
            service_trend,
            x="USAGE_DATE",
            y="USAGE_IN_CURRENCY",
            color="SERVICE_TYPE",
            title="Cost by Service Type Over Time",
            template=plotly_template,
        )
        fig_service.update_layout(height=400)
        st.plotly_chart(fig_service, width="stretch",    
            config={
                "displaylogo": False,
                "responsive": True,
            },
        )

    with col2:
        billing_trend = df_filtered.groupby(["USAGE_DATE", "BILLING_TYPE"])["USAGE_IN_CURRENCY"].sum().reset_index()
        fig_billing = px.area(
            billing_trend,
            x="USAGE_DATE",
            y="USAGE_IN_CURRENCY",
            color="BILLING_TYPE",
            title="Cost by Billing Type Over Time",
            template=plotly_template,
        )
        fig_billing.update_layout(height=400)
        st.plotly_chart(fig_billing, width="stretch", config={
            "displaylogo": False,
            "responsive": True,
        },
    )


def render_accounts_tab(df_filtered: pd.DataFrame, plotly_template: str) -> None:
    st.markdown('### Account Analysis')

    account_cost = df_filtered.groupby("ACCOUNT_NAME")["USAGE_IN_CURRENCY"].sum().reset_index()
    account_cost = account_cost.sort_values("USAGE_IN_CURRENCY", ascending=True).tail(15)

    fig_accounts = px.bar(
        account_cost,
        x="USAGE_IN_CURRENCY",
        y="ACCOUNT_NAME",
        orientation="h",
        title="Top 15 Accounts by Cost",
        template=plotly_template,
        color="USAGE_IN_CURRENCY",
        color_continuous_scale="Blues",
    )
    fig_accounts.update_layout(height=400)
    st.plotly_chart(fig_accounts, width="stretch", config={
            "displaylogo": False,
            "responsive": True,
        },
    )

    col1, col2 = st.columns(2)

    with col1:
        service_level_cost = df_filtered.groupby("SERVICE_LEVEL")["USAGE_IN_CURRENCY"].sum().reset_index()
        fig_service_level = px.pie(
            service_level_cost,
            values="USAGE_IN_CURRENCY",
            names="SERVICE_LEVEL",
            title="Cost Distribution by Service Level",
            template=plotly_template,
            hole=0.4,
        )
        fig_service_level.update_layout(height=400)
        st.plotly_chart(fig_service_level, width="stretch",     config={
            "displaylogo": False,
            "responsive": True,
            },
        )

    with col2:
        rating_cost = df_filtered.groupby("RATING_TYPE")["USAGE_IN_CURRENCY"].sum().reset_index()
        fig_rating = px.pie(
            rating_cost,
            values="USAGE_IN_CURRENCY",
            names="RATING_TYPE",
            title="Cost by Rating Type",
            template=plotly_template,
            hole=0.4,
        )
        fig_rating.update_layout(height=400)
        st.plotly_chart(fig_rating, width="stretch", 
            config={
                "displaylogo": False,
                "responsive": True,
            },
        )


def render_regions_tab(df_filtered: pd.DataFrame, plotly_template: str) -> None:
    st.markdown('### Regional Analysis')

    col1, col2 = st.columns(2)

    with col1:
        region_cost = df_filtered.groupby("REGION")["USAGE_IN_CURRENCY"].sum().reset_index()
        region_cost = region_cost.sort_values("USAGE_IN_CURRENCY", ascending=True)

        fig_region = px.bar(
            region_cost,
            x="USAGE_IN_CURRENCY",
            y="REGION",
            orientation="h",
            title="Cost by Region",
            template=plotly_template,
            color="USAGE_IN_CURRENCY",
            color_continuous_scale="Viridis",
        )
        fig_region.update_layout(height=400)
        st.plotly_chart(fig_region, width="stretch",
            config={
                "displaylogo": False,
                "responsive": True,
            },
        )

    with col2:
        fig_region_pie = px.pie(
            region_cost,
            values="USAGE_IN_CURRENCY",
            names="REGION",
            title="Regional Cost Distribution",
            template=plotly_template,
            hole=0.3,
        )
        fig_region_pie.update_layout(height=400)
        st.plotly_chart(fig_region_pie, width="stretch", config={
            "displaylogo": False,
            "responsive": True,
        },)

    region_trend = df_filtered.groupby(["USAGE_DATE", "REGION"])["USAGE_IN_CURRENCY"].sum().reset_index()
    st.markdown('#### Regional Cost Trends Over Time')

    fig_regional_trend = px.line(
        region_trend,
        x="USAGE_DATE",
        y="USAGE_IN_CURRENCY",
        color="REGION",
        title="Region Trends",
        template=plotly_template,
        markers=True,
    )
    fig_regional_trend.update_layout(hovermode="x unified", height=400)
    st.plotly_chart(fig_regional_trend, width="stretch", config={
            "displaylogo": False,
            "responsive": True,
        },
    )


def render_service_types_tab(df_filtered: pd.DataFrame, plotly_template: str) -> None:
    st.markdown('### Service Type Analysis')

    col1, col2 = st.columns(2)

    with col1:
        service_cost = df_filtered.groupby("SERVICE_TYPE")["USAGE_IN_CURRENCY"].sum().reset_index()
        service_cost = service_cost.sort_values("USAGE_IN_CURRENCY", ascending=True)

        fig_service_bar = px.bar(
            service_cost,
            x="USAGE_IN_CURRENCY",
            y="SERVICE_TYPE",
            orientation="h",
            title="Cost by Service Type",
            template=plotly_template,
            color="USAGE_IN_CURRENCY",
        )
        fig_service_bar.update_layout(height=400)
        st.plotly_chart(fig_service_bar, width="stretch",     config={
            "displaylogo": False,
            "responsive": True,
            },
        )

    with col2:
        usage_type_cost = df_filtered.groupby("USAGE_TYPE")["USAGE_IN_CURRENCY"].sum().reset_index()
        usage_type_cost = usage_type_cost.sort_values("USAGE_IN_CURRENCY", ascending=True).tail(10)

        fig_usage_type = px.bar(
            usage_type_cost,
            x="USAGE_IN_CURRENCY",
            y="USAGE_TYPE",
            orientation="h",
            title="Top 10 Usage Types by Cost",
            template=plotly_template,
            color="USAGE_IN_CURRENCY",
            color_continuous_scale="Oranges",
        )
        fig_usage_type.update_layout(height=400)
        st.plotly_chart(fig_usage_type, width="stretch", config={
            "displaylogo": False,
            "responsive": True,
        },)

    service_trend_detailed = df_filtered.groupby(["USAGE_DATE", "SERVICE_TYPE"])["USAGE_IN_CURRENCY"].sum().reset_index()
    fig_service_trend = px.line(
        service_trend_detailed,
        x="USAGE_DATE",
        y="USAGE_IN_CURRENCY",
        color="SERVICE_TYPE",
        title="Service Type Cost Trends",
        template=plotly_template,
        markers=True,
    )
    fig_service_trend.update_layout(hovermode="x unified", height=400)
    st.plotly_chart(fig_service_trend, width="stretch", config={
            "displaylogo": False,
            "responsive": True,
        },
    )


def render_data_tab(df_filtered: pd.DataFrame) -> None:
    st.markdown('### Raw Data Explorer')

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Records", f"{len(df_filtered):,}")
    with col2:
        st.metric(
            "Date Range",
            f"{df_filtered['USAGE_DATE'].min().date()} to {df_filtered['USAGE_DATE'].max().date()}",
        )
    with col3:
        st.metric("Organizations", df_filtered["ORGANIZATION_NAME"].nunique())

    st.markdown('#### Detailed Usage Data')

    all_columns = df_filtered.columns.tolist()
    default_columns = [
        "USAGE_DATE",
        "ACCOUNT_NAME",
        "SERVICE_TYPE",
        "USAGE_TYPE",
        "USAGE",
        "USAGE_IN_CURRENCY",
        "REGION",
        "SERVICE_LEVEL",
    ]

    selected_columns = st.multiselect(
        "Select columns to display",
        all_columns,
        default=default_columns,
    )

    display_df = df_filtered[selected_columns].copy() if selected_columns else df_filtered.copy()

    sort_column = st.selectbox("Sort by", display_df.columns.tolist())
    sort_order = st.radio("Sort order", ["Descending", "Ascending"], horizontal=True)
    display_df = display_df.sort_values(
        by=sort_column,
        ascending=(sort_order == "Ascending"),
    )

    rows_per_page = st.selectbox("Rows per page", [25, 50, 100, 500], index=1)
    total_rows = len(display_df)
    total_pages = max(1, (total_rows - 1) // rows_per_page + 1)

    page = st.number_input("Page", min_value=1, max_value=total_pages, value=1)
    start_idx = (page - 1) * rows_per_page
    end_idx = min(start_idx + rows_per_page, total_rows)

    st.dataframe(
        display_df.iloc[start_idx:end_idx],
        width="stretch",
        height=500,
    )

    st.caption(f"Showing rows {start_idx + 1} to {end_idx} of {total_rows}")

    csv = df_filtered.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="📥 Download Filtered Data as CSV",
        data=csv,
        file_name=f"snowflake_usage_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        mime="text/csv",
    )
