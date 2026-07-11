# 🩺 DiaCare AI – AI-Powered Diabetes Prediction & Health Recommendation System

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-Web_App-black?style=for-the-badge&logo=flask)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-green?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue?style=for-the-badge&logo=sqlite)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple?style=for-the-badge&logo=bootstrap)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

---

## 📖 Project Overview

DiaCare AI is an AI-powered healthcare web application developed using Machine Learning and Flask. The system predicts whether a patient is diabetic or non-diabetic using medical parameters and provides personalized health recommendations.

The application offers:

- AI-based Diabetes Prediction
- Prediction Confidence Score
- Risk Analysis
- Personalized Diet Recommendation
- Exercise Recommendation
- Daily Water Intake Suggestion
- Dashboard Analytics
- Prediction History
- PDF Report Generation
- Secure User Authentication

DiaCare AI provides a simple and interactive interface to help users understand their diabetes risk while maintaining prediction records for future reference.

---

# 🎯 Objectives

- Predict diabetes using Machine Learning.
- Provide quick and accurate prediction results.
- Recommend healthy foods and lifestyle improvements.
- Store previous prediction records.
- Generate downloadable health reports.
- Build a responsive healthcare web application.

---

# ✨ Features

- 🔐 Secure User Login & Registration
- 🤖 AI-Based Diabetes Prediction
- 📊 Prediction Confidence Score
- 🚦 Low / Medium / High Risk Analysis
- 🥗 Personalized Food Recommendations
- 🏃 Exercise Suggestions
- 💧 Daily Water Intake Recommendation
- 📈 Dashboard Analytics
- 🥧 Risk Distribution Pie Chart
- 📜 Prediction History
- 🗑️ Clear Prediction History
- 📄 Download PDF Report
- 📱 Responsive User Interface
- 💾 SQLite Database Integration

---

# 📂 Dataset

## Pima Indians Diabetes Dataset

The project uses the Pima Indians Diabetes Dataset, a widely used benchmark dataset for diabetes prediction research.

### Input Features

- Pregnancies
- Glucose
- Blood Pressure
- Skin Thickness
- Insulin
- Body Mass Index (BMI)
- Diabetes Pedigree Function (DPF)
- Age

---

# ⚙️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Flask | Backend Framework |
| Scikit-learn | Machine Learning |
| Pandas | Data Processing |
| NumPy | Numerical Computing |
| HTML5 | Web Structure |
| CSS3 | Styling |
| Bootstrap 5 | Responsive UI |
| SQLite | Database |
| Chart.js | Dashboard Analytics |
| ReportLab | PDF Report Generation |
| Joblib | Model Serialization |
| VS Code | Development Environment |

---

# 🧠 Machine Learning Model

### Algorithm Used

**Logistic Regression**

The model is trained using Logistic Regression, a supervised machine learning classification algorithm that predicts whether a patient is diabetic or non-diabetic.

### Training Pipeline

- Data Collection
- Data Cleaning
- Feature Selection
- Feature Scaling using StandardScaler
- Train-Test Split
- Model Training
- Model Evaluation
- Prediction

---

# 🔄 Project Workflow

```text
Patient Health Parameters
          │
          ▼
Input Validation
          │
          ▼
Data Preprocessing
(StandardScaler)
          │
          ▼
Logistic Regression Model
          │
          ▼
Probability Prediction
          │
          ▼
Risk Classification
          │
          ▼
Food Recommendation
          │
          ▼
Exercise Recommendation
          │
          ▼
Prediction History
          │
          ▼
Generate PDF Report
```

---

# 🏗️ System Architecture

```text
               User

                 │

                 ▼

      Web Interface (HTML/CSS)

                 │

                 ▼

          Flask Backend

                 │

       ┌─────────┴──────────┐

       ▼                    ▼

Machine Learning       SQLite Database

(Logistic Regression)  (History Storage)

       │                    │

       └─────────┬──────────┘

                 ▼

        Prediction Result

                 │

                 ▼

 Recommendation + PDF Report
```

---

# 📊 Model Performance

- Algorithm : Logistic Regression
- Problem Type : Binary Classification
- Prediction Output : Diabetic / Non-Diabetic
- Model Accuracy : **Approximately 78–79%**

---

# 🖥️ Application Modules

### Home Page

- Project Introduction
- Navigation

### Authentication

- User Registration
- User Login
- Logout

### Dashboard

- Welcome Screen
- Total Predictions
- Risk Analytics
- Pie Chart Visualization

### Prediction

- Health Parameter Input
- Diabetes Prediction
- Prediction Probability
- Risk Level

### Recommendations

- Healthy Foods
- Exercise Suggestions
- Water Intake

### History

- Previous Predictions
- Clear History

### Report

- Download PDF Report

---

# 📸 Project Screenshots

Add your screenshots inside a folder named **screenshots**.

Example:

```text
screenshots/
│
├── login.png
├── dashboard.png
├── prediction.png
├── result.png
├── history.png
├── analytics.png
```

Then display them like this:

# 📸 Project Screenshots

## 🏠 Home

![Home](screenshots/home.png)

---

## 🔐 Login

![Login](screenshots/login.png)

---

## 📊 Dashboard

![Dashboard](screenshots/dashboard1.png)

---

## 📈 Dashboard Analytics

![Dashboard Analytics](screenshots/dashboard2.png)

---

## 📝 Prediction Form

![Prediction Form](screenshots/prediction-form.png)

---

## 📋 Prediction Result

![Prediction Result](screenshots/result.png)

---

## 📜 Prediction History

![Prediction History](screenshots/history.png)
```

---

# 📁 Project Structure

```text
DiaCare-AI
│
├── app.py
├── recommendation.py
├── requirements.txt
├── README.md
├── model
│   ├── diabetes_model.pkl
│   └── scaler.pkl
│
├── database
│   └── history.db
│
├── static
│   ├── css
│   ├── images
│   └── js
│
├── templates
│   ├── index.html
│   ├── dashboard.html
│   ├── login.html
│   ├── signup.html
│   ├── predict.html
│   ├── result.html
│   ├── history.html
│   └── about.html
│
└── dataset
    └── diabetes.csv
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/DiaCare-AI.git
```

Navigate into the project

```bash
cd DiaCare-AI
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

# 💡 Future Enhancements

- Deep Learning Models
- Cloud Deployment
- Mobile Application
- Email Report Generation
- SMS Notifications
- Doctor Recommendation System
- Healthcare Chatbot
- Real-Time Glucose Monitoring
- Electronic Health Record (EHR) Integration

---

# 👩‍💻 Author

**Diksha Sinha**

B.Tech – Computer Science & Engineering (Data Science & Cloud Computing)

Sarala Birla University

🌐 **GitHub:** [dikshasinha01](https://github.com/dikshasinha01)

💼 **LinkedIn:** [Diksha Sinha](https://www.linkedin.com/in/diksha-sinha-4a2465302/)

---

# 📜 License

This project is licensed under the MIT License.

---

# ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub.