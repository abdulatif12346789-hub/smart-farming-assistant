
import streamlit as st
import pandas as pd
import urllib.request
import urllib.parse
import json
import io
from datetime import date

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

st.set_page_config(
    page_title="Smart Farming Assistant",
    page_icon="🌱",
    layout="wide"
)

# ---------------- LANGUAGE ----------------

TEXT = {
    "English": {
        "title": "🌱 Smart Farming Assistant",
        "subtitle": "An intelligent farming support system",
        "menu": "Navigation",
        "dashboard": "Dashboard",
        "recommend": "Crop Recommendation",
        "soil": "Soil Analysis",
        "weather": "Weather Advice",
        "library": "Crop Library",
        "about": "About Project",
        "report": "Download PDF Report",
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
        "soil_text": "Enter your soil values.",
        "analyse": "Analyse Soil",
        "soil_result": "Soil Analysis Result",
        "weather_title": "Live Weather Information",
        "city": "Enter City Name",
        "get_weather": "Get Weather",
        "weather_result": "Current Weather",
        "advice": "Farming Advice",
        "library_title": "Crop Library",
        "about_title": "About This Project",
        "report_title": "Your Farming Report",
        "download": "Download PDF",
        "no_data": "First make a crop prediction or complete soil and weather information.",
        "good": "Soil pH is in a generally suitable range.",
        "acid": "Soil is acidic. Consider soil testing.",
        "alkaline": "Soil is alkaline. Consider soil testing.",
        "low": "One or more nutrient values are low. Consider a soil test.",
        "normal": "Nutrient values are within the demonstration range.",
        "weather_advice": "Check local forecasts before irrigation or spraying. Protect crops from extreme weather.",
        "disclaimer": "Educational demonstration only. Follow local agricultural guidance and soil testing."
    },
    "Hindi": {
        "title": "🌱 स्मार्ट कृषि सहायक",
        "subtitle": "एक बुद्धिमान कृषि सहायता प्रणाली",
        "menu": "मुख्य मेनू",
        "dashboard": "डैशबोर्ड",
        "recommend": "फसल सुझाव",
        "soil": "मिट्टी का विश्लेषण",
        "weather": "मौसम सलाह",
        "library": "फसल पुस्तकालय",
        "about": "प्रोजेक्ट के बारे में",
        "report": "PDF रिपोर्ट डाउनलोड करें",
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
        "soil_text": "मिट्टी के मान दर्ज करें।",
        "analyse": "विश्लेषण करें",
        "soil_result": "मिट्टी विश्लेषण का परिणाम",
        "weather_title": "लाइव मौसम की जानकारी",
        "city": "शहर का नाम दर्ज करें",
        "get_weather": "मौसम देखें",
        "weather_result": "वर्तमान मौसम",
        "advice": "खेती की सलाह",
        "library_title": "फसल पुस्तकालय",
        "about_title": "इस प्रोजेक्ट के बारे में",
        "report_title": "आपकी कृषि रिपोर्ट",
        "download": "PDF डाउनलोड करें",
        "no_data": "पहले फसल का सुझाव प्राप्त करें या मिट्टी और मौसम की जानकारी भरें।",
        "good": "मिट्टी का pH सामान्य उपयुक्त सीमा में है।",
        "acid": "मिट्टी अम्लीय है। मिट्टी की जाँच करवाएँ।",
        "alkaline": "मिट्टी क्षारीय है। मिट्टी की जाँच करवाएँ।",
        "low": "एक या अधिक पोषक तत्व कम हैं। मिट्टी की जाँच करवाएँ।",
        "normal": "पोषक तत्व सामान्य प्रदर्शन सीमा में हैं।",
        "weather_advice": "सिंचाई या छिड़काव से पहले स्थानीय मौसम जाँचें। खराब मौसम से फसल की रक्षा करें।",
        "disclaimer": "यह केवल शैक्षणिक प्रदर्शन है। स्थानीय कृषि सलाह और मिट्टी की जाँच को प्राथमिकता दें।"
    },
    "Marathi": {
        "title": "🌱 स्मार्ट शेती सहाय्यक",
        "subtitle": "एक बुद्धिमान शेती सहाय्यक प्रणाली",
        "menu": "मुख्य मेनू",
        "dashboard": "डॅशबोर्ड",
        "recommend": "पीक शिफारस",
        "soil": "मातीचे विश्लेषण",
        "weather": "हवामान सल्ला",
        "library": "पीक माहिती",
        "about": "प्रकल्पाबद्दल",
        "report": "PDF अहवाल डाउनलोड करा",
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
        "soil_text": "मातीची मूल्ये भरा.",
        "analyse": "विश्लेषण करा",
        "soil_result": "माती विश्लेषणाचा निकाल",
        "weather_title": "थेट हवामान माहिती",
        "city": "शहराचे नाव लिहा",
        "get_weather": "हवामान पाहा",
        "weather_result": "सध्याचे हवामान",
        "advice": "शेतीविषयक सल्ला",
        "library_title": "पीक माहिती",
        "about_title": "या प्रकल्पाबद्दल",
        "report_title": "तुमचा शेती अहवाल",
        "download": "PDF डाउनलोड करा",
        "no_data": "आधी पीक शिफारस मिळवा किंवा माती आणि हवामानाची माहिती भरा.",
        "good": "मातीचा pH सामान्यतः योग्य मर्यादेत आहे.",
        "acid": "माती आम्लयुक्त आहे. मातीची तपासणी करा.",
        "alkaline": "माती क्षारयुक्त आहे. मातीची तपासणी करा.",
        "low": "एक किंवा अधिक पोषक घटक कमी आहेत. मातीची तपासणी करा.",
        "normal": "पोषक घटक सामान्य प्रात्यक्षिक मर्यादेत आहेत.",
        "weather_advice": "सिंचन किंवा फवारणीपूर्वी स्थानिक हवामान तपासा. खराब हवामानापासून पिकांचे संरक्षण करा.",
        "disclaimer": "हा केवळ शैक्षणिक प्रकल्प आहे. स्थानिक कृषी सल्ला आणि माती परीक्षणाला प्राधान्य द्या."
    }
}

st.sidebar.title("🌱 Smart Farming")

language = st.sidebar.selectbox(
    "Language / भाषा",
    ["English", "Hindi", "Marathi"]
)

def tr(key):
    return TEXT[language].get(key, TEXT["English"].get(key, key))

st.title(tr("title"))
st.caption(tr("subtitle"))

# Keep the latest results for the PDF report.
if "crop_result" not in st.session_state:
    st.session_state.crop_result = None

if "soil_result" not in st.session_state:
    st.session_state.soil_result = None

if "weather_result" not in st.session_state:
    st.session_state.weather_result = None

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
    model, accuracy, crop_names = train_model()
    model_ready = True
except Exception as e:
    model_ready = False
    st.error(f"Model loading error: {e}")

# ---------------- NAVIGATION ----------------

st.sidebar.subheader(tr("menu"))

pages = [
    tr("dashboard"),
    tr("recommend"),
    tr("soil"),
    tr("weather"),
    tr("library"),
    tr("about"),
    tr("report")
]

page = st.sidebar.radio(" ", pages)

# ---------------- DASHBOARD ----------------

if page == tr("dashboard"):

    st.header(tr("welcome"))
    st.write(tr("welcome_text"))

    if model_ready:
        a, b, c = st.columns(3)
        a.metric("Model Accuracy", f"{accuracy * 100:.1f}%")
        b.metric("Crop Types", len(crop_names))
        c.metric("Input Features", len(FEATURES))

    st.info(tr("disclaimer"))

# ---------------- CROP RECOMMENDATION ----------------

elif page == tr("recommend"):

    st.header(tr("prediction"))

    if model_ready:

        col1, col2 = st.columns(2)

        with col1:
            n = st.number_input(tr("nitrogen"), 0.0, 200.0, 50.0)
            p = st.number_input(tr("phosphorus"), 0.0, 200.0, 50.0)
            k = st.number_input(tr("potassium"), 0.0, 200.0, 50.0)
            temp = st.number_input(tr("temperature"), -10.0, 60.0, 25.0)

        with col2:
            humidity = st.number_input(tr("humidity"), 0.0, 100.0, 60.0)
            ph = st.number_input(tr("ph"), 0.0, 14.0, 6.5)
            rainfall = st.number_input(tr("rainfall"), 0.0, 500.0, 100.0)

        if st.button(tr("predict"), type="primary"):

            values = pd.DataFrame(
                [[n, p, k, temp, humidity, ph, rainfall]],
                columns=FEATURES
            )

            prediction = model.predict(values)[0]

            st.session_state.crop_result = {
                "crop": prediction,
                "values": {
                    "Nitrogen": n,
                    "Phosphorus": p,
                    "Potassium": k,
                    "Temperature": temp,
                    "Humidity": humidity,
                    "Soil pH": ph,
                    "Rainfall": rainfall
                }
            }

            st.success(
                f"{tr('result')}: **{prediction.title()}**"
            )
            st.caption(tr("disclaimer"))

    else:
        st.warning("The prediction model could not load.")

# ---------------- SOIL ANALYSIS ----------------

elif page == tr("soil"):

    st.header(tr("soil_title"))
    st.write(tr("soil_text"))

    col1, col2 = st.columns(2)

    with col1:
        soil_ph = st.number_input(
            tr("ph"), 0.0, 14.0, 6.5, key="soil_ph"
        )
        nitrogen = st.number_input(
            tr("nitrogen"), 0.0, 200.0, 50.0, key="soil_n"
        )

    with col2:
        phosphorus = st.number_input(
            tr("phosphorus"), 0.0, 200.0, 50.0, key="soil_p"
        )
        potassium = st.number_input(
            tr("potassium"), 0.0, 200.0, 50.0, key="soil_k"
        )

    if st.button(tr("analyse"), type="primary"):

        if soil_ph < 6:
            ph_result = tr("acid")
        elif soil_ph > 7.5:
            ph_result = tr("alkaline")
        else:
            ph_result = tr("good")

        if min(nitrogen, phosphorus, potassium) < 20:
            nutrient_result = tr("low")
        else:
            nutrient_result = tr("normal")

        st.session_state.soil_result = {
            "pH": soil_ph,
            "Nitrogen": nitrogen,
            "Phosphorus": phosphorus,
            "Potassium": potassium,
            "pH assessment": ph_result,
            "Nutrient assessment": nutrient_result
        }

        st.subheader(tr("soil_result"))
        st.write(ph_result)
        st.write(nutrient_result)

        st.info(
            "A laboratory soil test is needed for reliable "
            "fertilizer recommendations."
        )

# ---------------- WEATHER ----------------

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
                geo_data = json.loads(response.read().decode())

            if not geo_data.get("results"):
                st.error("City not found.")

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
                    weather = json.loads(response.read().decode())

                current = weather["current"]

                st.session_state.weather_result = {
                    "City": place["name"],
                    "Country": place.get("country", ""),
                    "Temperature": f"{current['temperature_2m']} °C",
                    "Humidity": f"{current['relative_humidity_2m']}%",
                    "Precipitation": f"{current['precipitation']} mm",
                    "Wind Speed": f"{current['wind_speed_10m']} km/h"
                }

                st.subheader(tr("weather_result"))

                a, b = st.columns(2)
                a.metric("Temperature", f"{current['temperature_2m']} °C")
                b.metric("Humidity", f"{current['relative_humidity_2m']}%")

                c, d = st.columns(2)
                c.metric("Precipitation", f"{current['precipitation']} mm")
                d.metric("Wind Speed", f"{current['wind_speed_10m']} km/h")

                st.subheader(tr("advice"))
                st.info(tr("weather_advice"))

        except Exception as e:
            st.error(f"Weather error: {e}")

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

# ---------------- ABOUT ----------------

elif page == tr("about"):

    st.header(tr("about_title"))

    st.write("""
    Smart Farming Assistant is a school science exhibition
    project demonstrating data science and machine learning
    in agriculture.
    """)

    st.subheader("Technology Used")

    st.write("""
    - Python
    - Streamlit
    - Pandas
    - Scikit-learn
    - Random Forest Classifier
    - Open-Meteo Weather API
    - ReportLab PDF Generator
    """)

    st.info(tr("disclaimer"))

# ---------------- PDF REPORT ----------------

elif page == tr("report"):

    st.header(tr("report_title"))

    st.write(
        "Your report includes the latest information "
        "you entered in the other sections."
    )

    crop = st.session_state.crop_result
    soil = st.session_state.soil_result
    weather = st.session_state.weather_result

    if crop:
        st.success(f"Predicted crop: {crop['crop'].title()}")
    else:
        st.info("Crop prediction: Not available yet.")

    if soil:
        st.success("Soil analysis: Available")
    else:
        st.info("Soil analysis: Not available yet.")

    if weather:
        st.success(f"Weather information: {weather['City']}")
    else:
        st.info("Weather information: Not available yet.")

    if not crop and not soil and not weather:
        st.warning(tr("no_data"))

    else:

        def create_pdf():

            buffer = io.BytesIO()

            document = SimpleDocTemplate(
                buffer,
                pagesize=A4,
                rightMargin=40,
                leftMargin=40,
                topMargin=40,
                bottomMargin=40
            )

            styles = getSampleStyleSheet()
            story = []

            story.append(
                Paragraph(
                    "SMART FARMING ASSISTANT",
                    styles["Title"]
                )
            )

            story.append(Spacer(1, 12))

            story.append(
                Paragraph(
                    "Science Exhibition Project Report",
                    styles["Heading2"]
                )
            )

            story.append(
                Paragraph(
                    f"Report Date: {date.today()}",
                    styles["Normal"]
                )
            )

            story.append(Spacer(1, 20))

            if crop:

                story.append(
                    Paragraph("CROP PREDICTION", styles["Heading2"])
                )

                crop_table = [
                    ["Item", "Value"],
                    ["Recommended Crop", crop["crop"].title()]
                ]

                for key, value in crop["values"].items():
                    crop_table.append([key, str(value)])

                table = Table(crop_table, hAlign="LEFT")
                table.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), colors.lightgreen),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                    ("PADDING", (0, 0), (-1, -1), 7)
                ]))

                story.append(table)
                story.append(Spacer(1, 18))

            if soil:

                story.append(
                    Paragraph("SOIL ANALYSIS", styles["Heading2"])
                )

                soil_table = [["Item", "Value"]]

                for key, value in soil.items():
                    soil_table.append([key, str(value)])

                table = Table(soil_table, hAlign="LEFT")
                table.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                    ("PADDING", (0, 0), (-1, -1), 7)
                ]))

                story.append(table)
                story.append(Spacer(1, 18))

            if weather:

                story.append(
                    Paragraph("WEATHER INFORMATION", styles["Heading2"])
                )

                weather_table = [["Item", "Value"]]

                for key, value in weather.items():
                    weather_table.append([key, str(value)])

                table = Table(weather_table, hAlign="LEFT")
                table.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), colors.lightyellow),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                    ("PADDING", (0, 0), (-1, -1), 7)
                ]))

                story.append(table)
                story.append(Spacer(1, 18))

            story.append(
                Paragraph(
                    "Note: This report is generated for an educational "
                    "demonstration. It is not a substitute for professional "
                    "agricultural advice or laboratory soil testing.",
                    styles["Italic"]
                )
            )

            document.build(story)

            buffer.seek(0)
            return buffer.getvalue()

        pdf_file = create_pdf()

        st.download_button(
            label=tr("download"),
            data=pdf_file,
            file_name="Smart_Farming_Report.pdf",
            mime="application/pdf",
            type="primary"
        )

st.sidebar.divider()
st.sidebar.caption("🌱 Smart Farming Assistant")
