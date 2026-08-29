import streamlit as st
import pandas as pd
import joblib
import requests

st.set_page_config(
    page_title="Climate Risk Advisory",
    page_icon="🌍",
    layout="wide"
)

try:
    model = joblib.load("climate_model.pkl")
except Exception:
    st.error("Climate model could not be loaded.")
    st.stop()

translations = {
    "English": {
        "title": "🌍 AI-Based Climate Risk Advisory Platform",
        "subtitle": "Climate-aware risk prediction and personalized advisory",
        "info": "Predicts potential climate risk based on temperature and location.",
        "user_info": "👤 User Information",
        "language": "🌐 Language",
        "location": "📍 Location",
        "user_type": "👥 User Type",
        "climate": "🌡️ Current Climate Conditions",
        "temperature": "Temperature (°C)",
        "predict": "🔍 Predict Climate Risk",
        "assessment": "🌍 Climate Risk Assessment",
        "high": "🔴 HIGH RISK",
        "medium": "🟡 MEDIUM RISK",
        "low": "🟢 LOW RISK",
        "predicted": "Predicted Risk",
        "confidence": "Prediction Confidence",
        "factor": "🌡️ Temperature",
        "advisory": "💡 Personalized Advisory",
        "indicator": "📊 Climate Indicator",
        "summary": "🤖 AI Advisory Summary",
        "farmer": "Farmer",
        "public": "General Public",
        "authority": "Local Authority",
        "high_msg": "Potential climate-related risk detected for",
        "medium_msg": "Moderate climate-related risk detected for",
        "low_msg": "Current conditions indicate relatively low risk for",
        "generated": "The advisory is generated using the current temperature and selected location."
    },

    "Hindi": {
        "title": "🌍 AI-आधारित जलवायु जोखिम सलाह मंच",
        "subtitle": "तापमान और स्थान के आधार पर जलवायु जोखिम का अनुमान और व्यक्तिगत सलाह",
        "info": "तापमान और स्थान के आधार पर संभावित जलवायु जोखिम का अनुमान लगाया जाता है।",
        "user_info": "👤 उपयोगकर्ता जानकारी",
        "language": "🌐 भाषा",
        "location": "📍 स्थान",
        "user_type": "👥 उपयोगकर्ता प्रकार",
        "climate": "🌡️ वर्तमान जलवायु स्थिति",
        "temperature": "तापमान (°C)",
        "predict": "🔍 जलवायु जोखिम का अनुमान लगाएं",
        "assessment": "🌍 जलवायु जोखिम मूल्यांकन",
        "high": "🔴 उच्च जोखिम",
        "medium": "🟡 मध्यम जोखिम",
        "low": "🟢 कम जोखिम",
        "predicted": "अनुमानित जोखिम",
        "confidence": "अनुमान की विश्वसनीयता",
        "factor": "🌡️ तापमान",
        "advisory": "💡 व्यक्तिगत सलाह",
        "indicator": "📊 जलवायु संकेतक",
        "summary": "🤖 AI सलाह सारांश",
        "farmer": "किसान",
        "public": "आम नागरिक",
        "authority": "स्थानीय प्रशासन",
        "high_msg": "के लिए संभावित जलवायु जोखिम पाया गया:",
        "medium_msg": "के लिए मध्यम जलवायु जोखिम पाया गया:",
        "low_msg": "के लिए वर्तमान स्थिति में अपेक्षाकृत कम जोखिम है:",
        "generated": "यह सलाह वर्तमान तापमान और चुने गए स्थान के आधार पर तैयार की गई है।"
    },

    "Marathi": {
        "title": "🌍 AI-आधारित हवामान जोखीम सल्ला मंच",
        "subtitle": "तापमान आणि ठिकाणाच्या आधारावर हवामान जोखीम अंदाज आणि वैयक्तिक सल्ला",
        "info": "तापमान आणि ठिकाणाच्या आधारावर संभाव्य हवामान जोखमीचा अंदाज लावला जातो.",
        "user_info": "👤 वापरकर्ता माहिती",
        "language": "🌐 भाषा",
        "location": "📍 ठिकाण",
        "user_type": "👥 वापरकर्ता प्रकार",
        "climate": "🌡️ सध्याची हवामान परिस्थिती",
        "temperature": "तापमान (°C)",
        "predict": "🔍 हवामान जोखीम अंदाज",
        "assessment": "🌍 हवामान जोखीम मूल्यांकन",
        "high": "🔴 उच्च जोखीम",
        "medium": "🟡 मध्यम जोखीम",
        "low": "🟢 कमी जोखीम",
        "predicted": "अंदाजित जोखीम",
        "confidence": "अंदाजाची विश्वासार्हता",
        "factor": "🌡️ तापमान",
        "advisory": "💡 वैयक्तिक सल्ला",
        "indicator": "📊 हवामान निर्देशक",
        "summary": "🤖 AI सल्ला सारांश",
        "farmer": "शेतकरी",
        "public": "सामान्य नागरिक",
        "authority": "स्थानिक प्रशासन",
        "high_msg": "या ठिकाणी संभाव्य हवामान जोखीम आढळली:",
        "medium_msg": "या ठिकाणी मध्यम हवामान जोखीम आढळली:",
        "low_msg": "या ठिकाणी सध्याची परिस्थिती तुलनेने कमी जोखीम दर्शवते:",
        "generated": "हा सल्ला सध्याचे तापमान आणि निवडलेल्या ठिकाणाच्या आधारावर तयार केला आहे."
    }
}

st.sidebar.header("🌐 Language / भाषा")

language = st.sidebar.selectbox(
    "Select Language",
    ["English", "Hindi", "Marathi"]
)

t = translations[language]

st.sidebar.header(t["user_info"])

location = st.sidebar.text_input(
    t["location"],
    value="Kopargaon"
)

if language == "English":
    user_options = ["Farmer", "General Public", "Local Authority"]
elif language == "Hindi":
    user_options = ["किसान", "आम नागरिक", "स्थानीय प्रशासन"]
else:
    user_options = ["शेतकरी", "सामान्य नागरिक", "स्थानिक प्रशासन"]

user_type = st.sidebar.selectbox(
    t["user_type"],
    user_options
)

st.title(t["title"])
st.subheader(t["subtitle"])
st.info(t["info"])

st.header(t["climate"])

if st.button("🌤️ Get Current Temperature"):

    try:
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_params = {
            "name": location,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        geo_response = requests.get(
            geo_url,
            params=geo_params,
            timeout=10
        )

        geo_data = geo_response.json()

        if "results" not in geo_data:
            st.error("Location not found.")
            st.stop()

        latitude = geo_data["results"][0]["latitude"]
        longitude = geo_data["results"][0]["longitude"]

        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m"
        }

        weather_response = requests.get(
            weather_url,
            params=weather_params,
            timeout=10
        )

        weather_data = weather_response.json()

        temperature = weather_data["current"]["temperature_2m"]

        st.success(
            f"🌡️ {t['temperature']}: {temperature} °C"
        )

        input_data = pd.DataFrame({
            "temperature": [temperature],
            "location": [location]
        })

        try:
            prediction = model.predict(input_data)[0]
            probabilities = model.predict_proba(input_data)[0]
            confidence = max(probabilities) * 100

        except Exception as e:
            st.error(f"Prediction error: {e}")
            st.stop()

        st.markdown("---")
        st.header(t["assessment"])

        col1, col2 = st.columns(2)

        with col1:
            if prediction == "High":
                st.error(t["high"])
                st.write(f"{t['high_msg']} {location}")

            elif prediction == "Medium":
                st.warning(t["medium"])
                st.write(f"{t['medium_msg']} {location}")

            else:
                st.success(t["low"])
                st.write(f"{t['low_msg']} {location}")

        with col2:
            if language == "Hindi":
                risk_text = {
                    "High": "उच्च",
                    "Medium": "मध्यम",
                    "Low": "कम"
                }.get(prediction, prediction)

            elif language == "Marathi":
                risk_text = {
                    "High": "उच्च",
                    "Medium": "मध्यम",
                    "Low": "कमी"
                }.get(prediction, prediction)

            else:
                risk_text = prediction

            st.metric(t["predicted"], risk_text)
            st.metric(t["confidence"], f"{confidence:.1f}%")

        st.markdown("---")
        st.header(t["factor"])

        st.metric(
            t["temperature"],
            f"{temperature} °C"
        )

        st.markdown("---")
        st.header(t["advisory"])

        if language == "English":

            if user_type == "Farmer":
                if prediction == "High":
                    advice = [
                        "Avoid unnecessary field operations.",
                        "Monitor crops for heat-related stress.",
                        "Provide adequate irrigation when required.",
                        "Protect harvested crops and farm equipment.",
                        "Monitor official weather alerts."
                    ]
                elif prediction == "Medium":
                    advice = [
                        "Monitor crop conditions regularly.",
                        "Check for signs of heat stress.",
                        "Maintain appropriate irrigation.",
                        "Stay updated with local weather forecasts."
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
                        "Avoid unnecessary outdoor activities.",
                        "Stay hydrated.",
                        "Avoid prolonged exposure to extreme heat.",
                        "Follow official weather warnings."
                    ]
                elif prediction == "Medium":
                    advice = [
                        "Monitor local weather updates.",
                        "Take precautions during outdoor activities.",
                        "Stay hydrated.",
                        "Avoid prolonged exposure to high temperatures."
                    ]
                else:
                    advice = [
                        "Normal activities can continue.",
                        "Continue monitoring local weather updates."
                    ]

            else:
                if prediction == "High":
                    advice = [
                        "Increase local climate monitoring.",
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

        elif language == "Hindi":

            if user_type == "किसान":
                if prediction == "High":
                    advice = [
                        "अनावश्यक खेत के कार्यों से बचें।",
                        "फसल में गर्मी से होने वाले तनाव की जांच करें।",
                        "आवश्यकतानुसार सिंचाई करें।",
                        "फसल और कृषि उपकरणों की सुरक्षा करें।",
                        "मौसम चेतावनियों पर नजर रखें।"
                    ]
                elif prediction == "Medium":
                    advice = [
                        "फसल की नियमित निगरानी करें।",
                        "गर्मी से होने वाले तनाव के संकेत देखें।",
                        "उचित सिंचाई बनाए रखें।",
                        "स्थानीय मौसम पूर्वानुमान देखते रहें।"
                    ]
                else:
                    advice = [
                        "सामान्य कृषि गतिविधियां जारी रखी जा सकती हैं।",
                        "फसल की नियमित निगरानी करते रहें।",
                        "मौसम की स्थिति पर नजर रखें।"
                    ]

            elif user_type == "आम नागरिक":
                if prediction == "High":
                    advice = [
                        "अनावश्यक बाहरी गतिविधियों से बचें।",
                        "पर्याप्त पानी पिएं।",
                        "अत्यधिक गर्मी में लंबे समय तक बाहर न रहें।",
                        "आधिकारिक मौसम चेतावनियों का पालन करें।"
                    ]
                elif prediction == "Medium":
                    advice = [
                        "स्थानीय मौसम अपडेट देखते रहें।",
                        "बाहर जाते समय सावधानी बरतें।",
                        "पर्याप्त पानी पिएं।",
                        "अधिक तापमान में लंबे समय तक रहने से बचें।"
                    ]
                else:
                    advice = [
                        "सामान्य गतिविधियां जारी रखी जा सकती हैं।",
                        "स्थानीय मौसम अपडेट देखते रहें।"
                    ]

            else:
                if prediction == "High":
                    advice = [
                        "स्थानीय जलवायु निगरानी बढ़ाएं।",
                        "आपातकालीन संसाधनों को तैयार रखें।",
                        "आवश्यकता पड़ने पर सार्वजनिक सुरक्षा सूचना जारी करें।",
                        "संबंधित विभागों के साथ समन्वय करें।"
                    ]
                elif prediction == "Medium":
                    advice = [
                        "निगरानी की आवृत्ति बढ़ाएं।",
                        "स्थानीय तैयारी उपायों की समीक्षा करें।",
                        "आपातकालीन संसाधन तैयार रखें।"
                    ]
                else:
                    advice = [
                        "नियमित निगरानी जारी रखें।",
                        "सामान्य तैयारी बनाए रखें।"
                    ]

        else:

            if user_type == "शेतकरी":
                if prediction == "High":
                    advice = [
                        "अनावश्यक शेतातील कामे टाळा.",
                        "पिकांमध्ये उष्णतेमुळे होणाऱ्या तणावाची तपासणी करा.",
                        "गरजेनुसार योग्य सिंचन करा.",
                        "पिके आणि शेतीची उपकरणे सुरक्षित ठेवा.",
                        "हवामानाच्या अधिकृत इशाऱ्यांवर लक्ष ठेवा."
                    ]
                elif prediction == "Medium":
                    advice = [
                        "पिकांच्या स्थितीचे नियमित निरीक्षण करा.",
                        "उष्णतेमुळे होणाऱ्या तणावाची लक्षणे तपासा.",
                        "योग्य सिंचनाची व्यवस्था ठेवा.",
                        "स्थानिक हवामान अंदाज पाहत रहा."
                    ]
                else:
                    advice = [
                        "सामान्य शेतीची कामे सुरू ठेवता येतील.",
                        "पिकांचे नियमित निरीक्षण करत रहा.",
                        "हवामानाच्या परिस्थितीवर लक्ष ठेवा."
                    ]

            elif user_type == "सामान्य नागरिक":
                if prediction == "High":
                    advice = [
                        "अनावश्यक बाहेरील कामे टाळा.",
                        "पुरेसे पाणी प्या.",
                        "जास्त उष्णतेमध्ये दीर्घकाळ राहणे टाळा.",
                        "अधिकृत हवामान इशाऱ्यांचे पालन करा."
                    ]
                elif prediction == "Medium":
                    advice = [
                        "स्थानिक हवामान अपडेट पाहत रहा.",
                        "बाहेर जाताना काळजी घ्या.",
                        "पुरेसे पाणी प्या.",
                        "जास्त तापमानात दीर्घकाळ राहणे टाळा."
                    ]
                else:
                    advice = [
                        "सामान्य कामे सुरू ठेवता येतील.",
                        "स्थानिक हवामान अपडेट पाहत रहा."
                    ]

            else:
                if prediction == "High":
                    advice = [
                        "स्थानिक हवामान निरीक्षण वाढवा.",
                        "आपत्कालीन प्रतिसादासाठी संसाधने तयार ठेवा.",
                        "गरज असल्यास सार्वजनिक सुरक्षा सूचना जारी करा.",
                        "संबंधित विभागांशी समन्वय साधा."
                    ]
                elif prediction == "Medium":
                    advice = [
                        "निरीक्षणाची वारंवारता वाढवा.",
                        "स्थानिक तयारीच्या उपायांचा आढावा घ्या.",
                        "आपत्कालीन संसाधने तयार ठेवा."
                    ]
                else:
                    advice = [
                        "नियमित निरीक्षण सुरू ठेवा.",
                        "सामान्य तयारी कायम ठेवा."
                    ]

        for item in advice:
            st.write("✅ " + item)

        st.markdown("---")
        st.header(t["indicator"])

        chart_data = pd.DataFrame({
            "Indicator": ["Temperature"],
            "Value": [temperature]
        })

        st.bar_chart(
            chart_data.set_index("Indicator")
        )

        st.markdown("---")
        st.header(t["summary"])

        if language == "English":
            st.write(
                f"For **{location}**, the system classified the "
                f"current conditions as **{prediction} risk** "
                f"for a **{user_type}**."
            )

        elif language == "Hindi":
            st.write(
                f"**{location}** के लिए वर्तमान स्थिति को "
                f"**{risk_text} जोखिम** के रूप में वर्गीकृत किया गया है। "
                f"उपयोगकर्ता प्रकार: **{user_type}**।"
            )

        else:
            st.write(
                f"**{location}** साठी सध्याची परिस्थिती "
                f"**{risk_text} जोखीम** म्हणून वर्गीकृत केली आहे. "
                f"वापरकर्ता प्रकार: **{user_type}**."
            )

        st.write(t["generated"])

    except Exception as e:
        st.error(f"Unable to get weather data: {e}")

  
