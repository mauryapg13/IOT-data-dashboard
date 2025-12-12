import streamlit as st
import requests
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import time
from datetime import datetime

st.set_page_config(page_title="IoT Sensor Dashboard", layout="wide")

def login():
    st.title("Login")
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")
        if submitted:
            if username == "admin" and password == "password":
                st.session_state['logged_in'] = True
                st.rerun()
            else:
                st.error("Invalid username or password")

def show_dashboard():
    st.title("Real-Time IoT Sensor Dashboard")

    df = fetch_data()
    df = df.sort_values(by='timestamp')

    if df.empty:
        st.warning("Could not fetch data from the backend. Please ensure the backend and simulator are running.")
    else:
        st.sidebar.header("Dashboard Controls")
        
        if st.sidebar.button("Logout"):
            st.session_state['logged_in'] = False
            st.rerun()

        device_ids = df['device_id'].unique()
        selected_devices = st.sidebar.multiselect("Select Device(s)", device_ids, default=device_ids)

        min_date = df['timestamp'].min().date()
        max_date = df['timestamp'].max().date()
        date_range = st.sidebar.date_input("Select Date Range", [min_date, max_date])

        smoothing_window = st.sidebar.slider("Smoothing Window (for Rolling Average)", 1, 50, 5)
        iqr_multiplier = st.sidebar.slider("IQR Multiplier for Anomaly Detection", 1.0, 3.0, 1.5, 0.1)

        filtered_df = df[df['device_id'].isin(selected_devices)]
        if len(date_range) == 2:
            start_date, end_date = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1]).replace(hour=23, minute=59, second=59)
            filtered_df = filtered_df[(filtered_df['timestamp'] >= start_date) & (filtered_df['timestamp'] <= end_date)]

        if filtered_df.empty:
            st.warning("No data available for the selected filters.")
        else:
            st.header("Live Metrics")
            latest_data = filtered_df.sort_values(by='timestamp', ascending=False).iloc[0]
            
            col1, col2, col3 = st.columns(3)
            col1.metric("Latest Temperature", f"{latest_data['temperature']:.2f} °C", f"{latest_data['temperature'] - filtered_df['temperature'].mean():.2f} °C vs Avg")
            col2.metric("Latest Humidity", f"{latest_data['humidity']:.2f} %", f"{latest_data['humidity'] - filtered_df['humidity'].mean():.2f} % vs Avg")
            col3.metric("Latest Air Quality", f"{latest_data['air_quality']:.2f}", f"{latest_data['air_quality'] - filtered_df['air_quality'].mean():.2f} vs Avg")

            st.header("Sensor Data Visualization")
            
            for metric in ['temperature', 'humidity', 'air_quality']:
                metric_df = filtered_df[['timestamp', 'device_id', metric]].copy()
                metric_df['rolling_avg'] = metric_df.groupby('device_id')[metric].transform(lambda x: x.rolling(window=smoothing_window).mean())
                
                anomalies = detect_anomalies_iqr(metric_df, metric, iqr_multiplier)
                plot_metric(metric_df, metric, anomalies)

            st.header("Raw Data")
            st.dataframe(filtered_df)

            @st.cache_data
            def convert_df_to_csv(df_to_convert):
                return df_to_convert.to_csv().encode('utf-8')

            csv = convert_df_to_csv(filtered_df)
            st.download_button(
                label="Download data as CSV",
                data=csv,
                file_name='sensor_data.csv',
                mime='text/csv',
            )
    time.sleep(5)
    st.rerun()

@st.cache_data(ttl=5)
def fetch_data():
    try:
        response = requests.get("http://localhost:8000/latest?limit=1000")
        if response.status_code == 200:
            data = response.json()
            if not data:
                return pd.DataFrame()
            df = pd.DataFrame(data)
            df['timestamp'] = pd.to_datetime(df['timestamp'], format='ISO8601')
            return df
        else:
            st.error(f"Backend returned a non-200 status code: {response.status_code}")
            return pd.DataFrame()
    except requests.exceptions.RequestException as e:
        st.error(f"An error occurred while fetching data from the backend: {e}")
        return pd.DataFrame()

def detect_anomalies_iqr(df: pd.DataFrame, metric: str, iqr_multiplier: float = 1.5) -> pd.DataFrame:
    """
    Detects anomalies in a specific metric using the Interquartile Range (IQR) method.
    """
    Q1 = np.percentile(df[metric], 25)
    Q3 = np.percentile(df[metric], 75)
    IQR = Q3 - Q1
    lower_bound = Q1 - (iqr_multiplier * IQR)
    upper_bound = Q3 + (iqr_multiplier * IQR)
    
    anomalies = df[(df[metric] < lower_bound) | (df[metric] > upper_bound)]
    return anomalies

def plot_metric(df, metric, anomalies):
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.lineplot(data=df, x='timestamp', y=metric, hue='device_id', ax=ax, alpha=0.5)
    
    if not anomalies.empty:
        sns.scatterplot(data=anomalies, x='timestamp', y=metric, hue='device_id', ax=ax, color='red', s=100, legend=False, marker='X')

    if 'rolling_avg' in df.columns:
        sns.lineplot(data=df, x='timestamp', y='rolling_avg', ax=ax, color='black', linestyle='--', label='Rolling Avg')

    ax.set_title(f'{metric.replace("_", " ").title()} Over Time')
    ax.set_xlabel('Timestamp')
    ax.set_ylabel(metric.replace("_", " ").title())
    plt.xticks(rotation=45)
    st.pyplot(fig)

if st.session_state.get('logged_in'):
    show_dashboard()
else:
    login()