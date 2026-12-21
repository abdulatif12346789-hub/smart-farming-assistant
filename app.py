
import streamlit as st
import pandas as pd
import requests
import io
import textwrap
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

st.set_page_config(
    page_title="Smart Farming Assistant",
    page_icon="🌱",
    layout="wide"
)

# ---------------- LANGUAGE ----------------

LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Marathi": "mr"
}

TRANSLATIONS = {
    "en": {
        "title": "🌱 Smart Farming Assistant",
        "dashboard": "Dashboard",
        "recommend": "Crop Recommendation",
        "soil": "Soil Analysis",
        "weather": "Weather Advice",
        "library": "Crop Library",
        "about": "About Project",
        "welcome": "Welcome to Smart Farming Assistant!",
        "welcome_text": "Use data-driven information to make smarter farming decisions.",
        "recommend_title": "🌾 Crop Recommendation",
        "soil_title": "🌍 Soil Analysis",
        "weather_title": "🌦️ Weather Advice",
        "library_title": "📚 Crop Library",
        "about_title": "ℹ️ About Project",
        "nitrogen": "Nitrogen (N)",
        "phosphorus": "Phosphorus (P)",
        "potassium": "Potassium (K)",
        "temperature": "Temperature (°C)",
        "humidity": "Humidity (%)",
        "ph": "Soil pH",
        "rainfall": "Rainfall (mm)",
        "predict": "Recommend Crop",
        "result": "Recommended Crop",
        "city": "Enter city name",
        "get_weather": "Get Weather Advice",
        "download": "📄 Download PDF Report",
        "language": "Choose Language",
        "soil_result": "Soil Analysis Result",
        "good": "Your soil pH is in a generally suitable range.",
        "acidic": "Your soil is acidic. Consider getting a soil test and expert advice.",
        "alkaline": "Your soil is alkaline. Consider getting a soil test and expert advice.",
        "weather_result": "Weather Information",
        "error": "Something went wrong. Please try again.",
        "enter_values": "Enter the values below and click Recommend Crop.",
        "report": "Smart Farming Assistant Report",
        "no_report": "Generate a recommendation or weather report first.",
        "crop_info": "Crop information",
        "footer": "Smart Farming Assistant - Science Exhibition Project"
    },
    "hi": {
        "title": "🌱 स्मार्ट फार्मिंग असिस्टेंट",
        "dashboard": "डैशबोर्ड",
        "recommend": "फसल सुझाव",
        "soil": "मिट्टी का विश्लेषण",
        "weather": "मौसम की सलाह",
        "library": "फसल पुस्तकालय",
        "about": "प्रोजेक्ट के बारे में",
        "welcome": "स्मार्ट फार्मिंग असिस्टेंट में आपका स्वागत है!",
        "welcome_text": "बेहतर खेती के निर्णय लेने के लिए डेटा का उपयोग करें।",
        "recommend_title": "🌾 फसल सुझाव",
        "soil_title": "🌍 मिट्टी का विश्लेषण",
        "weather_title": "🌦️ मौसम की सलाह",
        "library_title": "📚 फसल पुस्तकालय",
        "about_title": "ℹ️ प्रोजेक्ट के बारे में",
        "nitrogen": "नाइट्रोजन (N)",
        "phosphorus": "फॉस्फोरस (P)",
        "potassium": "पोटैशियम (K)",
        "temperature": "तापमान (°C)",
        "humidity": "नमी (%)",
        "ph": "मिट्टी का pH",
        "rainfall": "वर्षा (mm)",
        "predict": "फसल सुझाएँ",
        "result": "सुझाई गई फसल",
        "city": "शहर का नाम लिखें",
        "get_weather": "मौसम की सलाह प्राप्त करें",
        "download": "📄 PDF रिपोर्ट डाउनलोड करें",
        "language": "भाषा चुनें",
        "soil_result": "मिट्टी का विश्लेषण परिणाम",
        "good": "मिट्टी का pH सामान्य रूप से उपयुक्त है।",
        "acidic": "मिट्टी अम्लीय है। मिट्टी की जाँच और विशेषज्ञ की सलाह लें।",
        "alkaline": "मिट्टी क्षारीय है। मिट्टी की जाँच और विशेषज्ञ की सलाह लें।",
        "weather_result": "मौसम की जानकारी",
        "error": "कुछ समस्या हुई। कृपया फिर से प्रयास करें।",
        "enter_values": "नीचे जानकारी भरें और फसल सुझाव पर क्लिक करें।",
        "report": "स्मार्ट फार्मिंग असिस्टेंट रिपोर्ट",
        "no_report": "पहले फसल सुझाव या मौसम रिपोर्ट तैयार करें।",
        "crop_info": "फसल की जानकारी",
        "footer": "स्मार्ट फार्मिंग असिस्टेंट - विज्ञान प्रदर्शनी प्रोजेक्ट"
    },
    "mr": {
        "title": "🌱 स्मार्ट फार्मिंग असिस्टंट",
        "dashboard": "डॅशबोर्ड",
        "recommend": "पीक शिफारस",
        "soil": "मातीचे विश्लेषण",
        "weather": "हवामान सल्ला",
        "library": "पीक माहिती",
        "about": "प्रकल्पाबद्दल",
        "welcome": "स्मार्ट फार्मिंग असिस्टंटमध्ये स्वागत आहे!",
        "welcome_text": "शेतीचे चांगले निर्णय घेण्यासाठी माहितीचा वापर करा.",
        "recommend_title": "🌾 पीक शिफारस",
        "soil_title": "🌍 मातीचे विश्लेषण",
        "weather_title": "🌦️ हवामान सल्ला",
        "library_title": "📚 पीक माहिती",
        "about_title": "ℹ️ प्रकल्पाबद्दल",
        "nitrogen": "नायट्रोजन (N)",
        "phosphorus": "फॉस्फरस (P)",
        "potassium": "पोटॅशियम (K)",
        "temperature": "तापमान (°C)",
        "humidity": "आर्द्रता (%)",
        "ph": "मातीचा pH",
        "rainfall": "पाऊस (mm)",
        "predict": "पीक सुचवा",
        "result": "शिफारस केलेले पीक",
        "city": "शहराचे नाव लिहा",
        "get_weather": "हवामान सल्ला मिळवा",
        "download": "📄 PDF अहवाल डाउनलोड करा",
        "language": "भाषा निवडा",
        "soil_result": "माती विश्लेषणाचा निकाल",
        "good": "मातीचा pH सामान्यतः योग्य आहे.",
        "acidic": "माती आम्लयुक्त आहे. मातीची तपासणी आणि तज्ज्ञांचा सल्ला घ्या.",
        "alkaline": "माती अल्कधर्मी आहे. मातीची तपासणी आणि तज्ज्ञांचा सल्ला घ्या.",
        "weather_result": "हवामानाची माहिती",
        "error": "काहीतरी चूक झाली. पुन्हा प्रयत्न करा.",
        "enter_values": "खाली माहिती भरा आणि पीक सुचवा वर क्लिक करा.",
        "report": "स्मार्ट फार्मिंग असिस्टंट अहवाल",
        "no_report": "आधी पीक शिफारस किंवा हवामान अहवाल तयार करा.",
        "crop_info": "पिकाची माहिती",
        "footer": "स्मार्ट फार्मिंग असिस्टंट - विज्ञान प्रदर्शन प्रकल्प"
    }
}

if "language" not in st.session_state:
    st.session_state.language = "English"

def tr(key):
    lang = LANGUAGES[st.session_state.language]
    return TRANSLATIONS[lang].get(key, TRANSLATIONS["en"].get(key, key))

# ---------------- DATA AND MODEL ----------------

DATA_URL = (
    "https://raw.githubusercontent.com/"
    "PAIshanMadusha/crop-recommendation-model/main/"
    "dataset/Crop_recommendation.csv"
)

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_URL)
    data.columns = data.columns.str.strip().str.lower()
    return data

@st.cache_resource
def train_model():
    data = load_data()
    features = [
        "n", "p", "k", "temperature",
        "humidity", "ph", "rainfall"
    ]

    X = data[features]
    y = data["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)
    accuracy = model.score(X_test, y_test)

    return model, accuracy

# ---------------- SESSION REPORT ----------------

if "report_lines" not in st.session_state:
    st.session_state.report_lines = []

def add_report(message):
    st.session_state.report_lines.append(str(message))

def create_pdf(lines):
    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    y = height - 55
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(45, y, "Smart Farming Assistant Report")
    y -= 35

    pdf.setFont("Helvetica", 10)

    for line in lines:
        wrapped = textwrap.wrap(str(line), width=90)

        for part in wrapped:
            if y < 55:
                pdf.showPage()
                pdf.setFont("Helvetica", 10)
                y = height - 55

            safe_text = part.encode(
                "latin-1", "replace"
            ).decode("latin-1")

            pdf.drawString(45, y, safe_text)
            y -= 17

    pdf.save()
    buffer.seek(0)
    return buffer

# ---------------- SIDEBAR ----------------

st.sidebar.title("🌱 Smart Farming")

st.sidebar.selectbox(
    tr("language"),
    list(LANGUAGES.keys()),
    key="language"
)

pages = [
    tr("dashboard"),
    tr("recommend"),
    tr("soil"),
    tr("weather"),
    tr("library"),
    tr("about")
]

page = st.sidebar.radio("Navigation", pages)

st.sidebar.divider()

if st.sidebar.button(tr("download"), use_container_width=True):
    if st.session_state.report_lines:
        pdf_file = create_pdf(st.session_state.report_lines)
        st.sidebar.download_button(
            "⬇️ Download your PDF",
            data=pdf_file,
            file_name="Smart_Farming_Report.pdf",
            mime="application/pdf",
            use_container_width=True
        )
    else:
        st.sidebar.info(tr("no_report"))

# ---------------- DASHBOARD ----------------

if page == tr("dashboard"):
    st.title(tr("title"))
    st.subheader(tr("welcome"))
    st.write(tr("welcome_text"))

    st.markdown("---")
    st.subheader("🌿 Project Features")

    col1, col2, col3 = st.columns(3)
    col1.metric("Main Sections", "6")
    col2.metric("ML Algorithm", "Random Forest")
    col3.metric("Languages", "3")

    st.info(
        "This application uses soil and weather information "
        "to provide crop recommendations."
    )

    try:
        model, accuracy = train_model()
        st.success(
            f"Machine Learning Model Accuracy: {accuracy * 100:.2f}%"
        )
    except Exception as e:
        st.error(f"Model loading error: {e}")

# ---------------- CROP RECOMMENDATION ----------------

elif page == tr("recommend"):
    st.title(tr("recommend_title"))
    st.write(tr("enter_values"))

    col1, col2 = st.columns(2)

    with col1:
        n = st.number_input(tr("nitrogen"), 0.0, 200.0, 50.0)
        p = st.number_input(tr("phosphorus"), 0.0, 200.0, 50.0)
        k = st.number_input(tr("potassium"), 0.0, 250.0, 50.0)
        temperature = st.number_input(
            tr("temperature"), -10.0, 60.0, 25.0
        )

    with col2:
        humidity = st.number_input(
            tr("humidity"), 0.0, 100.0, 70.0
        )
        ph = st.number_input(tr("ph"), 0.0, 14.0, 6.5)
        rainfall = st.number_input(
            tr("rainfall"), 0.0, 500.0, 100.0
        )

    if st.button(tr("predict"), type="primary"):
        try:
            model, accuracy = train_model()

            values = pd.DataFrame(
                [[n, p, k, temperature, humidity, ph, rainfall]],
                columns=[
                    "n", "p", "k", "temperature",
                    "humidity", "ph", "rainfall"
                ]
            )

            prediction = model.predict(values)[0]

            st.success(f"{tr('result')}: **{prediction.title()}**")

            add_report("Crop Recommendation")
            add_report(f"Recommended crop: {prediction.title()}")
            add_report(
                f"N={n}, P={p}, K={k}, Temperature={temperature}, "
                f"Humidity={humidity}, pH={ph}, Rainfall={rainfall}"
            )

        except Exception as e:
            st.error(f"{tr('error')} {e}")

# ---------------- SOIL ANALYSIS ----------------

elif page == tr("soil"):
    st.title(tr("soil_title"))

    soil_ph = st.slider(
        tr("ph"), 0.0, 14.0, 6.5, 0.1
    )

    if st.button("Analyze Soil", type="primary"):
        st.subheader(tr("soil_result"))

        if soil_ph < 6.0:
            result = tr("acidic")
            st.warning(result)
        elif soil_ph > 7.5:
            result = tr("alkaline")
            st.warning(result)
        else:
            result = tr("good")
            st.success(result)

        add_report("Soil Analysis")
        add_report(f"Soil pH: {soil_ph}")
        add_report(result)

    st.caption(
        "Note: pH alone cannot determine overall soil health. "
        "A proper soil test is recommended."
    )

# ---------------- WEATHER ADVICE ----------------

elif page == tr("weather"):
    st.title(tr("weather_title"))

    city = st.text_input(tr("city"))

    if st.button(tr("get_weather"), type="primary"):
        if city.strip():
            try:
                geo_url = "https://geocoding-api.open-meteo.com/v1/search"
                geo_response = requests.get(
                    geo_url,
                    params={
                        "name": city,
                        "count": 1,
                        "language": "en",
                        "format": "json"
                    },
                    timeout=15
                )
                geo_response.raise_for_status()
                geo_data = geo_response.json()

                if geo_data.get("results"):
                    place = geo_data["results"][0]
                    latitude = place["latitude"]
                    longitude = place["longitude"]

                    weather_url = (
                        "https://api.open-meteo.com/v1/forecast"
                    )

                    weather_response = requests.get(
                        weather_url,
                        params={
                            "latitude": latitude,
                            "longitude": longitude,
                            "current": (
                                "temperature_2m,"
                                "relative_humidity_2m,"
                                "precipitation,"
                                "wind_speed_10m"
                            )
                        },
                        timeout=15
                    )
                    weather_response.raise_for_status()

                    current = weather_response.json()["current"]

                    st.subheader(tr("weather_result"))
                    st.write(f"📍 Location: {place['name']}")
                    st.write(
                        f"🌡️ Temperature: "
                        f"{current['temperature_2m']} °C"
                    )
                    st.write(
                        f"💧 Humidity: "
                        f"{current['relative_humidity_2m']}%"
                    )
                    st.write(
                        f"🌧️ Precipitation: "
                        f"{current['precipitation']} mm"
                    )
                    st.write(
                        f"💨 Wind speed: "
                        f"{current['wind_speed_10m']} km/h"
                    )

                    add_report("Weather Advice")
                    add_report(f"Location: {place['name']}")
                    add_report(
                        f"Temperature: {current['temperature_2m']} °C"
                    )
                    add_report(
                        f"Humidity: {current['relative_humidity_2m']}%"
                    )
                    add_report(
                        f"Precipitation: {current['precipitation']} mm"
                    )
                    add_report(
                        f"Wind speed: {current['wind_speed_10m']} km/h"
                    )

                    if current["precipitation"] > 5:
                        st.info(
                            "Rain is being reported. Check local "
                            "conditions before irrigation."
                        )
                    else:
                        st.info(
                            "Check the local forecast before "
                            "irrigation or spraying."
                        )

                else:
                    st.warning("City not found. Check the spelling.")

            except Exception as e:
                st.error(f"{tr('error')} {e}")
        else:
            st.warning("Please enter a city name.")

# ---------------- CROP LIBRARY ----------------

elif page == tr("library"):
    st.title(tr("library_title"))

    crops = {
        "Rice": "Needs warm conditions and plenty of water.",
        "Wheat": "Usually grows well in cooler growing conditions.",
        "Maize": "Needs suitable soil moisture and sunlight.",
        "Cotton": "Generally needs warm conditions and a long growing season.",
        "Sugarcane": "A long-duration crop that needs adequate water.",
        "Mango": "A fruit crop suited to warm climates."
    }

    for crop, information in crops.items():
        with st.expander(f"🌱 {crop}"):
            st.write(information)

# ---------------- ABOUT PROJECT ----------------

elif page == tr("about"):
    st.title(tr("about_title"))

    st.write(
        """
        **Smart Farming Assistant** is a school science exhibition
        project that demonstrates how data science and machine
        learning can support farming decisions.

        The project includes:

        - Machine learning based crop recommendation.
        - Basic soil pH analysis.
        - Current weather information.
        - A crop information library.
        - Three language choices.
        - PDF report generation.

        The crop recommendation model uses a Random Forest
        Classifier trained on a crop recommendation dataset.
        """
    )

    st.info(
        "This project is an educational demonstration. "
        "Farmers should use local agricultural and soil-testing "
        "advice before making real farming decisions."
    )

# ---------------- FOOTER ----------------

st.divider()
st.caption(tr("footer"))
