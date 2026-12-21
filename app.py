
import streamlit as st
import pandas as pd
import urllib.request
import urllib.parse
import json
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

st.set_page_config(
    page_title="Smart Farming Assistant",
    page_icon="🌱",
    layout="wide"
)

# ---------------- TRANSLATIONS ----------------

TEXT = {
    "English": {
        "title": "🌱 Smart Farming Assistant",
        "subtitle": "An intelligent farming support system",
        "language": "Choose Language",
        "menu": "Navigation",
        "dashboard": "Dashboard",
        "recommend": "Crop Recommendation",
        "soil": "Soil Analysis",
        "weather": "Weather Advice",
        "library": "Crop Library",
        "about": "About Project",
        "welcome": "Welcome to Smart Farming Assistant!",
        "welcome_text": "Use data science and machine learning to support smarter farming decisions.",
        "prediction": "Predict the Best Crop",
        "nitrogen": "Nitrogen (N)",
        "phosphorus": "Phosphorus (P)",
        "potassium": "Potassium (K)",
        "temperature": "Temperature (°C)",
        "humidity": "Humidity (%)",
        "ph": "Soil pH",
        "rainfall": "Rainfall (mm)",
        "predict": "Predict Crop",
        "result": "Recommended Crop",
        "soil_title": "Soil Health Analysis",
        "soil_text": "Enter your soil values to understand the soil condition.",
        "analyse": "Analyse Soil",
        "soil_result": "Soil Analysis Result",
        "weather_title": "Live Weather Information",
        "city": "Enter City Name",
        "get_weather": "Get Weather",
        "weather_result": "Current Weather",
        "advice": "Farming Advice",
        "library_title": "Crop Library",
        "about_title": "About This Project",
        "accuracy": "Model Accuracy",
        "crops": "Crop Types",
        "features": "Input Features",
        "educational": "Educational Project",
        "loading": "Loading machine learning model...",
        "error": "Something went wrong:",
        "good": "Soil pH is in a generally suitable range.",
        "acid": "Soil is acidic. Consider soil testing and suitable amendments.",
        "alkaline": "Soil is alkaline. Consider soil testing and suitable amendments.",
        "low": "Low nutrient value. Consider a soil test and suitable nutrient management.",
        "normal": "Nutrient value is within the demonstration range.",
        "weather_advice": "Check local forecasts before irrigation or spraying. Protect crops from extreme weather.",
        "disclaimer": "This is an educational demonstration. Always consider local agricultural guidance and soil testing."
    },
    "Hindi": {
        "title": "🌱 स्मार्ट कृषि सहायक",
        "subtitle": "एक बुद्धिमान कृषि सहायता प्रणाली",
        "language": "भाषा चुनें",
        "menu": "मुख्य मेनू",
        "dashboard": "डैशबोर्ड",
        "recommend": "फसल सुझाव",
        "soil": "मिट्टी का विश्लेषण",
        "weather": "मौसम सलाह",
        "library": "फसल पुस्तकालय",
        "about": "प्रोजेक्ट के बारे में",
        "welcome": "स्मार्ट कृषि सहायक में आपका स्वागत है!",
        "welcome_text": "बेहतर खेती के निर्णयों के लिए डेटा साइंस और मशीन लर्निंग का उपयोग करें।",
        "prediction": "सबसे अच्छी फसल का सुझाव",
        "nitrogen": "नाइट्रोजन (N)",
        "phosphorus": "फॉस्फोरस (P)",
        "potassium": "पोटैशियम (K)",
        "temperature": "तापमान (°C)",
        "humidity": "नमी (%)",
        "ph": "मिट्टी का pH",
        "rainfall": "वर्षा (mm)",
        "predict": "फसल का सुझाव दें",
        "result": "सुझाई गई फसल",
        "soil_title": "मिट्टी की स्थिति का विश्लेषण",
        "soil_text": "मिट्टी की स्थिति जानने के लिए मान दर्ज करें।",
        "analyse": "विश्लेषण करें",
        "soil_result": "मिट्टी विश्लेषण का परिणाम",
        "weather_title": "लाइव मौसम की जानकारी",
        "city": "शहर का नाम दर्ज करें",
        "get_weather": "मौसम देखें",
        "weather_result": "वर्तमान मौसम",
        "advice": "खेती की सलाह",
        "library_title": "फसल पुस्तकालय",
        "about_title": "इस प्रोजेक्ट के बारे में",
        "accuracy": "मॉडल की सटीकता",
        "crops": "फसलों के प्रकार",
        "features": "इनपुट विशेषताएँ",
        "educational": "शैक्षणिक प्रोजेक्ट",
        "loading": "मशीन लर्निंग मॉडल लोड हो रहा है...",
        "error": "कुछ समस्या हुई:",
        "good": "मिट्टी का pH सामान्य उपयुक्त सीमा में है।",
        "acid": "मिट्टी अम्लीय है। मिट्टी की जाँच और उचित सुधार पर विचार करें।",
        "alkaline": "मिट्टी क्षारीय है। मिट्टी की जाँच और उचित सुधार पर विचार करें।",
        "low": "पोषक तत्व कम हैं। मिट्टी की जाँच और उचित पोषण प्रबंधन करें।",
        "normal": "पोषक तत्व प्रदर्शन की सामान्य सीमा में हैं।",
        "weather_advice": "सिंचाई या छिड़काव से पहले स्थानीय मौसम जाँचें। खराब मौसम से फसल की रक्षा करें।",
        "disclaimer": "यह एक शैक्षणिक प्रदर्शन है। स्थानीय कृषि सलाह और मिट्टी की जाँच को प्राथमिकता दें।"
    },
    "Marathi": {
        "title": "🌱 स्मार्ट शेती सहाय्यक",
        "subtitle": "एक बुद्धिमान शेती सहाय्यक प्रणाली",
        "language": "भाषा निवडा",
        "menu": "मुख्य मेनू",
        "dashboard": "डॅशबोर्ड",
        "recommend": "पीक शिफारस",
        "soil": "मातीचे विश्लेषण",
        "weather": "हवामान सल्ला",
        "library": "पीक माहिती",
        "about": "प्रकल्पाबद्दल",
        "welcome": "स्मार्ट शेती सहाय्यकामध्ये आपले स्वागत आहे!",
        "welcome_text": "शेतीचे चांगले निर्णय घेण्यासाठी डेटा सायन्स आणि मशीन लर्निंग वापरा.",
        "prediction": "योग्य पिकाची शिफारस",
        "nitrogen": "नायट्रोजन (N)",
        "phosphorus": "फॉस्फरस (P)",
        "potassium": "पोटॅशियम (K)",
        "temperature": "तापमान (°C)",
        "humidity": "आर्द्रता (%)",
        "ph": "मातीचा pH",
        "rainfall": "पाऊस (mm)",
        "predict": "पीक सुचवा",
        "result": "शिफारस केलेले पीक",
        "soil_title": "मातीच्या आरोग्याचे विश्लेषण",
        "soil_text": "मातीची स्थिती समजण्यासाठी मूल्ये भरा.",
        "analyse": "विश्लेषण करा",
        "soil_result": "माती विश्लेषणाचा निकाल",
        "weather_title": "थेट हवामान माहिती",
        "city": "शहराचे नाव लिहा",
        "get_weather": "हवामान पाहा",
        "weather_result": "सध्याचे हवामान",
        "advice": "शेतीविषयक सल्ला",
        "library_title": "पीक माहिती",
        "about_title": "या प्रकल्पाबद्दल",
        "accuracy": "मॉडेलची अचूकता",
        "crops": "पिकांचे प्रकार",
        "features": "इनपुट वैशिष्ट्ये",
        "educational": "शैक्षणिक प्रकल्प",
        "loading": "मशीन लर्निंग मॉडेल लोड होत आहे...",
        "error": "काहीतरी समस्या आली:",
        "good": "मातीचा pH सामान्यतः योग्य मर्यादेत आहे.",
        "acid": "माती आम्लयुक्त आहे. मातीची तपासणी आणि योग्य सुधारणा करा.",
        "alkaline": "माती क्षारयुक्त आहे. मातीची तपासणी आणि योग्य सुधारणा करा.",
        "low": "पोषक घटक कमी आहेत. मातीची तपासणी आणि योग्य व्यवस्थापन करा.",
        "normal": "पोषक घटक प्रात्यक्षिकाच्या सामान्य मर्यादेत आहेत.",
        "weather_advice": "सिंचन किंवा फवारणीपूर्वी स्थानिक हवामान तपासा. खराब हवामानापासून पिकांचे संरक्षण करा.",
        "disclaimer": "हा शैक्षणिक प्रकल्प आहे. स्थानिक कृषी सल्ला आणि माती परीक्षणाला प्राधान्य द्या."
    }
}

# ---------------- LANGUAGE ----------------

st.sidebar.title("🌱 Smart Farming")

language = st.sidebar.selectbox(
    "Choose Language / भाषा / भाषा निवडा",
    ["English", "Hindi", "Marathi"]
)

def tr(key):
    return TEXT[language].get(key, TEXT["English"].get(key, key))

st.sidebar.subheader(tr("menu"))

pages = [
    tr("dashboard"),
    tr("recommend"),
    tr("soil"),
    tr("weather"),
    tr("library"),
    tr("about")
]

page = st.sidebar.radio(" ", pages)

# ---------------- MACHINE LEARNING ----------------

DATA_URL = (
    "https://raw.githubusercontent.com/"
    "PAIshanMadusha/crop-recommendation-model/"
    "main/dataset/Crop_recommendation.csv"
)

FEATURES = [
    "n", "p", "k", "temperature",
    "humidity", "ph", "rainfall"
]

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_URL)
    data.columns = data.columns.str.strip().str.lower()
    return data

@st.cache_resource
def train_model():
    data = load_data()

    X = data[FEATURES]
    y = data["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    accuracy = accuracy_score(
        y_test,
        model.predict(X_test)
    )

    return model, accuracy, sorted(y.unique())

try:
    with st.spinner(tr("loading")):
        model, accuracy, crop_names = train_model()
    model_ready = True
except Exception as e:
    model_ready = False
    st.error(f"{tr('error')} {e}")

# ---------------- DASHBOARD ----------------

st.title(tr("title"))
st.caption(tr("subtitle"))

if page == tr("dashboard"):

    st.header(tr("welcome"))
    st.write(tr("welcome_text"))

    if model_ready:
        col1, col2, col3 = st.columns(3)

        col1.metric(
            tr("accuracy"),
            f"{accuracy * 100:.1f}%"
        )

        col2.metric(
            tr("crops"),
            len(crop_names)
        )

        col3.metric(
            tr("features"),
            len(FEATURES)
        )

    st.divider()

    st.subheader("🌾 Smart Agriculture")

    st.write(
        "This application demonstrates how data science "
        "can support agriculture through crop prediction, "
        "soil information and weather awareness."
    )

    st.info(tr("disclaimer"))

# ---------------- CROP RECOMMENDATION ----------------

elif page == tr("recommend"):

    st.header(tr("prediction"))

    if model_ready:

        col1, col2 = st.columns(2)

        with col1:
            n = st.number_input(
                tr("nitrogen"), 0.0, 200.0, 50.0
            )
            p = st.number_input(
                tr("phosphorus"), 0.0, 200.0, 50.0
            )
            k = st.number_input(
                tr("potassium"), 0.0, 200.0, 50.0
            )
            temp = st.number_input(
                tr("temperature"), -10.0, 60.0, 25.0
            )

        with col2:
            humidity = st.number_input(
                tr("humidity"), 0.0, 100.0, 60.0
            )
            ph = st.number_input(
                tr("ph"), 0.0, 14.0, 6.5
            )
            rainfall = st.number_input(
                tr("rainfall"), 0.0, 500.0, 100.0
            )

        if st.button(tr("predict"), type="primary"):

            values = pd.DataFrame(
                [[n, p, k, temp, humidity, ph, rainfall]],
                columns=FEATURES
            )

            prediction = model.predict(values)[0]

            st.success(
                f"{tr('result')}: **{prediction.title()}**"
            )

            st.caption(tr("disclaimer"))

    else:
        st.warning(
            "The crop prediction model could not load. "
            "Please check your internet connection."
        )

# ---------------- SOIL ANALYSIS ----------------

elif page == tr("soil"):

    st.header(tr("soil_title"))
    st.write(tr("soil_text"))

    col1, col2 = st.columns(2)

    with col1:
        soil_ph = st.number_input(
            tr("ph"), 0.0, 14.0, 6.5
        )
        nitrogen = st.number_input(
            tr("nitrogen"), 0.0, 200.0, 50.0,
            key="soil_n"
        )

    with col2:
        phosphorus = st.number_input(
            tr("phosphorus"), 0.0, 200.0, 50.0,
            key="soil_p"
        )
        potassium = st.number_input(
            tr("potassium"), 0.0, 200.0, 50.0,
            key="soil_k"
        )

    if st.button(tr("analyse"), type="primary"):

        st.subheader(tr("soil_result"))

        if soil_ph < 6:
            st.warning(tr("acid"))
        elif soil_ph > 7.5:
            st.warning(tr("alkaline"))
        else:
            st.success(tr("good"))

        if min(nitrogen, phosphorus, potassium) < 20:
            st.warning(tr("low"))
        else:
            st.success(tr("normal"))

        st.info(
            "A laboratory soil test is needed for reliable "
            "fertilizer recommendations."
        )

# ---------------- WEATHER ADVICE ----------------

elif page == tr("weather"):

    st.header(tr("weather_title"))

    city = st.text_input(tr("city"), "Mumbai")

    if st.button(tr("get_weather"), type="primary"):

        try:
            query = urllib.parse.quote(city)

            geo_url = (
                "https://geocoding-api.open-meteo.com/v1/search"
                f"?name={query}&count=1&language=en&format=json"
            )

            with urllib.request.urlopen(
                geo_url, timeout=15
            ) as response:
                geo_data = json.loads(
                    response.read().decode()
                )

            if not geo_data.get("results"):
                st.error("City not found. Please try another city.")

            else:
                place = geo_data["results"][0]
                latitude = place["latitude"]
                longitude = place["longitude"]

                weather_url = (
                    "https://api.open-meteo.com/v1/forecast"
                    f"?latitude={latitude}"
                    f"&longitude={longitude}"
                    "&current=temperature_2m,relative_humidity_2m,"
                    "precipitation,wind_speed_10m"
                )

                with urllib.request.urlopen(
                    weather_url, timeout=15
                ) as response:
                    weather = json.loads(
                        response.read().decode()
                    )

                current = weather["current"]

                st.subheader(tr("weather_result"))

                st.write(
                    f"📍 {place['name']}, "
                    f"{place.get('country', '')}"
                )

                c1, c2 = st.columns(2)

                c1.metric(
                    "🌡️ Temperature",
                    f"{current['temperature_2m']} °C"
                )

                c2.metric(
                    "💧 Humidity",
                    f"{current['relative_humidity_2m']}%"
                )

                c3, c4 = st.columns(2)

                c3.metric(
                    "🌧️ Precipitation",
                    f"{current['precipitation']} mm"
                )

                c4.metric(
                    "💨 Wind Speed",
                    f"{current['wind_speed_10m']} km/h"
                )

                st.subheader(tr("advice"))
                st.info(tr("weather_advice"))

        except Exception as e:
            st.error(f"{tr('error')} {e}")

# ---------------- CROP LIBRARY ----------------

elif page == tr("library"):

    st.header(tr("library_title"))

    crop_info = {
        "Rice": "A cereal crop that generally needs plenty of water.",
        "Wheat": "A cereal crop commonly grown in cooler seasons.",
        "Maize": "A versatile cereal crop used for food and feed.",
        "Cotton": "A fibre crop used in the textile industry.",
        "Sugarcane": "A tall crop grown for sugar production.",
        "Chickpea": "A pulse crop and a source of plant protein.",
        "Kidney Beans": "A pulse crop also known as rajma.",
        "Pigeon Peas": "A pulse crop commonly grown in India.",
        "Mung Bean": "A pulse crop also known as green gram.",
        "Black Gram": "A pulse crop also known as urad."
    }

    for crop, description in crop_info.items():
        with st.expander(f"🌾 {crop}"):
            st.write(description)

# ---------------- ABOUT PROJECT ----------------

elif page == tr("about"):

    st.header(tr("about_title"))

    st.write(
        """
        **Smart Farming Assistant** is a school science
        exhibition project that demonstrates the use of
        data science and machine learning in agriculture.
        """
    )

    st.subheader("Project Features")

    st.write("""
    - Machine-learning crop recommendation
    - Soil health information
    - Live weather information
    - Weather-based farming awareness
    - Crop information library
    - English, Hindi and Marathi languages
    """)

    st.subheader("Technology Used")

    st.write("""
    - Python
    - Streamlit
    - Pandas
    - Scikit-learn
    - Random Forest Classifier
    - Open-Meteo Weather API
    """)

    st.info(tr("disclaimer"))

st.sidebar.divider()
st.sidebar.caption("🌱 Smart Farming Assistant | Science Exhibition")
