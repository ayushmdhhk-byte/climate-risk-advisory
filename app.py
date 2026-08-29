import streamlit as st
import pandas as pd
import joblib
import requests

st.set_page_config(
    page_title="Climate Risk Advisory",
    page_icon="🌍",
    layout="centered"
)

try:
    model = joblib.load("climate_model.pkl")
except Exception:
    st.error("Model could not be loaded.")
    st.stop()

text = {
    "English": {
        "title": "🌍 Climate Risk Advisory",
        "subtitle": "AI-based climate risk prediction",
        "language": "Language",
        "location": "Location",
        "button": "🔍 Check Climate Risk",
        "temp": "Current Temperature",
        "risk": "Climate Risk",
        "confidence": "Confidence",
        "high": "🔴 HIGH RISK",
        "medium": "🟡 MEDIUM RISK",
        "low": "🟢 LOW RISK",
        "error": "Location not found."
    },

    "Hindi": {
        "title": "🌍 जलवायु जोखिम सलाह",
        "subtitle": "AI आधारित जलवायु जोखिम पूर्वानुमान",
        "language": "भाषा",
        "location": "स्थान",
        "button": "🔍 जलवायु जोखिम जांचें",
        "temp": "वर्तमान तापमान",
        "risk": "जलवायु जोखिम",
        "confidence": "विश्वसनीयता",
        "high": "🔴 उच्च जोखिम",
        "medium": "🟡 मध्यम जोखिम",
        "low": "🟢 कम जोखिम",
        "error": "स्थान नहीं मिला।"
    },

    "Marathi": {
        "title": "🌍 हवामान जोखीम सल्ला",
        "subtitle": "AI आधारित हवामान जोखीम अंदाज",
        "language": "भाषा",
        "location": "ठिकाण",
        "button": "🔍 हवामान जोखीम तपासा",
        "temp": "सध्याचे तापमान",
        "risk": "हवामान जोखीम",
        "confidence": "विश्वासार्हता",
        "high": "🔴 उच्च जोखीम",
        "medium": "🟡 मध्यम जोखीम",
        "low": "🟢 कमी जोखीम",
        "error": "ठिकाण सापडले नाही."
    }
}

st.sidebar.header("🌐 Language")

language = st.sidebar.selectbox(
    "Select Language",
    ["English", "Hindi", "Marathi"]
)

t = text[language]

st.title(t["title"])
st.write(t["subtitle"])

location = st.text_input(
    t["location"],
    "Kopargaon"
)

if st.button(t["button"], use_container_width=True):

    try:
        geo = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={
                "name": location,
                "count": 1,
                "language": "en",
                "format": "json"
            },
            timeout=10
        ).json()

        if "results" not in geo:
            st.error(t["error"])
            st.stop()

        latitude = geo["results"][0]["latitude"]
        longitude = geo["results"][0]["longitude"]

        weather = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m"
            },
            timeout=10
        ).json()

        temperature = weather["current"]["temperature_2m"]

        st.metric(
            t["temp"],
            f"{temperature} °C"
        )

        data = pd.DataFrame({
            "temperature": [temperature],
            "location": [location]
        })

        prediction = model.predict(data)[0]
        probability = max(model.predict_proba(data)[0]) * 100

        if prediction == "High":
            risk = t["high"]
        elif prediction == "Medium":
            risk = t["medium"]
        else:
            risk = t["low"]

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(t["risk"], risk)

        with col2:
            st.metric(
                t["confidence"],
                f"{probability:.1f}%"
            )

    except Exception as e:
        st.error(f"Error: {e}")

  
