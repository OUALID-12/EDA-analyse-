# PortNet EDA - Streamlit Web App

## Installation

```bash
pip install streamlit plotly
```

## Running the App

```bash
streamlit run streamlit_app.py
```

The app will open automatically in your browser at `http://localhost:8501`

## Features

### 🏠 Home Page
- Project overview
- Quick statistics
- Key objectives

### 📊 Dashboard Overview
- Interactive visualizations
- Multiple tabs for different views
- Real-time filtering

### 📈 Univariate Analysis
- Target variable distribution
- Statistical summaries
- Categorical variable exploration

### 🔗 Bivariate Analysis
- BAD delay correlation
- Group comparisons
- Interactive scatter plots

### 🌍 Geographic Analysis
- Country-level delays
- Port performance
- Risk mapping

### 📅 Temporal Analysis
- Year-over-year trends
- Time series visualization
- Seasonal patterns

### 💼 Business Insights
- KPIs dashboard
- Strategic recommendations
- Priority actions

### 🤖 ML Preparation
- Feature engineering summary
- Model specifications
- Data export

## Deployment Options

### Local Development
```bash
streamlit run streamlit_app.py
```

### Streamlit Cloud (Free)
1. Push code to GitHub
2. Go to share.streamlit.io
3. Connect repository
4. Deploy!

### Docker
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "streamlit_app.py"]
```

## Tips

- Use sidebar for navigation
- Interactive charts support zoom and pan
- Download processed data from ML Preparation page
- All visualizations are publication-ready
