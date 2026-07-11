from flask import Flask, render_template, request
import joblib
import numpy as np
import sqlite3
import pandas as pd
import os
from datetime import datetime
from flask import session, redirect, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
from flask import send_file

from reportlab.platypus import SimpleDocTemplate, Paragraph, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Table
from reportlab.platypus import TableStyle
from reportlab.lib import colors
from reportlab.lib.units import inch

from recommendation import get_recommendation


# =====================================
# Flask App
# =====================================

app = Flask(__name__)

app.secret_key = "diacare_ai_secret_key_2026"

# =====================================
# Create Required Folders
# =====================================

os.makedirs("database", exist_ok=True)


# =====================================
# Load ML Model
# =====================================

MODEL_PATH = "model/diabetes_model.pkl"
SCALER_PATH = "model/scaler.pkl"

model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)


# =====================================
# Database
# =====================================

DATABASE = "database/history.db"


def create_database():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT NOT NULL,

        email TEXT UNIQUE NOT NULL,

        password TEXT NOT NULL

    )

    """)

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS history(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        prediction_date TEXT,

        pregnancies INTEGER,

        glucose REAL,

        blood_pressure REAL,

        skin_thickness REAL,

        insulin REAL,

        bmi REAL,

        dpf REAL,

        age INTEGER,

        prediction TEXT,

        probability REAL,

        risk TEXT

    )

    """)

    conn.commit()

    conn.close()


create_database()


# =====================================
# Home Page
# =====================================

@app.route("/")
def home():

    if "user" in session:

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM history")
        total_predictions = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM history WHERE risk='High'")
        high_risk = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM history WHERE risk='Medium'")
        medium_risk = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM history WHERE risk='Low'")
        low_risk = cursor.fetchone()[0]

        cursor.execute("""
        SELECT risk, COUNT(*)
        FROM history
        GROUP BY risk
        """)
        chart_data = cursor.fetchall()
        cursor.execute("""
        SELECT prediction_date, prediction, risk
        FROM history
        ORDER BY id DESC
        LIMIT 5
        """)

        recent_history = cursor.fetchall()

        conn.close()

        return render_template(
            "dashboard.html",
            username=session["user"],
            total_predictions=total_predictions,
            high_risk=high_risk,
            medium_risk=medium_risk,
            low_risk=low_risk,
            chart_data=chart_data,
            recent_history=recent_history
        )

    return render_template("index.html")

@app.route("/signup", methods=["GET", "POST"])

def signup():

    if request.method == "POST":

        name = request.form["name"]

        email = request.form["email"]

        password = generate_password_hash(

            request.form["password"]

        )

        conn = sqlite3.connect(DATABASE)

        cursor = conn.cursor()

        try:

            cursor.execute(

                """

                INSERT INTO users

                (name,email,password)

                VALUES(?,?,?)

                """,

                (name,email,password)

            )

            conn.commit()

            flash(

                "Account Created Successfully",

                "success"

            )

            return redirect("/login")

        except:

            flash(

                "Email Already Exists",

                "danger"

            )

        conn.close()

    return render_template("signup.html")

@app.route("/login", methods=["GET","POST"])

def login():

    if request.method=="POST":

        email=request.form["email"]

        password=request.form["password"]

        conn=sqlite3.connect(DATABASE)

        cursor=conn.cursor()

        cursor.execute(

            """

            SELECT

            name,

            password

            FROM users

            WHERE email=?

            """,

            (email,)

        )

        user=cursor.fetchone()

        conn.close()

        if user and check_password_hash(

            user[1],

            password

        ):

            session["user"]=user[0]

            return redirect("/")

        flash(

            "Invalid Email or Password",

            "danger"

        )

    return render_template("login.html")

@app.route("/logout")

def logout():

    session.clear()

    return redirect("/")


# =====================================
# Prediction Form
# =====================================

@app.route("/predict")
def predict():

    if "user" not in session:
        return redirect("/login")

    return render_template("predict.html")

@app.route("/history")
def history():

    if "user" not in session:
        return redirect("/login")

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""

    SELECT

prediction_date,

prediction,

risk,

glucose,

bmi

FROM history

    ORDER BY id DESC

    """)

    history = cursor.fetchall()

    conn.close()

    return render_template(

        "history.html",

        history=history

    )
@app.route("/clear_history", methods=["POST"])
def clear_history():

    if "user" not in session:
        return redirect("/login")

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM history")

    conn.commit()
    conn.close()

    flash("Prediction history cleared successfully.", "success")

    return redirect("/history")

# =====================================
# Prediction Result
# =====================================

@app.route("/result", methods=["POST"])
def result():

    gender = request.form["gender"]

    if gender == "Male":
        pregnancies = 0
    else:
        pregnancies = int(request.form["pregnancies"])

    glucose = float(request.form["glucose"])
    blood_pressure = float(request.form["blood_pressure"])
    skin_thickness = float(request.form["skin_thickness"])
    insulin = float(request.form["insulin"])
    bmi = float(request.form["bmi"])
    dpf = float(request.form["dpf"])
    age = int(request.form["age"])

    age = int(request.form["age"])

    user_input = pd.DataFrame([{
        "Pregnancies": pregnancies,
        "Glucose": glucose,
        "BloodPressure": blood_pressure,
        "SkinThickness": skin_thickness,
        "Insulin": insulin,
        "BMI": bmi,
        "DiabetesPedigreeFunction": dpf,
        "Age": age
    }])

    scaled_input = scaler.transform(user_input)

    prediction = model.predict(scaled_input)[0]

    probability = model.predict_proba(scaled_input)[0]
    probability = round(probability[1] * 100, 2)

    recommendation = get_recommendation(
    prediction,
    glucose,
    bmi
)
    prediction_text = recommendation["prediction"]
    risk = recommendation["risk"]
    exercise = recommendation["exercise"]
    water = recommendation["water"]
    avoid = recommendation["avoid"]
    foods = recommendation["foods"]

    # ===============================
    # Save Prediction History
    # ===============================

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO history(

            prediction_date,
            pregnancies,
            glucose,
            blood_pressure,
            skin_thickness,
            insulin,
            bmi,
            dpf,
            age,
            prediction,
            probability,
            risk

        )

        VALUES(?,?,?,?,?,?,?,?,?,?,?,?)

        """,
        (
            datetime.now().strftime("%d-%m-%Y %H:%M"),

            pregnancies,
            glucose,
            blood_pressure,
            skin_thickness,
            insulin,
            bmi,
            dpf,
            age,
            prediction_text,
            probability,
            risk,
        ),
    )

    conn.commit()

    conn.close()

    # ===============================
    # Remove Duplicate Foods
    # ===============================

    foods = foods.drop_duplicates(subset=["Food Name"])
    
    session["report"] = {

    "gender": gender,

    "prediction": prediction_text,

    "probability": probability,

    "risk": risk,

    "glucose": glucose,

    "bmi": bmi,

    "age": age,

    "exercise": exercise,

    "water": water

}

    # ===============================
    # Result Page
    # ===============================

    return render_template(

        "result.html",

        prediction=prediction_text,

        probability=probability,

        risk=risk,

        exercise=exercise,

        water=water,

        avoid=avoid,

        foods=foods

    )

@app.route("/download_report")
def download_report():

    if "report" not in session:
        return redirect("/")

    report = session["report"]

    pdf = SimpleDocTemplate("Diacare_Report.pdf")

    styles = getSampleStyleSheet()

    story = []
    
    story.append(Paragraph("<b>DiaCare AI Report</b>", styles["Title"]))
    
    story.append(Paragraph("<br/>", styles["BodyText"]))

    story.append(Paragraph("<b>Patient Details</b>", styles["Heading2"]))

    story.append(Paragraph(f"Gender : {report['gender']}", styles["BodyText"]))

    story.append(Paragraph(f"Age : {report['age']} Years", styles["BodyText"]))

    story.append(Paragraph(f"Glucose : {report['glucose']} mg/dL", styles["BodyText"]))

    story.append(Paragraph(f"BMI : {report['bmi']}", styles["BodyText"]))

    story.append(Paragraph("<br/>", styles["BodyText"]))

    story.append(Paragraph(f"Prediction : {report['prediction']}", styles["BodyText"]))

    story.append(Paragraph(f"Probability : {report['probability']} %", styles["BodyText"]))

    story.append(Paragraph(f"Risk Level : {report['risk']}", styles["BodyText"]))

    story.append(Paragraph("<br/>", styles["BodyText"]))

    story.append(Paragraph("<b>Recommendations</b>", styles["Heading2"]))

    story.append(Paragraph(f"• Exercise : {report['exercise']}", styles["BodyText"]))

    story.append(Paragraph(f"• Water Intake : {report['water']}", styles["BodyText"]))

    story.append(Paragraph("<br/>", styles["BodyText"]))

    story.append(Paragraph("<b>Health Tips</b>", styles["Heading2"]))

    story.append(Paragraph("• Walk at least 30 minutes daily.", styles["BodyText"]))

    story.append(Paragraph("• Drink sufficient water.", styles["BodyText"]))

    story.append(Paragraph("• Avoid sugary drinks and junk food.", styles["BodyText"]))

    story.append(Paragraph("• Maintain a healthy BMI.", styles["BodyText"]))

    story.append(Paragraph("• Get 7–8 hours of sleep.", styles["BodyText"]))

    story.append(Paragraph("<br/>", styles["BodyText"]))

    story.append(
    Paragraph(
        f"Generated On : {datetime.now().strftime('%d-%m-%Y %H:%M')}",
        styles["BodyText"]
    )
)

    story.append(Paragraph("<br/>", styles["BodyText"]))

    story.append(Paragraph("<b>Disclaimer</b>", styles["Heading2"]))

    story.append(
    Paragraph(
        "This report is generated using an AI-based prediction model for educational purposes only. It is not a substitute for professional medical advice.",
        styles["BodyText"]
    )
)
    pdf.build(story)

    return send_file(
        "Diacare_Report.pdf",
        as_attachment=True
    )
    
    
# =====================================
# About Page
# =====================================

@app.route("/about")
def about():

    return render_template("about.html")


# =====================================
# Run Flask
# =====================================

if __name__ == "__main__":

    app.run(

        debug=True,

        host="127.0.0.1",

        port=5000

    )