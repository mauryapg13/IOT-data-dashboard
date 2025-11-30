# IoT Sensor Data Dashboard

## Project Overview

This project is a complete end-to-end IoT data pipeline that simulates sensor data, sends it to a backend service, stores it in a database, and visualizes it on a real-time web dashboard. The dashboard provides analytics, anomaly detection, and data export capabilities.

---

## Architecture

The project follows a simple, yet powerful, microservice-oriented architecture:

```
+------------------+      +------------------+      +-----------------+      +--------------------+
|                  |      |                  |      |                 |      |                    |
|  Simulator.py    +----->|  FastAPI Backend +----->|   MongoDB       +----->|  Streamlit Dashboard |
| (Data Generation)|      |  (main.py)       |      | (Data Storage)  |      |  (dashboard.py)    |
|                  |      |                  |      |                 |      |                    |
+------------------+      +------------------+      +-----------------+      +--------------------+
```

1.  **Simulator (`simulator/simulator.py`):** A Python script that generates mock sensor data (temperature, humidity, air quality) and sends it to the backend every 2 seconds.
2.  **Backend (`backend/`):** A FastAPI application that provides a REST API to receive and retrieve sensor data. It connects to a MongoDB database for data persistence.
3.  **Database:** A MongoDB instance that stores the time-series sensor data in a collection named `sensor_data` within the `iot_dashboard` database.
4.  **Frontend (`frontend/dashboard.py`):** A Streamlit web application that fetches data from the backend, displays it in real-time, and provides tools for analysis and visualization.

---

## Features

- **Real-time Data Simulation:** Generates realistic sensor data streams.
- **RESTful API:** FastAPI backend for robust data handling.
- **Time-Series Database:** MongoDB for efficient storage of IoT data.
- **Interactive Dashboard:** A Streamlit frontend with:
    - Live-updating charts and metrics.
    - Sidebar controls for filtering by device and time range.
    - Rolling average calculation for data smoothing.
    - Anomaly detection and visualization.
    - Summary statistics.
    - Data export to CSV.
- **Modular Analytics:** A dedicated `analytics.py` module for data processing tasks.

---

## Getting Started

### Prerequisites

- Python 3.8+
- MongoDB installed and running on `mongodb://localhost:27017/`.

### Installation

1.  **Clone the repository (or download the files).**

2.  **Navigate to the project directory:**
    ```bash
    cd iot-dashboard
    ```

3.  **Install the required Python packages:**
    ```bash
    pip install -r requirements.txt
    ```

### Running the Application

You will need to run the three components (backend, simulator, frontend) in separate terminal windows.

**1. Start the Backend:**

```bash
# In terminal 1, from the iot-dashboard/backend directory:
cd backend
uvicorn main:app --reload
```

**2. Start the Simulator:**

```bash
# In terminal 2, from the iot-dashboard/simulator directory:
cd simulator
python simulator.py
```

**3. Start the Dashboard:**

```bash
# In terminal 3, from the iot-dashboard/frontend directory:
cd frontend
streamlit run dashboard.py
```

Now, you can open your web browser and navigate to the URL provided by Streamlit (usually `http://localhost:8501`) to see the dashboard in action.

---

## Analytics Module

The `backend/analytics.py` module provides helper functions for data analysis:

- `aggregate_data(df, freq)`: Resamples the data to a specified frequency (e.g., '1T' for 1 minute) and calculates aggregate statistics (mean, min, max, std, count).
- `summary_statistics(df)`: Computes the overall summary statistics for the dataset.

---

## Dashboard Screenshots

*Since I am a text-based AI, I cannot generate images. However, when you run the dashboard, you will see a comprehensive interface with sidebar controls, live metric cards, and detailed time-series charts with anomaly highlighting.*
