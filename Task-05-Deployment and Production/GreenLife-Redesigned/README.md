# 🌱 GreenLife – Sustainability Tracker

## 1. Project Overview

GreenLife is a web-based sustainability tracking application developed using Python and Flask. It helps users monitor their daily electricity consumption and travel activities, estimate their carbon emissions, and understand their environmental impact through visual dashboards.

The main purpose of this project is to encourage people to adopt environmentally friendly habits and make more sustainable lifestyle choices.

## 2. Live Project

**Live Website:** https://greenlife-sustainability.onrender.com

**GitHub Repository:** https://github.com/sanikad7499/Yuvaintern-Python-Developer-Internship

**Deployment Platform:** Render

## 3. Project Objectives

- Track daily electricity consumption and travel activities.
- Calculate estimated carbon emissions.
- Display monthly environmental impact.
- Provide graphical representations of emission data.
- Maintain records of user activities.
- Encourage sustainable lifestyle habits.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite | Database management |
| HTML | Webpage structure |
| CSS | Website styling |
| JavaScript | Interactive functionality |
| Chart.js | Data visualisation |
| Gunicorn | Production web server |
| GitHub | Source code management |
| Render | Cloud deployment |

## 5. Main Features

### Dashboard
Displays important sustainability information, including:
- Total monthly CO₂ emissions.
- Total activities logged.
- Electricity consumption.
- Travel emissions.

### Activity Tracking
Users can record electricity consumption and different travel activities.

### Emission Calculation
The application calculates estimated carbon emissions based on the entered activity amount and its configured emission factor.

### Data Visualisation
The dashboard includes:
- Doughnut chart for category-wise emissions.
- Bar chart for monthly emission trends.

### Recent Activities
Displays previously recorded activities with consumption amounts, dates and estimated emissions.

### Sustainability Tips
Provides simple suggestions related to energy conservation, transportation and waste management.

## 6. Emission Calculation

The application uses the following formula:

**Estimated CO₂ emissions = Activity Amount × Emission Factor**

Configured project assumptions:

| Activity | Emission Factor |
|---|---:|
| Electricity | 0.70 kg CO₂e/kWh |
| Car | 0.18 kg CO₂e/km |
| Two Wheeler | 0.10 kg CO₂e/km |
| Bus | 0.08 kg CO₂e/km |
| Train | 0.04 kg CO₂e/km |

*Note: These are illustrative project values used for estimation, not verified official emission factors.*

## 7. Project Structure

```text
GreenLife-Redesigned/
│
├── app.py
├── greenlife.db
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

The project may also contain testing files and folders from the previous internship task.

## 8. Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/sanikad7499/Yuvaintern-Python-Developer-Internship.git
```

### Step 2: Open the Project Folder

Navigate to:

```text
Task-05-Deployment and Production/GreenLife-Redesigned
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

## 9. Deployment on Render

The application was deployed using Render by connecting the GitHub repository.

### Deployment Configuration

| Setting | Value |
|---|---|
| Platform | Render |
| Branch | main |
| Runtime | Python |
| Root Directory | Task-05-Deployment and Production/GreenLife-Redesigned |
| Build Command | python -m pip install -r requirements.txt && python -m pip install gunicorn |
| Start Command | gunicorn app:app |

### Deployment Steps

1. Uploaded the project files to GitHub.
2. Created a new Web Service on Render.
3. Connected the GitHub repository.
4. Configured the project root directory.
5. Added the required build and start commands.
6. Installed the required Python dependencies.
7. Deployed the application.
8. Opened and tested the live website in a browser.

**Live Deployment URL:** https://greenlife-sustainability.onrender.com

## 10. Testing and Verification

During the previous testing task, the project recorded:

- 34 test cases passed.
- 0 test cases failed.

The deployed application was also checked through a web browser.

The following features were visually verified:

- Dashboard loading.
- Activity addition success message.
- Monthly emissions summary.
- Electricity consumption summary.
- Emission charts.
- Recent activity records.
- Sustainability tips.

### Deployment Evidence

The deployed dashboard displayed the following values in the captured screenshots:

| Parameter | Observed Result |
|---|---:|
| Monthly CO₂ emissions | 54.60 kg |
| Activities logged | 6 |
| Electricity consumption | 78.00 kWh |
| Doughnut chart | Displayed |
| Emission trend chart | Displayed |

These values represent the application data at the time of screenshot capture.

## 11. Challenges Faced During Deployment

### 1. Incorrect Build Command
Initially, an incorrect command was entered during dependency installation.

**Solution:** Corrected the command to use pip for installing the requirements file.

### 2. Gunicorn Module Not Found
During deployment, Render displayed the error:

`No module named gunicorn`

**Solution:** Updated the build command to explicitly install Gunicorn.

### 3. Gunicorn Command Not Found
The application could not initially locate the Gunicorn executable.

**Solution:** Reinstalled the dependencies and performed a fresh deployment.

### 4. Deployment Verification
A successful build did not initially confirm that the application was running.

**Solution:** Checked the deployment logs and opened the public Render URL in a browser.

## 12. Limitations

- The current application uses SQLite for storing activity records.
- Render's free service filesystem is temporary, so database records may not survive restarts or redeployments.
- Emission factors are illustrative and can be improved using verified regional data.
- Authentication and additional security features can be added in future versions.

## 13. Future Improvements

- Integrate PostgreSQL for persistent database storage.
- Add user authentication and individual user accounts.
- Provide monthly and yearly sustainability reports.
- Add downloadable PDF and CSV reports.
- Improve emission calculations using verified regional emission factors.
- Add more sustainability categories.
- Introduce personalised sustainability recommendations.

## 14. Conclusion

GreenLife Sustainability Tracker is a practical web application developed to create awareness about environmental impact and sustainable living.

Through this project, I gained practical experience in Python, Flask, database management, data visualisation, GitHub and cloud deployment using Render.

The deployment process also helped me understand dependency management, production servers, deployment errors and application verification.

The project was successfully deployed and opened through its public website.

---

**Internship:** Yuvaintern Python Developer Internship

**Task:** Task 5 – Deployment and Production

**Project:** GreenLife – Sustainability Tracker
