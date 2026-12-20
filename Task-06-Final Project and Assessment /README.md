# GreenLife – Sustainability Tracker

## Project Overview

GreenLife is a Python-based web application developed to help users monitor their daily activities and understand their estimated carbon footprint.

The application allows users to record activities such as electricity consumption and transportation, calculate estimated CO₂ emissions, and view their sustainability progress through an interactive dashboard.

## Objectives

- Track daily activities related to carbon emissions.
- Calculate estimated CO₂ emissions.
- Display activity information through charts and statistics.
- Encourage environmentally responsible habits.
- Allow users to export activity records as CSV reports.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Chart.js
- Pytest

## Main Features

1. **Dashboard:** Displays activity statistics and estimated carbon emissions.
2. **Activity Tracking:** Allows users to add and manage daily activities.
3. **Carbon Calculation:** Estimates emissions based on activity type and quantity.
4. **Data Visualisation:** Displays activity information through charts.
5. **Sustainability Tips:** Provides suggestions for adopting environmentally friendly habits.
6. **CSV Export:** Allows users to download their activity records and estimated emissions.
7. **Input Validation:** Prevents invalid activity amounts and dates.
8. **Automated Testing:** Uses Pytest to verify important application functions.

## Project Structure

```text
GreenLife-Redesigned/
│
├── app.py
├── greenlife.db
├── requirements.txt
├── README.md
├── static/
├── templates/
└── tests/
    └── test_app.py
```

## Installation and Execution

1. Download or clone the project.
2. Open the project folder in VS Code.
3. Install the required dependencies:

```bash
py -m pip install -r requirements.txt
```

4. Start the application:

```bash
py app.py
```

5. Open the following address in your browser:

```text
http://127.0.0.1:5000
```

## Running Automated Tests

Execute the following command:

```bash
py -m pytest -v
```

The project includes automated tests for dashboard loading, valid activity insertion, invalid input rejection, and CSV export.

**Latest test result:** 4 tests passed.

## Deployment

The application was deployed using Render.

Live Application:

https://greenlife-sustainability.onrender.com

## Carbon Emission Calculation

The application uses illustrative emission factors to estimate carbon emissions. These values are assumptions used for this project and should not be treated as official emission measurements.

Estimated emissions are calculated using:

**CO₂ Emissions = Activity Amount × Emission Factor**

## Future Improvements

- User registration and login.
- Monthly and yearly sustainability reports.
- More detailed environmental recommendations.
- Additional activity categories.
- Improved data visualisation.

## Conclusion

GreenLife demonstrates how Python and web development technologies can be used to create a practical sustainability tracking application. It combines activity management, carbon emission estimation, data visualisation, automated testing, and CSV reporting in one platform.
