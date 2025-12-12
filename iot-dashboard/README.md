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

## NumPy Integration Details

`numpy` has been extensively integrated into this project to enhance its capabilities in data generation, analytics, and visualization.

### 1. **Realistic Data Simulation (`simulator/simulator.py`)**

The most fundamental improvement `numpy` brings to this project is in the data generation process.

*   **Previous Method:** The simulator initially used Python's built-in `random.uniform()` function. This generated data points that were evenly distributed within a given range, which is not a very accurate model for real-world sensor readings.

*   **`numpy` Implementation:**
    *   We replaced `random.uniform()` with `numpy.random.normal()`. This function generates numbers from a **normal (or Gaussian) distribution**, which is a much more realistic model for sensor data. In the real world, sensor readings tend to cluster around an average value, with extreme values being less common. `numpy` allows us to simulate this by specifying a mean (the central value) and a standard deviation (how spread out the data is).
    *   We also introduced `numpy.clip()`. This function ensures that the randomly generated data stays within a plausible range (e.g., temperature doesn't go below a certain minimum or above a certain maximum). This prevents the simulation from producing physically impossible values.

**Benefit:** The simulation is now far more realistic, providing a better foundation for testing and demonstrating the dashboard's analytics features.

### 2. **Advanced Backend Analytics (`backend/analytics.py`)**

On the backend, `numpy` was used to add more sophisticated analytical capabilities.

*   **Summary Statistics:**
    *   The `summary_statistics` function was refactored to use `numpy` functions like `np.mean()`, `np.min()`, `np.max()`, and `np.std()`. While `pandas` (which was already in use) is built on `numpy`, using `numpy` directly for these calculations makes the statistical intent of the code clearer and ensures numerical consistency with other `numpy`-based functions.

*   **Statistical Anomaly Detection (Z-score):**
    *   A new function, `detect_anomalies_zscore`, was introduced. This function implements a standard statistical method for identifying outliers.
    *   It calculates the **Z-score** of each data point, which measures how many standard deviations it is away from the mean. A data point with a Z-score above a certain threshold (e.g., 3) is considered an anomaly.
    *   This entire calculation is performed efficiently using `numpy` and `scipy.stats.zscore`, which are highly optimized for these kinds of numerical operations on large arrays of data.

**Benefit:** The backend can now perform more robust, statistically-grounded analysis, moving beyond simple aggregations to identify potentially meaningful (or erroneous) data points.

### 3. **Dynamic Frontend Visualization (`frontend/dashboard.py`)**

The most visible impact of `numpy` is on the frontend, where anomaly detection became dynamic and interactive.

*   **Previous Method:** Anomaly detection was based on a simple, hardcoded threshold (e.g., `temperature > 32`). This is inflexible because a "high" temperature might be normal in one environment but an anomaly in another.

*   **`numpy` Implementation (IQR Method):**
    *   We introduced a new function, `detect_anomalies_iqr`, that uses the **Interquartile Range (IQR)** method to find anomalies.
    *   This method is more adaptive than a fixed threshold. It calculates the 25th percentile (Q1) and the 75th percentile (Q3) of the data using `numpy.percentile()`. The IQR is the range between Q1 and Q3.
    *   Anomalies are then defined as any data point that falls a certain distance below Q1 or above Q3. This "distance" is typically 1.5 times the IQR.
    *   This makes the anomaly detection **data-driven**; it adapts to the current range and distribution of the data being displayed.

*   **Interactive Control:**
    *   We added a slider to the Streamlit sidebar that allows the user to change the IQR multiplier in real-time. This directly controls the sensitivity of the `numpy`-powered anomaly detection, providing an interactive way to explore the data.

**Benefit:** The dashboard is no longer just a passive display of data. It's now an interactive tool for analysis, allowing the user to dynamically adjust the statistical parameters for anomaly detection and gain deeper insights.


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
