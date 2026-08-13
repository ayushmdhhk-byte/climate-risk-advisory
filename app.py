import streamlit as st
import pandas as pd
import joblib

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Climate Risk Advisory",
    page_icon="🌍",
    layout="wide"
)

# -----------------------------
# Load ML Model
# -----------------------------
try:
    model = joblib.load("climate_model.pkl")
except Exception:
    st.error("Climate model could not be loaded.")
    st.stop()

# -----------------------------
# Header
# -----------------------------
st.title("🌍 AI-Based Climate Risk Advisory Platform")
st.subheader("Climate-aware risk prediction and personalized advisory")

st.info(
    "AI-powered prototype that analyzes climate conditions, "
    "predicts potential risk levels and provides condition-specific advice."
)

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.header("📍 User Information")

location = st.sidebar.text_input(
    "Location",
    value="Kopargaon"
)

user_type = st.sidebar.selectbox(
    "User Type",
    [
        "Farmer",
        "General Public",
        "Local Authority"
    ]
)

st.sidebar.markdown("---")
st.sidebar.success("Prototype Ready")
st.sidebar.caption("Smart Kopargaon Hackathon")

# -----------------------------
# Climate Inputs
# -----------------------------
st.header("🌦️ Current Climate Conditions")

col1, col2 = st.columns(2)

with col1:
    temperature = st.number_input(
        "🌡️ Temperature (°C)",
        min_value=0.0,
        max_value=50.0,
        value=30.0,
        step=0.5
    )

    rainfall = st.number_input(
        "🌧️ Rainfall (mm)",
        min_value=0.0,
        max_value=300.0,
        value=50.0,
        step=1.0
    )

with col2:
    humidity = st.number_input(
        "💧 Humidity (%)",
        min_value=0.0,
        max_value=100.0,
        value=70.0,
        step=1.0
    )

    wind_speed = st.number_input(
        "💨 Wind Speed (km/h)",
        min_value=0.0,
        max_value=150.0,
        value=15.0,
        step=1.0
    )

# -----------------------------
# Prediction
# -----------------------------
if st.button("🔍 Predict Climate Risk", use_container_width=True):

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

    # -------------------------
    # Risk Assessment
    # -------------------------
    st.markdown("---")
    st.header("⚠️ Climate Risk Assessment")

    result_col1, result_col2 = st.columns(2)

    with result_col1:

        if prediction == "High":
            st.error("🔴 HIGH RISK")
            st.write(
                f"Potential climate-related risk detected for {location}."
            )

        elif prediction == "Medium":
            st.warning("🟠 MEDIUM RISK")
            st.write(
                f"Moderate climate-related risk detected for {location}."
            )

        else:
            st.success("🟢 LOW RISK")
            st.write(
                f"Current conditions indicate relatively low risk for {location}."
            )

    with result_col2:

        st.metric(
            "Predicted Risk",
            prediction
        )

        st.metric(
            "Prediction Confidence",
            f"{confidence:.1f}%"
        )

    # -------------------------
    # Risk Factors
    # -------------------------
    st.markdown("---")
    st.header("🔎 Key Climate Factors")

    factor1, factor2, factor3, factor4 = st.columns(4)

    with factor1:
        st.metric("🌡️ Temperature", f"{temperature} °C")

    with factor2:
        st.metric("🌧️ Rainfall", f"{rainfall} mm")

    with factor3:
        st.metric("💧 Humidity", f"{humidity}%")

    with factor4:
        st.metric("💨 Wind Speed", f"{wind_speed} km/h")

    # -------------------------
    # Personalized Advisory
    # -------------------------
    st.markdown("---")
    st.header("💡 Personalized Advisory")

    if user_type == "Farmer":

        if prediction == "High":
            advice = [
                "Avoid unnecessary field operations.",
                "Check drainage and possible waterlogging.",
                "Protect harvested crops and farm equipment.",
                "Monitor official weather alerts."
            ]

        elif prediction == "Medium":
            advice = [
                "Monitor rainfall and soil moisture.",
                "Check crop drainage conditions.",
                "Keep essential farm equipment protected.",
                "Stay updated with local forecasts."
            ]

        else:
            advice = [
                "Normal farming activities can continue.",
                "Maintain regular crop monitoring.",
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

    # -------------------------
    # Climate Indicators
    # -------------------------
    st.markdown("---")
    st.header("📊 Climate Indicators")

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

    # -------------------------
    # System Summary
    # -------------------------
    st.markdown("---")
    st.header("🧠 AI Advisory Summary")

    st.write(
        f"For **{location}**, the system classified the current "
        f"conditions as **{prediction} risk** for a **{user_type}**."
    )

    st.write(
        "The advisory is generated from the climate indicators "
        "entered by the user and the trained machine-learning model."
    )

    # -----------------------------
    # Disclaimer
    # -----------------------------
    st.caption(
        "⚠️ Hackathon prototype using sample climate data. "
        "Real-world deployment should use verified real-time "
        "weather data and locally validated risk models."
    )