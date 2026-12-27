# EV Range Prediction & Route Intelligence

An Electric Vehicle (EV) range analysis project focused on understanding energy consumption, estimating driving efficiency, and evaluating route feasibility through an interactive dashboard.

## Overview

Electric vehicle range depends on several factors, including driving speed, power consumption, outside temperature, and auxiliary energy usage.

This project explores EV telemetry data and develops a machine learning workflow for energy consumption analysis, alongside an interactive dashboard for route feasibility assessment.

## Key Features

- Interactive EV dashboard.
- Automatic updates when dashboard sliders are adjusted.
- Available vehicle range and planned route comparison.
- Remaining range and safety reserve calculation.
- Route feasibility status:
  - Route Feasible
  - Tight – Low Reserve
  - Charging Required
- Trip breakdown and range comparison visualization.

## Machine Learning

The project includes a Ridge Regression pipeline trained using historical EV telemetry features.

The model uses 19 engineered features extracted from a 60-second historical driving window.

These features include:

- Driving speed statistics
- Vehicle power statistics
- Battery voltage statistics
- Outside air temperature
- Stationary percentage
- Air conditioning consumption
- Heater consumption

### Model Performance

| Metric | Result |
|---|---:|
| MAE | 56.455 Wh/km |
| RMSE | 67.966 Wh/km |
| R² Score | 0.106 |

The model's performance is modest and should be interpreted with this limitation in mind.

## Dashboard

The latest dashboard is:

`app/ev_range_intelligence.py`

It provides an interactive route feasibility simulator using two adjustable inputs:

1. Available vehicle range (km)
2. Planned route distance (km)

Results update automatically when either input changes.

**Important:** The two-slider dashboard is a deterministic route feasibility simulator, not a direct output of the trained Ridge Regression model.

## Technology Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Matplotlib / Plotly (where used in the notebook)

## Installation

Clone the repository:

```bash
git clone https://github.com/RohanWayal10/EV_Range_Prediction
cd EV_Range_Prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run app/ev_range_intelligence.py
```

## Project Structure

```text
EV_Range_Prediction/
│
├── app/
│   └── ev_range_intelligence.py
│
├── models/
│   └── ridge_19.pkl
│
├── notebooks/
│
├── README.md
├── requirements.txt
└── .gitignore
```

*The structure above represents the intended repository organization.*


## Dataset Reference

This project uses the **Vehicle Energy Dataset (VED)** published by researchers at the University of Michigan.

**Original Dataset Repository:**  
https://github.com/gsoh/VED

**Research Paper:**  
Geunseob Oh, David J. LeBlanc, and Huei Peng,  
"Vehicle Energy Dataset (VED), A Large-scale Dataset for Vehicle Energy Consumption Research."

IEEE Transactions on Intelligent Transportation Systems.

**Paper DOI:** https://doi.org/10.1109/TITS.2020.3035596

**Dataset Description:**

VED contains real-world vehicle telemetry data, including driving speed, GPS trajectories, energy consumption, battery measurements, and auxiliary power usage.

The dataset was collected from vehicles operating in Ann Arbor, Michigan, USA.

**Data Usage:**  
The VED dataset is used for data exploration, feature engineering, and machine learning experiments in this project.

All original dataset ownership and attribution belong to the respective VED authors.



## Limitations

- The Ridge model was trained on a limited set of Nissan Leaf vehicles.
- Model performance is modest.
- The route feasibility dashboard uses a simplified range and reserve calculation.
- The dashboard does not currently provide universal real-world EV range predictions.

## Future Improvements

- Improve model accuracy using more diverse EV telemetry.
- Extend vehicle and driving-condition support.
- Integrate real-world route and elevation information.
- Develop more advanced battery and energy consumption analysis.

## Project Status

Interactive dashboard and initial machine learning experimentation completed. Further improvements are planned.