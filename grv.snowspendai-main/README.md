# ❄️ Snowflake Organization Usage Dashboard v2.0

A production-ready, feature-rich Streamlit dashboard for monitoring Snowflake organization-wide cloud costs and credit usage with real-time analytics, professional UI/UX, and theme support.

## 🎯 Features

### Core Features
- 📊 **Real-time Usage Monitoring** - Monitor organization-wide cloud costs and credit consumption
- 🎨 **Dynamic Theme Toggle** - Switch between light and dark modes seamlessly
- 📈 **Comprehensive Analytics** - 5 dashboard tabs with 15+ visualizations
- 🔍 **Advanced Filtering** - Filter by date, account, service type, region, and service level
- 📥 **Data Export** - Download filtered data as CSV with timestamp
- 💾 **Smart Caching** - 1-hour TTL caching for optimal performance
- ⚡ **Production-Ready** - Comprehensive error handling and logging

### User Interface Improvements
✨ **Elegant Design**
- Gradient header with branding
- Smooth theme transitions
- Card-based metric displays with hover effects
- Enhanced visual hierarchy
- Responsive layout

🎨 **Professional Styling**
- Light & Dark theme support
- Consistent color schemes
- Smooth animations and transitions
- Accessible typography
- Intuitive navigation

🖥️ **Dashboard Sections**
1. **📊 Key Metrics** - Total cost, accounts, credits, avg daily cost, regions
2. **📈 Trends Tab** - Daily cost trends, service type & billing type analysis
3. **🏢 Accounts Tab** - Top accounts, service level distribution, rating types
4. **🌍 Regions Tab** - Regional analysis, cost distribution, trends over time
5. **⚙️ Service Types Tab** - Service breakdown, usage types, cost trends
6. **📋 Data Tab** - Raw data explorer with sorting, pagination, export

### Production Best Practices
✅ **Logging & Monitoring**
- Structured logging for debugging
- Error tracking with full context
- Performance monitoring hooks

✅ **Error Handling**
- Graceful error messages
- Troubleshooting guide
- Detailed error logging
- User-friendly error display

✅ **Performance**
- Data caching with TTL
- Optimized SQL queries
- Efficient pandas operations
- Responsive UI interactions

✅ **Security**
- Environment variable management
- No hardcoded credentials
- Secure session handling
- Support for Snowflake roles & warehouses

✅ **Accessibility**
- Semantic HTML
- Keyboard navigation
- Clear visual hierarchy
- Color-independent information display

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Streamlit
- Pandas
- Plotly
- Snowflake Snowpark Python
- Python-dotenv

### Installation

1. **Clone or download the repository**
```bash
cd /workspaces/grv.snowspendai
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure environment variables**
Create a `.env` file in the project root:

```bash
# Required Snowflake Credentials
SNOWFLAKE_ACCOUNT=xy12345.us-east-1      # Your Snowflake account identifier
SNOWFLAKE_USER=your_username              # Your Snowflake username
SNOWFLAKE_PASSWORD=your_password          # Your Snowflake password

# Optional Configuration
SNOWFLAKE_ROLE=ACCOUNTADMIN               # Snowflake role (default: user's role)
SNOWFLAKE_WAREHOUSE=COMPUTE_WH            # Warehouse to use
SNOWFLAKE_DATABASE=SNOWFLAKE              # Database (default: SNOWFLAKE)
SNOWFLAKE_SCHEMA=ORGANIZATION_USAGE       # Schema (default: ORGANIZATION_USAGE)
SNOWFLAKE_REGION=us-east-1                # Region (if required)
```

4. **Run the dashboard**
```bash
streamlit run streamlit_app.py
```

The app will open at `http://localhost:8501`

## 📋 Environment Variables

### Required
| Variable | Description | Example |
|----------|-------------|---------|
| `SNOWFLAKE_ACCOUNT` | Snowflake account ID | `xy12345.us-east-1` |
| `SNOWFLAKE_USER` | Snowflake username | `john_doe` |
| `SNOWFLAKE_PASSWORD` | Snowflake password | `SecurePassword123!` |

### Optional
| Variable | Description | Default |
|----------|-------------|---------|
| `SNOWFLAKE_ROLE` | User role | User's default role |
| `SNOWFLAKE_WAREHOUSE` | Compute warehouse | User's default warehouse |
| `SNOWFLAKE_DATABASE` | Database name | `SNOWFLAKE` |
| `SNOWFLAKE_SCHEMA` | Schema name | `ORGANIZATION_USAGE` |
| `SNOWFLAKE_REGION` | Cloud region | Inferred from account |

## 🎨 Theme System

### Light Mode (Default)
- **Primary**: Professional Blue (#0066CC)
- **Accent**: Bright Cyan (#00D4FF)
- **Background**: Clean White
- **Best for**: Daytime use, printing, presentations

### Dark Mode
- **Primary**: Bright Cyan (#00D4FF)
- **Accent**: Soft Blue (#63B3ED)
- **Background**: Deep Navy (#0F1419)
- **Best for**: Nighttime use, reduced eye strain

### Switching Themes
1. Look for the **🎨 Theme** toggle in the left sidebar
2. Click either **☀️ Light** or **🌙 Dark**
3. Theme changes apply instantly with smooth transitions

## 📊 Dashboard Tabs

### 1. 📈 Trends Tab
Visualize usage patterns over time
- Daily cost trend line chart
- Cost by service type (area chart)
- Cost by billing type (area chart)

### 2. 🏢 Accounts Tab
Account-level analysis
- Top 15 accounts by cost (horizontal bar)
- Service level cost distribution (pie chart)
- Rating type breakdown (pie chart)

### 3. 🌍 Regions Tab
Regional cost analysis
- Cost by region (horizontal bar)
- Regional cost distribution (pie chart)
- Regional trends over time (line chart)

### 4. ⚙️ Service Types Tab
Service-level breakdown
- Cost by service type (horizontal bar)
- Top 10 usage types (horizontal bar)
- Service type trends (line chart)

### 5. 📋 Data Tab
Raw data exploration
- Summary statistics
- Customizable column selection
- Sorting and pagination
- CSV export functionality

## 🔍 Filters

All filters are located in the left sidebar and work in real-time:

- **📅 Date Range** - Select custom date range (auto-limited to available data)
- **🏢 Account** - Filter by specific account
- **⚙️ Service Type** - Multi-select service types
- **🌍 Region** - Filter by cloud region
- **📊 Service Level** - Filter by service level (e.g., Standard, Business Critical)
- **✓ Exclude Adjustments** - Toggle to exclude adjustment records

## 📈 Key Metrics

Top metrics displayed on the main dashboard:

| Metric | Description |
|--------|-------------|
| **Total Cost** | Sum of all USAGE_IN_CURRENCY for selected filters |
| **Accounts** | Count of unique accounts in filtered data |
| **Total Credits** | Sum of all USAGE units consumed |
| **Avg Daily Cost** | Average cost per day in the selected period |
| **Regions** | Count of unique cloud regions |

## 🛠️ Troubleshooting

### Issue: "Missing Snowflake credentials"
**Solution:**
- Verify `.env` file exists in project root
- Check that `SNOWFLAKE_ACCOUNT`, `SNOWFLAKE_USER`, and `SNOWFLAKE_PASSWORD` are set
- Ensure no typos in environment variable names

### Issue: "No data available in the usage view"
**Solution:**
- Verify user has `ACCOUNTADMIN` or `OrgAdmin` role
- Confirm `SNOWFLAKE.ORGANIZATION_USAGE.USAGE_IN_CURRENCY_DAILY` view is accessible
- Check Snowflake account has organization hierarchy enabled

### Issue: Dashboard loads slowly
**Solution:**
- The dashboard caches data for 1 hour. First load may take time
- Narrow your date range to reduce data volume
- Verify Snowflake warehouse is active and right-sized

## 🔒 Security & Best Practices

✅ **Security**
- Credentials stored in `.env` (added to `.gitignore`)
- No hardcoded secrets in code
- Environment variable validation
- Secure Snowflake session handling

✅ **Performance**
- Data caching with configurable TTL (default: 1 hour)
- Efficient pandas operations
- Optimized Plotly renderings
- Responsive UI with lazy loading

✅ **Code Quality**
- Modular function design
- Comprehensive error handling
- Production logging
- Clean code structure

✅ **UX/UI**
- Accessible color schemes
- Responsive layout
- Keyboard navigation support
- Clear visual feedback

## 🔄 Deployment

### Local Development
```bash
streamlit run streamlit_app.py
```

### Docker Deployment
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY streamlit_app.py .
EXPOSE 8501
CMD ["streamlit", "run", "streamlit_app.py"]
```

### Snowflake Streamlit
1. In Snowflake, create a new Streamlit app
2. Copy entire code from `streamlit_app.py`
3. Configure warehouse role access
4. Deploy and run

## 📝 Changelog

### v2.0 (2026-05-16)
- ✨ Added dynamic theme toggle (light/dark mode)
- 🎨 Complete UI/UX redesign with modern styling
- 🔧 Production-ready error handling and logging
- 🚀 Performance optimizations and caching
- 📊 Enhanced visualizations with Plotly templates
- ♿ Improved accessibility features
- 📚 Comprehensive documentation

## 💡 Usage Examples

### View Recent Costs
1. Open dashboard
2. Use default 30-day date range
3. View "Total Cost" metric and "Daily Cost Trend" chart

### Analyze Specific Account
1. Select account from **Account** filter
2. Review metrics and visualizations
3. Export filtered data for further analysis

### Compare Regions
1. Go to **Regions** tab
2. Review cost by region
3. Compare regional trends over time

### Monitor Service Usage
1. Visit **Service Types** tab
2. Review cost breakdown by service
3. Track trends and identify cost drivers

## 📞 Support & Documentation

- **Snowflake Docs**: https://docs.snowflake.com
- **Streamlit Docs**: https://docs.streamlit.io
- **Plotly Docs**: https://plotly.com/python/

## 📄 License

This project is provided as-is for monitoring Snowflake usage.

## 🙏 Credits

- **Original Author**:Vinay Kumar
- **Enhanced by**: Codespaces, Clude Haiku 4.5
- **Built with**: Streamlit, Plotly, Snowflake Snowpark

---

**Made with ❄️ for Snowflake**

Last Updated: 2026-05-17
