# 🎓 AI Student Intelligence Platform

An AI-powered Placement Readiness Prediction System that helps students evaluate their placement potential using Machine Learning. The platform predicts placement probability, analyses student skills, provides personalised improvement suggestions, calculates a resume score, and generates a professional PDF report.

---

## 📌 Project Overview

The AI Student Intelligence Platform is designed to assist students in understanding their placement readiness by analysing academic performance, technical skills, internships, certifications, projects, and communication skills.

The application uses a Machine Learning model trained on a synthetic student placement dataset and presents predictions through an interactive Streamlit dashboard.

---

## ✨ Features

- 🎯 Placement Readiness Prediction
- 📊 Placement Probability Score
- 📈 Skill Radar Chart
- 📄 Resume Score Calculator
- 🤖 AI-based Career Suggestions
- 📉 Feature Importance Visualization
- 👤 Student Profile Summary
- 📑 PDF Report Generator
- 🌙 Modern Dark Dashboard UI
- ⚡ Interactive Streamlit Application

---

## 🧠 Machine Learning Model

**Algorithm Used**

- Random Forest Classifier

**Pipeline Includes**

- Data Preprocessing
- One-Hot Encoding
- Feature Engineering
- Model Training
- Prediction Pipeline
- Probability Prediction

---

## 📊 Dataset Features

The model uses the following student attributes:

| Feature | Description |
|----------|-------------|
| CGPA | Academic Performance |
| Attendance | Attendance Percentage |
| Python Score | Python Programming Skill |
| SQL Score | Database Knowledge |
| ML Score | Machine Learning Knowledge |
| Coding Score | Programming Ability |
| Communication Score | Soft Skills |
| Projects Count | Number of Projects |
| Internship Count | Internship Experience |
| Certifications Count | Professional Certifications |
| Target Role | Desired Job Role |

---

## 💻 Tech Stack

### Programming Language

- Python

### Machine Learning

- Scikit-learn
- Pandas
- NumPy

### Data Visualization

- Matplotlib
- Plotly

### Web Framework

- Streamlit

### Model Serialization

- Joblib

### PDF Generation

- ReportLab

---

## 📂 Project Structure

```
AI-Student-Intelligence/
│
├── assets/
│   └── style.css
│
├── data/
│   └── student_placement_dataset.csv
│
├── models/
│   └── placement_model.pkl
│
├── reports/
│   └── feature_importance.png
│
├── utils/
│   ├── predictor.py
│   ├── suggestions.py
│   ├── charts.py
│   ├── company.py
│   ├── resume_score.py
│   └── report_generator.py
│
├── app.py
├── train_model.py
├── generate_dataset.py
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/lakshitaverma25/AI-Student-Intelligence.git
```

### Move into Project

```bash
cd AI-Student-Intelligence
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Train Model

```bash
python train_model.py
```

### Run Application

```bash
streamlit run app.py
```

---

## 📷 Application Preview

### Dashboard

> Add screenshot here

```
images/dashboard.png
```

### Prediction Result

> Add screenshot here

```
images/prediction.png
```

### Skill Radar Chart

> Add screenshot here

```
images/radar_chart.png
```

### Resume Score

> Add screenshot here

```
images/resume_score.png
```

---

## 📈 Model Output

The application predicts:

- Placement Status
- Placement Probability
- Resume Score
- Skill Analysis
- AI Suggestions

---

## 📑 Generated Report

The application automatically generates a professional PDF report containing:

- Student Profile
- Placement Prediction
- Placement Probability
- Resume Score
- Skill Scores

---

## 🔮 Future Improvements

- Resume Upload & Analysis
- ATS Resume Scoring
- AI Chat Career Assistant
- Company Recommendation System
- Interview Question Generator
- Job Recommendation Engine
- Multi-user Login
- Database Integration
- Cloud Deployment

---

## 📚 Learning Outcomes

This project demonstrates:

- Machine Learning Pipeline
- Classification Models
- Data Preprocessing
- Feature Engineering
- Model Deployment
- Streamlit Development
- Interactive Dashboard Design
- Data Visualization
- PDF Report Generation
- Git & GitHub Workflow

---

## 👩‍💻 Author

**Lakshita Verma**

B.Tech – Computer Science & Artificial Intelligence

Arya College of Engineering, Jaipur

---

## 🔗 Connect With Me

**GitHub**

https://github.com/lakshitaverma25

**LinkedIn**

(Add your LinkedIn profile here)

---

## ⭐ Repository

If you found this project helpful, consider giving it a ⭐ on GitHub.

---

## 📜 License

This project is developed for educational and learning purposes.