import streamlit as st
import pandas as pd
import joblib
from datetime import datetime

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Climate Risk Intelligence Platform",
    page_icon="🌍",
    layout="wide"
)

# ============================================================
# LOAD ML MODEL
# ============================================================

try:
    model = joblib.load("climate_model.pkl")
except Exception:
    st.error("Climate model could not be loaded. Make sure climate_model.pkl is present.")
    st.stop()


# ============================================================
# MULTILINGUAL SYSTEM
# English / Hindi / Marathi
# ============================================================

LANG = {
    "English": {
        "title": "AI-Based Climate Risk Intelligence Platform",
        "subtitle": "Climate prediction • Water intelligence • Action engine • Seasonal planning",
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
        "season": "Season",
        "water_status": "Water Stress Status",
        "actions": "Recommended Actions",
        "crop": "Suggested Crop Categories",
        "priority": "Priority",
        "low": "LOW",
        "medium": "MEDIUM",
        "high": "HIGH",
    },

    "Hindi": {
        "title": "AI आधारित जलवायु जोखिम इंटेलिजेंस प्लेटफॉर्म",
        "subtitle": "जलवायु पूर्वानुमान • जल जानकारी • एक्शन इंजन • मौसमी योजना",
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
        "season": "मौसम",
        "water_status": "जल तनाव स्थिति",
        "actions": "अनुशंसित कार्य",
        "crop": "सुझाई गई फसल श्रेणियाँ",
        "priority": "प्राथमिकता",
        "low": "कम",
        "medium": "मध्यम",
        "high": "उच्च",
    },

    "Marathi": {
        "title": "AI आधारित हवामान जोखीम इंटेलिजन्स प्लॅटफॉर्म",
        "subtitle": "हवामान अंदाज • पाणी माहिती • Action Engine • हंगामी नियोजन",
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
        "season": "हंगाम",
        "water_status": "पाण्याची ताण स्थिती",
        "actions": "शिफारस केलेल्या कृती",
        "crop": "सुचविलेल्या पिकांच्या श्रेणी",
        "priority": "प्राधान्य",
        "low": "कमी",
        "medium": "मध्यम",
        "high": "जास्त",
    }
}


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.header("🌐 Language")

language = st.sidebar.selectbox(
    "Select Language",
    ["English", "Hindi", "Marathi"]
)

T = LANG[language]

st.sidebar.markdown("---")

st.sidebar.header("👤 " + T["user"])

location = st.sidebar.text_input(
    T["location"],
    value="Kopargaon"
)

user_type = st.sidebar.selectbox(
    T["user_type"],
    [
        "Farmer",
        "General Public",
        "Local Authority"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
    "💡 Enter climate conditions and generate a risk-aware action plan."
)


# ============================================================
# HEADER
# ============================================================

st.title("🌍 " + T["title"])

st.subheader(T["subtitle"])

st.info(
    "The platform combines the existing ML risk prediction "
    "with rule-based action, water-stress and seasonal planning engines."
)


# ============================================================
# CLIMATE INPUTS
# ============================================================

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


# ============================================================
# SEASON DETECTION
# ============================================================

month = datetime.now().month

if month in [6, 7, 8, 9]:
    season = "Monsoon"
elif month in [10, 11]:
    season = "Post-Monsoon"
elif month in [12, 1, 2]:
    season = "Winter"
else:
    season = "Summer"


# ============================================================
# SMART WATER STRESS ENGINE
# ============================================================

def calculate_water_stress(temp, rain, humidity):

    score = 0
    reasons = []

    # High temperature increases water demand
    if temp >= 35:
        score += 3
        reasons.append("High temperature increases water demand.")
    elif temp >= 30:
        score += 2
        reasons.append("Moderately high temperature.")

    # Low rainfall reduces water availability
    if rain < 20:
        score += 3
        reasons.append("Low recent rainfall.")
    elif rain < 50:
        score += 2
        reasons.append("Moderate rainfall.")

    # Low humidity increases evaporation tendency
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


# ============================================================
# SEASONAL PLANTING ENGINE
# ============================================================

def seasonal_crop_advisor(season, rainfall, temperature):

    if season == "Monsoon":

        crops = [
            "🌾 Rice / Paddy",
            "🌽 Maize",
            "🫘 Soybean / Pulses",
            "🥜 Groundnut"
        ]

        if rainfall < 30:
            note = "Rainfall is relatively low; prefer drought-tolerant crop planning."

        else:
            note = "Rainfall conditions are more suitable for rain-fed crop planning."

    elif season == "Post-Monsoon":

        crops = [
            "🌾 Wheat",
            "🫘 Chickpea / Gram",
            "🧅 Onion",
            "🌻 Oilseed crops"
        ]

        note = "Post-monsoon conditions can support rabi crop planning where water is available."

    elif season == "Winter":

        crops = [
            "🌾 Wheat",
            "🫘 Chickpea",
            "🥬 Vegetables",
            "🌻 Oilseed crops"
        ]

        note = "Cooler conditions generally support rabi-season planning."

    else:

        crops = [
            "🌽 Heat-tolerant maize",
            "🫘 Pulses",
            "🥬 Selected vegetables",
            "🌾 Drought-tolerant crops"
        ]

        note = "Higher temperatures increase the importance of water-efficient crop planning."

    return crops, note


# ============================================================
# AI ACTION ENGINE
# ============================================================

def action_engine(prediction, temp, rainfall, humidity, wind, user_type):

    actions = []

    # Risk based actions
    if prediction == "High":

        actions.append(
            ("🔴 URGENT", "Monitor official weather warnings and prepare for possible disruption.")
        )

        actions.append(
            ("🔴 URGENT", "Avoid unnecessary exposure to potentially unsafe outdoor conditions.")
        )

    elif prediction == "Medium":

        actions.append(
            ("🟠 IMPORTANT", "Increase monitoring of local weather conditions.")
        )

        actions.append(
            ("🟠 IMPORTANT", "Prepare for possible changes in field or outdoor activities.")
        )

    else:

        actions.append(
            ("🟢 NORMAL", "Continue routine monitoring of climate conditions.")
        )

    # Temperature intelligence
    if temp >= 35:

        actions.append(
            ("🟠 HEAT", "High temperature detected — prioritize hydration and reduce unnecessary heat exposure.")
        )

    # Rainfall intelligence
    if rainfall >= 100:

        actions.append(
            ("🟠 RAIN", "Heavy rainfall indicator — check drainage and possible water accumulation.")
        )

    elif rainfall < 20:

        actions.append(
            ("🟠 WATER", "Low rainfall detected — review irrigation and water conservation planning.")
        )

    # Wind intelligence
    if wind >= 50:

        actions.append(
            ("🟠 WIND", "High wind speed — protect vulnerable equipment, crops and temporary structures.")
        )

    # Humidity intelligence
    if humidity >= 85:

        actions.append(
            ("🟡 HUMIDITY", "High humidity — increase crop monitoring for moisture-related problems.")
        )

    # User-specific actions
    if user_type == "Farmer":

        actions.append(
            ("👨‍🌾 FARM", "Inspect crop condition and soil moisture before major field operations.")
        )

    elif user_type == "General Public":

        actions.append(
            ("👥 PUBLIC", "Follow local safety guidance and weather alerts.")
        )

    else:

        actions.append(
            ("🏛️ AUTHORITY", "Increase local monitoring and review emergency preparedness.")
        )

    return actions


# ============================================================
# RISK EXPLANATION ENGINE
# ============================================================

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


# ============================================================
# PREDICTION
# ============================================================

if st.button(
    "🚀 " + T["predict"],
    use_container_width=True
):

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


    # ========================================================
    # RISK ASSESSMENT
    # ========================================================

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

        st.metric(
            "Predicted Risk",
            prediction
        )

    with result_col3:

        st.metric(
            "Model Confidence",
            f"{confidence:.1f}%"
        )


    # ========================================================
    # KEY FACTORS
    # ========================================================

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


    # ========================================================
    # AI ACTION ENGINE
    # ========================================================

    st.markdown("---")

    st.header("🤖 " + T["action"])

    st.caption(
        "Converts detected conditions into prioritized actions."
    )

    actions = action_engine(
        prediction,
        temperature,
        rainfall,
        humidity,
        wind_speed,
        user_type
    )

    for priority, action in actions:

        if "URGENT" in priority:

            st.error(f"{priority} — {action}")

        elif "IMPORTANT" in priority or "HEAT" in priority or "RAIN" in priority or "WATER" in priority:

            st.warning(f"{priority} — {action}")

        else:

            st.info(f"{priority} — {action}")


    # ========================================================
    # SMART WATER STRESS ENGINE
    # ========================================================

    st.markdown("---")

    st.header("💧 " + T["water"])

    water_status, water_score, water_reasons, water_actions = calculate_water_stress(
        temperature,
        rainfall,
        humidity
    )

    wc1, wc2 = st.columns(2)

    with wc1:

        if "HIGH" in water_status:

            st.error("🔴 " + water_status)

        elif "MODERATE" in water_status:

            st.warning("🟠 " + water_status)

        else:

            st.success("🟢 " + water_status)

    with wc2:

        st.metric(
            "Water Stress Score",
            f"{water_score}/8"
        )

    st.subheader("Why?")

    for reason in water_reasons:

        st.write("• " + reason)

    st.subheader("💡 Water Actions")

    for action in water_actions:

        st.write("✅ " + action)


    # ========================================================
    # SEASONAL PLANTING ADVISOR
    # ========================================================

    st.markdown("---")

    st.header("🌱 " + T["planting"])

    st.metric(
        "Current Season",
        season
    )

    crops, crop_note = seasonal_crop_advisor(
        season,
        rainfall,
        temperature
    )

    st.info(crop_note)

    crop_cols = st.columns(4)

    for i, crop in enumerate(crops):

        with crop_cols[i % 4]:

            st.success(crop)


    # ========================================================
    # RISK EXPLANATION
    # ========================================================

    st.markdown("---")

    st.header("🧠 " + T["explanation"])

    explanations = explain_risk(
        prediction,
        temperature,
        rainfall,
        humidity,
        wind_speed
    )

    for reason in explanations:

        st.write("🔎 " + reason)


    # ========================================================
    # PERSONALIZED ADVISORY
    # ========================================================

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


    # ========================================================
    # CLIMATE INDICATORS
    # ========================================================

    st.markdown("---")

    st.header("📈 Climate Indicators")

    chart_data = pd.DataFrame({
        "Indicator": [
            "Temperature",
            "Rainfall",
            "Humidity",
            "Wind Speed"
        ],
        "Value": [
            temperature,
            rainfall,
            humidity,
            wind_speed
        ]
    })

    st.bar_chart(
        chart_data.set_index("Indicator")
    )


    # ========================================================
    # SYSTEM SUMMARY
    # ========================================================

    st.markdown("---")

    st.header("📋 " + T["summary"])

    st.success(
        f"For **{location}**, the system classified the current "
        f"conditions as **{prediction} risk** for a **{user_type}**."
    )

    st.write(
        f"🌦️ Season: **{season}**"
    )

    st.write(
        f"💧 Water Stress: **{water_status}**"
    )

    st.write(
        "🤖 The AI Action Engine converted the detected conditions "
        "into prioritized recommendations."
    )

    st.write(
        "🌱 The Seasonal Planting Advisor provides season-based "
        "crop categories for planning support."
    )


    # ========================================================
    # DOWNLOAD REPORT
    # ========================================================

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


# ============================================================
# FOOTER
# ============================================================

st.markdown("---")

st.caption(
    "AI-Based Climate Risk Intelligence Platform • "
    "Decision-support prototype"
)

  
