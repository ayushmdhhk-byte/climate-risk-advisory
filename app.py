import streamlit as st
import pandas as pd
import joblib
import sqlite3
import os
import shutil
import re
from difflib import SequenceMatcher
from datetime import datetime

st.set_page_config(
    page_title="Climate Risk Intelligence Platform",
    page_icon="🌍",
    layout="wide"
)

PRIMARY_DB = "climate_primary.db"
RECOVERY_DB = "climate_recovery.db"
MODEL_FILE = "climate_model.pkl"

LANG = {
    "English": {
        "title": "AI-Based Climate Risk Intelligence Platform",
        "subtitle": "Climate prediction • Water intelligence • Action engine • Seasonal planning • Data resilience",
        "user": "User Information",
        "location": "Location",
        "user_type": "User Type",
        "climate": "Current Climate Conditions",
        "temperature": "Temperature (°C)",
        "rainfall": "Rainfall (mm)",
        "humidity": "Humidity (%)",
        "wind": "Wind Speed (km/h)",
        "predict": "Predict Climate Risk",
        "risk": "Climate Risk Assessment",
        "factors": "Key Climate Factors",
        "advisory": "Personalized Advisory",
        "water": "Smart Water Stress Engine",
        "planting": "Season-wise Planting Advisor",
        "action": "AI Action Engine",
        "summary": "AI Advisory Summary",
        "explanation": "Why this result?",
        "download": "Download Advisory Report",
        "resilience": "Live Data Resilience Center",
        "blackout": "Run Blackout Simulation",
        "records": "Primary Data Store",
        "recovery": "Recovery Status",
        "healthy": "HEALTHY",
        "recovered": "RECOVERED",
        "corrupted": "CORRUPTED",
        "wiped": "WIPED"
    },
    "Hindi": {
        "title": "AI आधारित जलवायु जोखिम इंटेलिजेंस प्लेटफॉर्म",
        "subtitle": "जलवायु पूर्वानुमान • जल जानकारी • एक्शन इंजन • मौसमी योजना • डेटा सुरक्षा",
        "user": "उपयोगकर्ता जानकारी",
        "location": "स्थान",
        "user_type": "उपयोगकर्ता प्रकार",
        "climate": "वर्तमान जलवायु परिस्थितियाँ",
        "temperature": "तापमान (°C)",
        "rainfall": "वर्षा (mm)",
        "humidity": "आर्द्रता (%)",
        "wind": "हवा की गति (km/h)",
        "predict": "जलवायु जोखिम की भविष्यवाणी करें",
        "risk": "जलवायु जोखिम मूल्यांकन",
        "factors": "मुख्य जलवायु कारक",
        "advisory": "व्यक्तिगत सलाह",
        "water": "स्मार्ट जल तनाव इंजन",
        "planting": "मौसम आधारित फसल योजना",
        "action": "AI एक्शन इंजन",
        "summary": "AI सलाह सारांश",
        "explanation": "यह परिणाम क्यों?",
        "download": "सलाह रिपोर्ट डाउनलोड करें",
        "resilience": "लाइव डेटा सुरक्षा केंद्र",
        "blackout": "ब्लैकआउट सिमुलेशन चलाएँ",
        "records": "प्राथमिक डेटा स्टोर",
        "recovery": "रिकवरी स्थिति",
        "healthy": "सुरक्षित",
        "recovered": "रिकवर किया गया",
        "corrupted": "भ्रष्ट",
        "wiped": "हटा दिया गया"
    },
    "Marathi": {
        "title": "AI आधारित हवामान जोखीम इंटेलिजन्स प्लॅटफॉर्म",
        "subtitle": "हवामान अंदाज • पाणी माहिती • Action Engine • हंगामी नियोजन • डेटा सुरक्षा",
        "user": "वापरकर्ता माहिती",
        "location": "ठिकाण",
        "user_type": "वापरकर्ता प्रकार",
        "climate": "सध्याची हवामान परिस्थिती",
        "temperature": "तापमान (°C)",
        "rainfall": "पाऊस (mm)",
        "humidity": "आर्द्रता (%)",
        "wind": "वाऱ्याचा वेग (km/h)",
        "predict": "हवामान जोखीम तपासा",
        "risk": "हवामान जोखीम मूल्यांकन",
        "factors": "मुख्य हवामान घटक",
        "advisory": "वैयक्तिक सल्ला",
        "water": "स्मार्ट वॉटर स्ट्रेस इंजिन",
        "planting": "हंगामानुसार लागवड सल्ला",
        "action": "AI Action Engine",
        "summary": "AI सल्ला सारांश",
        "explanation": "हा निकाल का?",
        "download": "सल्ला रिपोर्ट डाउनलोड करा",
        "resilience": "लाइव्ह डेटा सुरक्षा केंद्र",
        "blackout": "ब्लॅकआउट सिम्युलेशन चालवा",
        "records": "प्राथमिक डेटा स्टोअर",
        "recovery": "रिकव्हरी स्थिती",
        "healthy": "सुरक्षित",
        "recovered": "रिकव्हर केले",
        "corrupted": "भ्रष्ट",
        "wiped": "हटविले"
    }
}

def get_connection(path):
    return sqlite3.connect(path, check_same_thread=False)

def initialize_store():
    for path in [PRIMARY_DB, RECOVERY_DB]:
        conn = get_connection(path)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS advisories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                location TEXT NOT NULL,
                user_type TEXT NOT NULL,
                temperature REAL NOT NULL,
                rainfall REAL NOT NULL,
                humidity REAL NOT NULL,
                wind_speed REAL NOT NULL,
                prediction TEXT NOT NULL,
                confidence REAL NOT NULL,
                water_status TEXT NOT NULL,
                season TEXT NOT NULL,
                data_state TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                event_type TEXT NOT NULL,
                record_id INTEGER,
                message TEXT NOT NULL
            )
        """)
        conn.commit()
        conn.close()

def backup_primary():
    source = get_connection(PRIMARY_DB)
    target = get_connection(RECOVERY_DB)
    source.backup(target)
    target.close()
    source.close()

def log_event(event_type, record_id, message):
    conn = get_connection(PRIMARY_DB)
    conn.execute(
        "INSERT INTO events(created_at,event_type,record_id,message) VALUES(?,?,?,?)",
        (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), event_type, record_id, message)
    )
    conn.commit()
    conn.close()

def insert_advisory(record):
    conn = get_connection(PRIMARY_DB)
    cursor = conn.execute("""
        INSERT INTO advisories(
            created_at,location,user_type,temperature,rainfall,humidity,
            wind_speed,prediction,confidence,water_status,season,data_state
        ) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)
    """, record)
    record_id = cursor.lastrowid
    conn.commit()
    conn.close()
    backup_primary()
    return record_id

def get_latest_record():
    conn = get_connection(PRIMARY_DB)
    row = conn.execute(
        "SELECT * FROM advisories ORDER BY id DESC LIMIT 1"
    ).fetchone()
    conn.close()
    return row

def get_records():
    conn = get_connection(PRIMARY_DB)
    rows = conn.execute("""
        SELECT id,created_at,location,user_type,prediction,confidence,
               water_status,season,data_state
        FROM advisories
        ORDER BY id DESC
        LIMIT 20
    """).fetchall()
    conn.close()
    return rows

def get_events():
    conn = get_connection(PRIMARY_DB)
    rows = conn.execute("""
        SELECT created_at,event_type,record_id,message
        FROM events
        ORDER BY id DESC
        LIMIT 12
    """).fetchall()
    conn.close()
    return rows

def simulate_blackout():
    latest = get_latest_record()
    if not latest:
        return None

    record_id = latest[0]
    conn = get_connection(PRIMARY_DB)
    conn.execute(
        "UPDATE advisories SET prediction=?,confidence=?,data_state=? WHERE id=?",
        ("DATA_LOST", 0.0, "CORRUPTED", record_id)
    )
    conn.commit()
    conn.close()

    conn = get_connection(PRIMARY_DB)
    conn.execute(
        "INSERT INTO events(created_at,event_type,record_id,message) VALUES(?,?,?,?)",
        (
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "BLACKOUT",
            record_id,
            "Primary record became corrupted during active operation."
        )
    )
    conn.commit()
    conn.close()
    return record_id

def recover_from_backup(record_id):
    recovery = get_connection(RECOVERY_DB)
    row = recovery.execute(
        "SELECT * FROM advisories WHERE id=?",
        (record_id,)
    ).fetchone()
    recovery.close()

    if not row:
        return False

    primary = get_connection(PRIMARY_DB)
    primary.execute("""
        UPDATE advisories
        SET created_at=?,location=?,user_type=?,temperature=?,rainfall=?,
            humidity=?,wind_speed=?,prediction=?,confidence=?,
            water_status=?,season=?,data_state=?
        WHERE id=?
    """, (
        row[1], row[2], row[3], row[4], row[5], row[6], row[7],
        row[8], row[9], row[10], row[11], "RECOVERED", row[0]
    ))
    primary.execute(
        "INSERT INTO events(created_at,event_type,record_id,message) VALUES(?,?,?,?)",
        (
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "RECOVERY",
            record_id,
            "Lost primary record restored from the recovery store."
        )
    )
    primary.commit()
    primary.close()
    backup_primary()
    return True

initialize_store()

try:
    model = joblib.load(MODEL_FILE)
except Exception:
    st.error("Climate model could not be loaded. Make sure climate_model.pkl is present.")
    st.stop()

st.sidebar.header("🌐 Language")
language = st.sidebar.selectbox("Select Language", ["English", "Hindi", "Marathi"])
T = LANG[language]

st.sidebar.markdown("---")
st.sidebar.header("👤 " + T["user"])

location = st.sidebar.text_input(T["location"], value="Kopargaon")

user_type = st.sidebar.selectbox(
    T["user_type"],
    ["Farmer", "General Public", "Local Authority"]
)

st.title("🌍 " + T["title"])
st.subheader(T["subtitle"])
st.info("The platform predicts climate risk, creates actions, stores the live advisory, detects a primary-store failure and restores the lost record from a separate recovery store.")

st.header("🌦️ " + T["climate"])

col1, col2 = st.columns(2)

with col1:
    temperature = st.number_input(
        "🌡️ " + T["temperature"],
        min_value=0.0,
        max_value=50.0,
        value=30.0,
        step=0.5
    )
    rainfall = st.number_input(
        "🌧️ " + T["rainfall"],
        min_value=0.0,
        max_value=300.0,
        value=50.0,
        step=1.0
    )

with col2:
    humidity = st.number_input(
        "💧 " + T["humidity"],
        min_value=0.0,
        max_value=100.0,
        value=70.0,
        step=1.0
    )
    wind_speed = st.number_input(
        "💨 " + T["wind"],
        min_value=0.0,
        max_value=150.0,
        value=15.0,
        step=1.0
    )

month = datetime.now().month

if month in [6, 7, 8, 9]:
    season = "Monsoon"
elif month in [10, 11]:
    season = "Post-Monsoon"
elif month in [12, 1, 2]:
    season = "Winter"
else:
    season = "Summer"

def calculate_water_stress(temp, rain, humidity):
    score = 0
    reasons = []

    if temp >= 35:
        score += 3
        reasons.append("High temperature increases water demand.")
    elif temp >= 30:
        score += 2
        reasons.append("Moderately high temperature.")

    if rain < 20:
        score += 3
        reasons.append("Low recent rainfall.")
    elif rain < 50:
        score += 2
        reasons.append("Moderate rainfall.")

    if humidity < 40:
        score += 2
        reasons.append("Low humidity may increase evaporation.")
    elif humidity < 60:
        score += 1
        reasons.append("Moderate humidity.")

    if score >= 6:
        status = "HIGH WATER STRESS"
        recommendation = [
            "Prioritize critical irrigation.",
            "Avoid unnecessary water use.",
            "Monitor soil moisture frequently.",
            "Prefer efficient irrigation methods."
        ]
    elif score >= 3:
        status = "MODERATE WATER STRESS"
        recommendation = [
            "Monitor soil moisture.",
            "Plan irrigation according to crop requirement.",
            "Avoid over-irrigation.",
            "Track rainfall before irrigation."
        ]
    else:
        status = "LOW WATER STRESS"
        recommendation = [
            "Maintain normal irrigation planning.",
            "Continue monitoring soil moisture.",
            "Use rainfall efficiently."
        ]

    return status, score, reasons, recommendation

def seasonal_crop_advisor(current_season, rainfall):
    if current_season == "Monsoon":
        crops = ["🌾 Rice / Paddy", "🌽 Maize", "🫘 Soybean / Pulses", "🥜 Groundnut"]
        note = "Rainfall is relatively low; prefer drought-tolerant crop planning." if rainfall < 30 else "Rainfall conditions are more suitable for rain-fed crop planning."
    elif current_season == "Post-Monsoon":
        crops = ["🌾 Wheat", "🫘 Chickpea / Gram", "🧅 Onion", "🌻 Oilseed crops"]
        note = "Post-monsoon conditions can support rabi crop planning where water is available."
    elif current_season == "Winter":
        crops = ["🌾 Wheat", "🫘 Chickpea", "🥬 Vegetables", "🌻 Oilseed crops"]
        note = "Cooler conditions generally support rabi-season planning."
    else:
        crops = ["🌽 Heat-tolerant maize", "🫘 Pulses", "🥬 Selected vegetables", "🌾 Drought-tolerant crops"]
        note = "Higher temperatures increase the importance of water-efficient crop planning."

    return crops, note

def action_engine(prediction, temp, rainfall, humidity, wind, current_user_type):
    actions = []

    if prediction == "High":
        actions.append(("🔴 URGENT", "Monitor official weather warnings and prepare for possible disruption."))
        actions.append(("🔴 URGENT", "Avoid unnecessary exposure to potentially unsafe outdoor conditions."))
    elif prediction == "Medium":
        actions.append(("🟠 IMPORTANT", "Increase monitoring of local weather conditions."))
        actions.append(("🟠 IMPORTANT", "Prepare for possible changes in field or outdoor activities."))
    else:
        actions.append(("🟢 NORMAL", "Continue routine monitoring of climate conditions."))

    if temp >= 35:
        actions.append(("🟠 HEAT", "High temperature detected — prioritize hydration and reduce unnecessary heat exposure."))
    if rainfall >= 100:
        actions.append(("🟠 RAIN", "Heavy rainfall indicator — check drainage and possible water accumulation."))
    elif rainfall < 20:
        actions.append(("🟠 WATER", "Low rainfall detected — review irrigation and water conservation planning."))
    if wind >= 50:
        actions.append(("🟠 WIND", "High wind speed — protect vulnerable equipment, crops and temporary structures."))
    if humidity >= 85:
        actions.append(("🟡 HUMIDITY", "High humidity — increase crop monitoring for moisture-related problems."))

    if current_user_type == "Farmer":
        actions.append(("👨‍🌾 FARM", "Inspect crop condition and soil moisture before major field operations."))
    elif current_user_type == "General Public":
        actions.append(("👥 PUBLIC", "Follow local safety guidance and weather alerts."))
    else:
        actions.append(("🏛️ AUTHORITY", "Increase local monitoring and review emergency preparedness."))

    return actions

def explain_risk(prediction, temp, rainfall, humidity, wind):
    reasons = []

    if temp >= 35:
        reasons.append("Temperature is relatively high.")
    if rainfall >= 100:
        reasons.append("Rainfall is relatively high.")
    if rainfall < 20:
        reasons.append("Rainfall is relatively low.")
    if humidity >= 85:
        reasons.append("Humidity is high.")
    if wind >= 50:
        reasons.append("Wind speed is high.")

    if not reasons:
        reasons.append("No major threshold-based condition was detected.")

    return reasons

if st.button("🚀 " + T["predict"], use_container_width=True):
    input_data = pd.DataFrame({
        "temperature": [temperature],
        "rainfall": [rainfall],
        "humidity": [humidity],
        "wind_speed": [wind_speed]
    })

    try:
        prediction = model.predict(input_data)[0]
        probabilities = model.predict_proba(input_data)[0]
        confidence = max(probabilities) * 100
    except Exception as e:
        st.error(f"Prediction error: {e}")
        st.stop()

    water_status, water_score, water_reasons, water_actions = calculate_water_stress(
        temperature, rainfall, humidity
    )

    actions = action_engine(
        prediction,
        temperature,
        rainfall,
        humidity,
        wind_speed,
        user_type
    )

    record = (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        location,
        user_type,
        temperature,
        rainfall,
        humidity,
        wind_speed,
        str(prediction),
        float(confidence),
        water_status,
        season,
        "HEALTHY"
    )

    record_id = insert_advisory(record)
    st.session_state["latest_record_id"] = record_id
    st.session_state["prediction"] = prediction
    st.session_state["confidence"] = confidence
    st.session_state["water_status"] = water_status
    st.session_state["water_score"] = water_score
    st.session_state["water_reasons"] = water_reasons
    st.session_state["water_actions"] = water_actions
    st.session_state["actions"] = actions
    st.session_state["explanations"] = explain_risk(
        prediction, temperature, rainfall, humidity, wind_speed
    )
    st.session_state["crops"], st.session_state["crop_note"] = seasonal_crop_advisor(
        season, rainfall
    )

    st.success(f"Live advisory saved as record #{record_id} in the primary data store.")

if "prediction" in st.session_state:
    prediction = st.session_state["prediction"]
    confidence = st.session_state["confidence"]
    water_status = st.session_state["water_status"]
    water_score = st.session_state["water_score"]
    water_reasons = st.session_state["water_reasons"]
    water_actions = st.session_state["water_actions"]
    actions = st.session_state["actions"]
    explanations = st.session_state["explanations"]
    crops = st.session_state["crops"]
    crop_note = st.session_state["crop_note"]

    st.markdown("---")
    st.header("⚠️ " + T["risk"])

    result_col1, result_col2, result_col3 = st.columns(3)

    with result_col1:
        if prediction == "High":
            st.error("🔴 HIGH RISK")
        elif prediction == "Medium":
            st.warning("🟠 MEDIUM RISK")
        else:
            st.success("🟢 LOW RISK")

    with result_col2:
        st.metric("Predicted Risk", prediction)

    with result_col3:
        st.metric("Model Confidence", f"{confidence:.1f}%")

    st.markdown("---")
    st.header("📊 " + T["factors"])

    f1, f2, f3, f4 = st.columns(4)
    with f1:
        st.metric("🌡️ Temperature", f"{temperature} °C")
    with f2:
        st.metric("🌧️ Rainfall", f"{rainfall} mm")
    with f3:
        st.metric("💧 Humidity", f"{humidity}%")
    with f4:
        st.metric("💨 Wind", f"{wind_speed} km/h")

    st.markdown("---")
    st.header("🤖 " + T["action"])

    for priority, action in actions:
        if "URGENT" in priority:
            st.error(f"{priority} — {action}")
        elif any(x in priority for x in ["IMPORTANT", "HEAT", "RAIN", "WATER"]):
            st.warning(f"{priority} — {action}")
        else:
            st.info(f"{priority} — {action}")

    st.markdown("---")
    st.header("💧 " + T["water"])

    wc1, wc2 = st.columns(2)

    with wc1:
        if "HIGH" in water_status:
            st.error("🔴 " + water_status)
        elif "MODERATE" in water_status:
            st.warning("🟠 " + water_status)
        else:
            st.success("🟢 " + water_status)

    with wc2:
        st.metric("Water Stress Score", f"{water_score}/8")

    st.subheader("Why?")
    for reason in water_reasons:
        st.write("• " + reason)

    st.subheader("💡 Water Actions")
    for action in water_actions:
        st.write("✅ " + action)

    st.markdown("---")
    st.header("🌱 " + T["planting"])
    st.metric("Current Season", season)
    st.info(crop_note)

    crop_cols = st.columns(4)
    for i, crop in enumerate(crops):
        with crop_cols[i % 4]:
            st.success(crop)

    st.markdown("---")
    st.header("🧠 " + T["explanation"])
    for reason in explanations:
        st.write("🔎 " + reason)

    st.markdown("---")
    st.header("👨‍🌾 " + T["advisory"])

    if user_type == "Farmer":
        if prediction == "High":
            advice = [
                "Avoid unnecessary field operations during risky conditions.",
                "Inspect drainage and possible waterlogging.",
                "Protect harvested crops and farm equipment.",
                "Monitor local weather alerts.",
                "Review irrigation based on water-stress status."
            ]
        elif prediction == "Medium":
            advice = [
                "Monitor rainfall and soil moisture.",
                "Inspect crop and drainage conditions.",
                "Protect essential farm equipment.",
                "Review irrigation requirements.",
                "Stay updated with local forecasts."
            ]
        else:
            advice = [
                "Normal farming activities can continue.",
                "Maintain regular crop monitoring.",
                "Use water efficiently.",
                "Continue monitoring weather conditions."
            ]
    elif user_type == "General Public":
        if prediction == "High":
            advice = [
                "Avoid unnecessary outdoor travel.",
                "Stay away from flooded or unsafe areas.",
                "Keep emergency contacts accessible.",
                "Follow official weather warnings."
            ]
        elif prediction == "Medium":
            advice = [
                "Monitor local weather updates.",
                "Take precautions while travelling.",
                "Avoid areas with visible water accumulation."
            ]
        else:
            advice = [
                "Normal activities can continue.",
                "Continue monitoring local weather updates."
            ]
    else:
        if prediction == "High":
            advice = [
                "Increase local monitoring.",
                "Prepare emergency response resources.",
                "Issue public safety notifications if required.",
                "Coordinate with relevant departments."
            ]
        elif prediction == "Medium":
            advice = [
                "Increase monitoring frequency.",
                "Review local preparedness measures.",
                "Keep emergency resources ready."
            ]
        else:
            advice = [
                "Continue routine monitoring.",
                "Maintain normal preparedness."
            ]

    for item in advice:
        st.write("✅ " + item)

    st.markdown("---")
    st.header("📈 Climate Indicators")

    chart_data = pd.DataFrame({
        "Indicator": ["Temperature", "Rainfall", "Humidity", "Wind Speed"],
        "Value": [temperature, rainfall, humidity, wind_speed]
    })

    st.bar_chart(chart_data.set_index("Indicator"))

    st.markdown("---")
    st.header("📋 " + T["summary"])

    st.success(
        f"For **{location}**, the system classified the current conditions as **{prediction} risk** for a **{user_type}**."
    )

    st.write(f"🌦️ Season: **{season}**")
    st.write(f"💧 Water Stress: **{water_status}**")
    st.write("🤖 The AI Action Engine converted the detected conditions into prioritized recommendations.")
    st.write("🌱 The Seasonal Planting Advisor provides season-based crop categories for planning support.")

    report = f"""
CLIMATE RISK ADVISORY REPORT
============================

Location: {location}
User Type: {user_type}
Season: {season}

CLIMATE CONDITIONS
------------------
Temperature: {temperature} °C
Rainfall: {rainfall} mm
Humidity: {humidity} %
Wind Speed: {wind_speed} km/h

RISK ASSESSMENT
---------------
Predicted Risk: {prediction}
Model Confidence: {confidence:.1f}%

WATER STRESS
------------
Status: {water_status}
Score: {water_score}/8

SEASONAL PLANTING
-----------------
Suggested Categories:
{chr(10).join(crops)}

AI ACTIONS
----------
{chr(10).join([f"{p}: {a}" for p, a in actions])}

PERSONALIZED ADVISORY
---------------------
{chr(10).join([f"- {a}" for a in advice])}

Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
"""

    st.download_button(
        label="📥 " + T["download"],
        data=report,
        file_name="climate_risk_advisory_report.txt",
        mime="text/plain",
        use_container_width=True
    )

st.markdown("---")
st.header("🧠 Truth Verification Center")
st.write("Submit a claim or citizen report and the system compares it with trusted reference records before presenting it as reliable information.")

TRUSTED_CLAIMS = [
    {
        "text": "PM-KISAN is a Government of India income support scheme for eligible farmer families.",
        "keywords": ["pm kisan", "pm-kisan", "government scheme", "farmer", "income support"],
        "verdict": "VERIFIED",
        "source": "Government scheme reference"
    },
    {
        "text": "The claim that PM-KISAN is a fraudulent government scheme is false.",
        "keywords": ["pm kisan", "fraudulent", "fraud", "fake", "scam"],
        "verdict": "FALSE CLAIM",
        "source": "Government scheme reference"
    },
    {
        "text": "A crop-disease treatment should not be accepted as effective only because it is forwarded in a message.",
        "keywords": ["crop disease", "treatment", "whatsapp", "forwarded", "works", "cure"],
        "verdict": "UNVERIFIED",
        "source": "Agricultural advisory safety rule"
    },
    {
        "text": "Citizen-submitted complaints require verification before they are treated as confirmed incidents.",
        "keywords": ["citizen complaint", "fake complaint", "report", "complaint", "incident"],
        "verdict": "REVIEW REQUIRED",
        "source": "Civic verification rule"
    }
]

def normalize_text(text):
    return re.sub(r"[^a-z0-9\s-]", " ", text.lower()).strip()

def verify_claim(claim):
    normalized = normalize_text(claim)
    best_match = None
    best_score = 0.0

    for item in TRUSTED_CLAIMS:
        keyword_hits = sum(1 for keyword in item["keywords"] if normalize_text(keyword) in normalized)
        keyword_score = keyword_hits / max(len(item["keywords"]), 1)
        text_score = SequenceMatcher(
            None,
            normalized,
            normalize_text(item["text"])
        ).ratio()
        score = (keyword_score * 0.7) + (text_score * 0.3)

        if score > best_score:
            best_score = score
            best_match = item

    if best_match is None or best_score < 0.18:
        return {
            "verdict": "UNVERIFIED",
            "confidence": best_score * 100,
            "matched_text": "No sufficiently strong trusted reference match was found.",
            "source": "Local trusted reference database"
        }

    if best_score < 0.35:
        return {
            "verdict": "REVIEW REQUIRED",
            "confidence": best_score * 100,
            "matched_text": best_match["text"],
            "source": best_match["source"]
        }

    return {
        "verdict": best_match["verdict"],
        "confidence": min(best_score * 100, 99.0),
        "matched_text": best_match["text"],
        "source": best_match["source"]
    }

claim = st.text_area(
    "Claim / Citizen Report",
    placeholder="Example: PM-KISAN is a fraudulent government scheme."
)

if st.button("🔎 Verify Information", use_container_width=True):
    if not claim.strip():
        st.warning("Enter a claim or report first.")
    else:
        verification = verify_claim(claim)
        st.session_state["verification"] = verification

if "verification" in st.session_state:
    verification = st.session_state["verification"]
    vc1, vc2, vc3 = st.columns(3)

    with vc1:
        if verification["verdict"] == "VERIFIED":
            st.success("🟢 VERIFIED")
        elif verification["verdict"] == "FALSE CLAIM":
            st.error("🔴 FALSE CLAIM")
        elif verification["verdict"] == "REVIEW REQUIRED":
            st.warning("🟠 REVIEW REQUIRED")
        else:
            st.info("🔵 UNVERIFIED")

    with vc2:
        st.metric("Match Confidence", f"{verification['confidence']:.1f}%")

    with vc3:
        st.metric("Decision", verification["verdict"])

    st.subheader("Evidence Match")
    st.write(verification["matched_text"])
    st.caption(f"Reference: {verification['source']}")

    if verification["verdict"] == "FALSE CLAIM":
        st.error("The system blocks this claim from being presented as trusted information.")
    elif verification["verdict"] == "UNVERIFIED":
        st.info("The system does not treat this information as fact without a trusted match.")
    elif verification["verdict"] == "REVIEW REQUIRED":
        st.warning("The system routes this information for verification instead of publishing it as confirmed.")
    else:
        st.success("The system found a strong trusted-reference match and marks the information as verified.")

st.markdown("---")
st.header("🛡️ " + T["resilience"])

latest = get_latest_record()

if latest:
    state = latest[12]
    r1, r2, r3, r4 = st.columns(4)

    with r1:
        st.metric("Record ID", latest[0])
    with r2:
        st.metric("Primary Store", state)
    with r3:
        st.metric("Recovery Store", "READY")
    with r4:
        st.metric("Stored Records", len(get_records()))

    if state == "HEALTHY":
        st.success("🟢 Primary data is healthy. A recovery copy is available.")
    elif state == "CORRUPTED":
        st.error("🔴 PRIMARY DATA CORRUPTED — recovery copy is being used for restoration.")
    elif state == "RECOVERED":
        st.success("🟢 DATA RECOVERED — the lost record has been restored from the recovery store.")

    if st.button("💥 " + T["blackout"], use_container_width=True):
        record_id = simulate_blackout()
        if record_id:
            st.session_state["blackout_record"] = record_id
            st.rerun()

    if "blackout_record" in st.session_state:
        record_id = st.session_state["blackout_record"]
        damaged = get_latest_record()

        if damaged and damaged[12] == "CORRUPTED":
            st.error(
                f"BLACKOUT DETECTED: record #{record_id} became unreadable in the primary store."
            )
            st.write("The recovery store still contains the last known valid copy.")

            if st.button("🔄 Recover Lost Record", use_container_width=True):
                if recover_from_backup(record_id):
                    del st.session_state["blackout_record"]
                    st.success(f"Record #{record_id} successfully restored.")
                    st.rerun()
                else:
                    st.error("Recovery copy could not be found.")

st.subheader("Live Primary Store")

records = get_records()

if records:
    records_df = pd.DataFrame(
        records,
        columns=[
            "ID", "Created", "Location", "User Type", "Prediction",
            "Confidence", "Water Stress", "Season", "Data State"
        ]
    )
    st.dataframe(records_df, use_container_width=True, hide_index=True)
else:
    st.info("No advisory records have been stored yet.")

st.subheader("Incident Timeline")

events = get_events()

if events:
    events_df = pd.DataFrame(
        events,
        columns=["Time", "Event", "Record ID", "Message"]
    )
    st.dataframe(events_df, use_container_width=True, hide_index=True)
else:
    st.info("No resilience events recorded yet.")

st.markdown("---")
st.caption("AI-Based Climate Risk Intelligence Platform • Live persistence and recovery prototype")


