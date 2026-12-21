
import streamlit as st
import pandas as pd
import requests
import io
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# --------------------------------------------------
# PAGE SETTINGS
# --------------------------------------------------

st.set_page_config(
    page_title="Smart Farming Assistant",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# LANGUAGE SETTINGS
# --------------------------------------------------

LANGUAGES = ["English", "Hindi", "Marathi"]

translations = {
    "English": {
        "dashboard": "🏠 Dashboard",
        "recommendation": "🌾 Crop Recommendation",
        "soil": "🧪 Soil Analysis",
        "weather": "🌦️ Weather Advice",
        "library": "📚 Crop Library",
        "about": "ℹ️ About Project",
        "language": "Select Language",
        "welcome": "Welcome to Smart Farming Assistant",
        "subtitle": "A simple technology-based assistant for smarter farming.",
        "features": "Main Features",
        "mission": "Our Mission",
        "crop_recommendation": "Crop Recommendation",
        "enter_values": "Enter soil and climate values",
        "nitrogen": "Nitrogen (N)",
        "phosphorus": "Phosphorus (P)",
        "potassium": "Potassium (K)",
        "ph": "Soil pH",
        "rainfall": "Rainfall (mm)",
        "temperature": "Temperature (°C)",
        "recommend": "Recommend Crop",
        "soil_analysis": "Soil Analysis",
        "soil_ph": "Enter soil pH value",
        "analyze": "Analyze Soil",
        "weather_advice": "Weather Advice",
        "manual_weather": "Manual Weather Information",
        "humidity": "Humidity (%)",
        "get_advice": "Get Weather Advice",
        "crop_library": "Crop Library",
        "select_crop": "Select a crop",
        "description": "Description",
        "season": "Season",
        "water": "Water Requirement",
        "soil_type": "Suitable Soil",
        "about_project": "About Project",
        "live_weather": "Live City Weather",
        "city_name": "Enter City Name",
        "get_weather": "Get City Weather",
        "current_weather": "Current Weather",
        "condition": "Weather Condition",
        "wind": "Wind Speed",
        "precipitation": "Precipitation",
        "report": "Download PDF Report",
        "report_title": "Smart Farming Assistant Report",
        "footer": "Smart Farming Assistant | Educational Project",
        "good": "Your soil pH is suitable for many crops.",
        "acidic": "Your soil is acidic. Consider suitable soil management.",
        "alkaline": "Your soil is alkaline. Consider suitable soil management.",
        "city_not_found": "City not found. Please check the spelling.",
        "weather_error": "Could not get weather data. Please try again.",
        "weather_tip": "Weather-based advice",
    },
    "Hindi": {
        "dashboard": "🏠 डैशबोर्ड",
        "recommendation": "🌾 फसल सुझाव",
        "soil": "🧪 मिट्टी विश्लेषण",
        "weather": "🌦️ मौसम सलाह",
        "library": "📚 फसल लाइब्रेरी",
        "about": "ℹ️ परियोजना के बारे में",
        "language": "भाषा चुनें",
        "welcome": "स्मार्ट फार्मिंग असिस्टेंट में आपका स्वागत है",
        "subtitle": "बेहतर खेती के लिए एक सरल तकनीकी सहायक।",
        "features": "मुख्य विशेषताएँ",
        "mission": "हमारा उद्देश्य",
        "crop_recommendation": "फसल सुझाव",
        "enter_values": "मिट्टी और मौसम की जानकारी भरें",
        "nitrogen": "नाइट्रोजन (N)",
        "phosphorus": "फॉस्फोरस (P)",
        "potassium": "पोटैशियम (K)",
        "ph": "मिट्टी का pH",
        "rainfall": "वर्षा (mm)",
        "temperature": "तापमान (°C)",
        "recommend": "फसल सुझाएँ",
        "soil_analysis": "मिट्टी विश्लेषण",
        "soil_ph": "मिट्टी का pH दर्ज करें",
        "analyze": "विश्लेषण करें",
        "weather_advice": "मौसम सलाह",
        "manual_weather": "मौसम की जानकारी भरें",
        "humidity": "आर्द्रता (%)",
        "get_advice": "मौसम सलाह प्राप्त करें",
        "crop_library": "फसल लाइब्रेरी",
        "select_crop": "फसल चुनें",
        "description": "विवरण",
        "season": "मौसम",
        "water": "पानी की आवश्यकता",
        "soil_type": "उपयुक्त मिट्टी",
        "about_project": "परियोजना के बारे में",
        "live_weather": "शहर का लाइव मौसम",
        "city_name": "शहर का नाम लिखें",
        "get_weather": "मौसम देखें",
        "current_weather": "वर्तमान मौसम",
        "condition": "मौसम की स्थिति",
        "wind": "हवा की गति",
        "precipitation": "वर्षा",
        "report": "PDF रिपोर्ट डाउनलोड करें",
        "report_title": "स्मार्ट फार्मिंग असिस्टेंट रिपोर्ट",
        "footer": "स्मार्ट फार्मिंग असिस्टेंट | शैक्षिक परियोजना",
        "good": "आपकी मिट्टी का pH कई फसलों के लिए उपयुक्त है।",
        "acidic": "आपकी मिट्टी अम्लीय है। उचित मिट्टी प्रबंधन पर विचार करें।",
        "alkaline": "आपकी मिट्टी क्षारीय है। उचित मिट्टी प्रबंधन पर विचार करें।",
        "city_not_found": "शहर नहीं मिला। कृपया नाम जाँचें।",
        "weather_error": "मौसम की जानकारी नहीं मिल सकी। दोबारा प्रयास करें।",
        "weather_tip": "मौसम आधारित सलाह",
    },
    "Marathi": {
        "dashboard": "🏠 डॅशबोर्ड",
        "recommendation": "🌾 पीक शिफारस",
        "soil": "🧪 माती विश्लेषण",
        "weather": "🌦️ हवामान सल्ला",
        "library": "📚 पीक लायब्ररी",
        "about": "ℹ️ प्रकल्पाबद्दल",
        "language": "भाषा निवडा",
        "welcome": "स्मार्ट फार्मिंग असिस्टंटमध्ये आपले स्वागत आहे",
        "subtitle": "स्मार्ट शेतीसाठी एक सोपा तंत्रज्ञान-आधारित सहाय्यक.",
        "features": "मुख्य वैशिष्ट्ये",
        "mission": "आमचे ध्येय",
        "crop_recommendation": "पीक शिफारस",
        "enter_values": "माती आणि हवामानाची माहिती भरा",
        "nitrogen": "नायट्रोजन (N)",
        "phosphorus": "फॉस्फरस (P)",
        "potassium": "पोटॅशियम (K)",
        "ph": "मातीचा pH",
        "rainfall": "पाऊस (mm)",
        "temperature": "तापमान (°C)",
        "recommend": "पीक सुचवा",
        "soil_analysis": "माती विश्लेषण",
        "soil_ph": "मातीचा pH टाका",
        "analyze": "विश्लेषण करा",
        "weather_advice": "हवामान सल्ला",
        "manual_weather": "हवामानाची माहिती भरा",
        "humidity": "आर्द्रता (%)",
        "get_advice": "हवामान सल्ला मिळवा",
        "crop_library": "पीक लायब्ररी",
        "select_crop": "पीक निवडा",
        "description": "वर्णन",
        "season": "हंगाम",
        "water": "पाण्याची गरज",
        "soil_type": "योग्य माती",
        "about_project": "प्रकल्पाबद्दल",
        "live_weather": "शहराचे थेट हवामान",
        "city_name": "शहराचे नाव टाका",
        "get_weather": "हवामान पहा",
        "current_weather": "सध्याचे हवामान",
        "condition": "हवामानाची स्थिती",
        "wind": "वाऱ्याचा वेग",
        "precipitation": "पर्जन्य",
        "report": "PDF अहवाल डाउनलोड करा",
        "report_title": "स्मार्ट फार्मिंग असिस्टंट अहवाल",
        "footer": "स्मार्ट फार्मिंग असिस्टंट | शैक्षणिक प्रकल्प",
        "good": "तुमच्या मातीचा pH अनेक पिकांसाठी योग्य आहे.",
        "acidic": "तुमची माती आम्लयुक्त आहे. योग्य माती व्यवस्थापनाचा विचार करा.",
        "alkaline": "तुमची माती अल्कधर्मी आहे. योग्य माती व्यवस्थापनाचा विचार करा.",
        "city_not_found": "शहर सापडले नाही. कृपया नाव तपासा.",
        "weather_error": "हवामानाची माहिती मिळाली नाही. पुन्हा प्रयत्न करा.",
        "weather_tip": "हवामानावर आधारित सल्ला",
    }
}

# --------------------------------------------------
# LANGUAGE SELECTOR
# --------------------------------------------------

with st.sidebar:
    language = st.selectbox(
        "🌐 " + "Language / भाषा",
        LANGUAGES
    )

def t(key):
    return translations[language].get(key, translations["English"].get(key, key))

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #f4f9f4;
}
[data-testid="stSidebar"] {
    background-color: #e3f2e1;
}
h1, h2, h3 {
    color: #1b5e20;
}
.stButton > button {
    background-color: #2e7d32;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 8px 18px;
}
.stButton > button:hover {
    background-color: #1b5e20;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# CROP DATA
# --------------------------------------------------

crops = {
    "Rice": {
        "pH": "5.5 - 6.5",
        "water": "High",
        "soil": "Clayey soil",
        "season": "Kharif",
        "description": "Rice is a major food crop that requires plenty of water."
    },
    "Wheat": {
        "pH": "6.0 - 7.5",
        "water": "Medium",
        "soil": "Loamy soil",
        "season": "Rabi",
        "description": "Wheat is a cereal crop grown mainly in the winter season."
    },
    "Maize": {
        "pH": "5.5 - 7.5",
        "water": "Medium",
        "soil": "Well-drained soil",
        "season": "Kharif",
        "description": "Maize is used as food, animal feed and for industrial purposes."
    },
    "Cotton": {
        "pH": "5.5 - 8.0",
        "water": "Medium",
        "soil": "Black soil",
        "season": "Kharif",
        "description": "Cotton is an important commercial fibre crop."
    },
    "Sugarcane": {
        "pH": "6.0 - 7.5",
        "water": "High",
        "soil": "Loamy soil",
        "season": "Annual",
        "description": "Sugarcane is a long-duration crop used to produce sugar."
    },
    "Groundnut": {
        "pH": "6.0 - 7.0",
        "water": "Medium",
        "soil": "Sandy loam",
        "season": "Kharif",
        "description": "Groundnut is an oilseed crop that grows well in loose soil."
    },
    "Soybean": {
        "pH": "6.0 - 7.0",
        "water": "Medium",
        "soil": "Well-drained loamy soil",
        "season": "Kharif",
        "description": "Soybean is a protein-rich legume and oilseed crop."
    }
}

# --------------------------------------------------
# WEATHER CODE DESCRIPTION
# --------------------------------------------------

def weather_description(code):
    descriptions = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        71: "Slight snow",
        73: "Moderate snow",
        75: "Heavy snow",
        80: "Rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        95: "Thunderstorm",
        96: "Thunderstorm with hail",
        99: "Heavy thunderstorm with hail"
    }
    return descriptions.get(code, "Weather information available")

# --------------------------------------------------
# LIVE WEATHER FUNCTION
# --------------------------------------------------

def get_city_weather(city):
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    geo_response = requests.get(
        geo_url,
        params=geo_params,
        timeout=15
    )
    geo_response.raise_for_status()
    geo_data = geo_response.json()

    if not geo_data.get("results"):
        return None

    place = geo_data["results"][0]
    latitude = place["latitude"]
    longitude = place["longitude"]

    weather_url = "https://api.open-meteo.com/v1/forecast"

    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "precipitation,"
            "wind_speed_10m,"
            "weather_code"
        ),
        "timezone": "auto"
    }

    weather_response = requests.get(
        weather_url,
        params=weather_params,
        timeout=15
    )
    weather_response.raise_for_status()

    weather_data = weather_response.json()
    current = weather_data.get("current", {})

    return {
        "city": place.get("name", city),
        "region": place.get("admin1", ""),
        "country": place.get("country", ""),
        "temperature": current.get("temperature_2m"),
        "humidity": current.get("relative_humidity_2m"),
        "precipitation": current.get("precipitation"),
        "wind": current.get("wind_speed_10m"),
        "condition": weather_description(
            current.get("weather_code", -1)
        ),
        "time": current.get("time", "")
    }

# --------------------------------------------------
# PDF REPORT FUNCTION
# --------------------------------------------------

def create_pdf_report(report_lines):
    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)

    width, height = A4
    y = height - 55

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(45, y, "Smart Farming Assistant Report")
    y -= 35

    pdf.setFont("Helvetica", 10)
    pdf.drawString(
        45,
        y,
        "Generated: " + datetime.now().strftime("%d-%m-%Y %H:%M")
    )
    y -= 30

    for line in report_lines:
        if y < 60:
            pdf.showPage()
            y = height - 55
            pdf.setFont("Helvetica", 10)

        pdf.drawString(45, y, str(line)[:100])
        y -= 20

    pdf.save()
    buffer.seek(0)
    return buffer

# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

with st.sidebar:
    st.title("🌱 Smart Farming")

    page_options = [
        t("dashboard"),
        t("recommendation"),
        t("soil"),
        t("weather"),
        t("library"),
        t("about")
    ]

    page = st.radio(
        "Navigation",
        page_options
    )

    st.markdown("---")
    st.caption(t("footer"))

# --------------------------------------------------
# REPORT DATA
# --------------------------------------------------

if "report_lines" not in st.session_state:
    st.session_state.report_lines = [
        "Smart Farming Assistant",
        "Educational project report"
    ]

# --------------------------------------------------
# 1. DASHBOARD
# --------------------------------------------------

if page == t("dashboard"):

    st.title("🌱 " + t("welcome"))
    st.write(t("subtitle"))

    st.image(
        "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1200",
        use_container_width=True
    )

    st.header(t("features"))

    col1, col2, col3 = st.columns(3)

    with col1:
        st.success("🌾 Crop Recommendation")
        st.write("Get crop suggestions using soil and climate values.")

    with col2:
        st.info("🧪 Soil Analysis")
        st.write("Understand soil pH and its suitability.")

    with col3:
        st.warning("🌦️ Weather Advice")
        st.write("Check weather information and farming advice.")

    col4, col5, col6 = st.columns(3)

    with col4:
        st.success("📚 Crop Library")
        st.write("Explore information about different crops.")

    with col5:
        st.info("🌍 Live City Weather")
        st.write("Check current weather for a selected city.")

    with col6:
        st.warning("📄 PDF Report")
        st.write("Download your project report.")

    st.header(t("mission"))
    st.write(
        "Our mission is to show how technology and data can help "
        "farmers make better farming decisions."
    )

# --------------------------------------------------
# 2. CROP RECOMMENDATION
# --------------------------------------------------

elif page == t("recommendation"):

    st.title("🌾 " + t("crop_recommendation"))
    st.write(t("enter_values"))

    col1, col2 = st.columns(2)

    with col1:
        nitrogen = st.number_input(
            t("nitrogen"), 0, 200, 50
        )
        phosphorus = st.number_input(
            t("phosphorus"), 0, 200, 50
        )
        potassium = st.number_input(
            t("potassium"), 0, 200, 50
        )

    with col2:
        ph_value = st.number_input(
            t("ph"), 0.0, 14.0, 6.5, step=0.1
        )
        rainfall = st.number_input(
            t("rainfall"), 0.0, 500.0, 100.0
        )
        temperature = st.number_input(
            t("temperature"), 0.0, 50.0, 25.0
        )

    if st.button("🌱 " + t("recommend")):

        if rainfall > 200:
            recommendation = "Rice"
        elif temperature < 20:
            recommendation = "Wheat"
        elif rainfall < 60:
            recommendation = "Groundnut"
        elif temperature > 30 and rainfall > 100:
            recommendation = "Cotton"
        elif 20 <= temperature <= 30:
            recommendation = "Maize"
        else:
            recommendation = "Soybean"

        st.success("Recommended Crop: " + recommendation)
        st.write(crops[recommendation]["description"])

        st.session_state.report_lines = [
            "Crop Recommendation",
            "Nitrogen: " + str(nitrogen),
            "Phosphorus: " + str(phosphorus),
            "Potassium: " + str(potassium),
            "Soil pH: " + str(ph_value),
            "Rainfall: " + str(rainfall) + " mm",
            "Temperature: " + str(temperature) + " C",
            "Recommended Crop: " + recommendation
        ]

        st.info(
            "Educational rule-based suggestion. "
            "Actual crop selection also depends on local conditions."
        )

# --------------------------------------------------
# 3. SOIL ANALYSIS
# --------------------------------------------------

elif page == t("soil"):

    st.title("🧪 " + t("soil_analysis"))

    ph_value = st.slider(
        t("soil_ph"),
        0.0,
        14.0,
        6.5,
        step=0.1
    )

    if st.button("🔍 " + t("analyze")):

        if ph_value < 6.0:
            st.warning(t("acidic"))
            result = "Acidic soil"
        elif ph_value > 7.5:
            st.warning(t("alkaline"))
            result = "Alkaline soil"
        else:
            st.success(t("good"))
            result = "Suitable pH range"

        st.session_state.report_lines = [
            "Soil Analysis",
            "Soil pH: " + str(ph_value),
            "Result: " + result
        ]

# --------------------------------------------------
# 4. WEATHER ADVICE
# --------------------------------------------------

elif page == t("weather"):

    st.title("🌦️ " + t("weather_advice"))

    # LIVE CITY WEATHER

    st.subheader("🌍 " + t("live_weather"))

    city = st.text_input(
        t("city_name"),
        placeholder="Example: Mumbai, Pune, Delhi"
    )

    if st.button("🔎 " + t("get_weather")):

        if not city.strip():
            st.warning("Please enter a city name.")
        else:
            try:
                with st.spinner("Getting live weather..."):
                    weather = get_city_weather(city.strip())

                if weather is None:
                    st.error(t("city_not_found"))
                else:
                    st.success(
                        weather["city"] + ", " +
                        weather["country"]
                    )

                    st.caption(
                        "Local time: " + str(weather["time"])
                    )

                    st.subheader(t("current_weather"))

                    c1, c2, c3 = st.columns(3)

                    c1.metric(
                        "🌡️ Temperature",
                        str(weather["temperature"]) + " °C"
                    )

                    c2.metric(
                        "💧 Humidity",
                        str(weather["humidity"]) + "%"
                    )

                    c3.metric(
                        "🌧️ Precipitation",
                        str(weather["precipitation"]) + " mm"
                    )

                    c4, c5 = st.columns(2)

                    c4.metric(
                        "💨 " + t("wind"),
                        str(weather["wind"]) + " km/h"
                    )

                    c5.metric(
                        "☁️ " + t("condition"),
                        weather["condition"]
                    )

                    st.session_state.report_lines = [
                        "Live City Weather",
                        "City: " + weather["city"],
                        "Country: " + weather["country"],
                        "Temperature: " + str(weather["temperature"]) + " C",
                        "Humidity: " + str(weather["humidity"]) + "%",
                        "Precipitation: " + str(weather["precipitation"]) + " mm",
                        "Wind Speed: " + str(weather["wind"]) + " km/h",
                        "Condition: " + weather["condition"],
                        "Local Time: " + str(weather["time"])
                    ]

            except requests.RequestException:
                st.error(t("weather_error"))
            except (KeyError, TypeError, ValueError):
                st.error(t("weather_error"))

    st.markdown("---")

    # ORIGINAL MANUAL WEATHER ADVICE

    st.subheader("🌱 " + t("manual_weather"))

    temperature = st.slider(
        t("temperature"),
        0,
        50,
        25
    )

    rainfall = st.slider(
        t("rainfall"),
        0,
        300,
        100
    )

    humidity = st.slider(
        t("humidity"),
        0,
        100,
        50
    )

    if st.button("🌤️ " + t("get_advice")):

        if rainfall > 200:
            st.info(
                "Heavy rainfall expected. Ensure proper drainage "
                "and protect crops from waterlogging."
            )
        elif rainfall < 50:
            st.warning(
                "Low rainfall. Consider suitable irrigation "
                "and conserve available water."
            )
        else:
            st.success(
                "Rainfall is moderate. Monitor soil moisture "
                "and water crops when needed."
            )

        if temperature > 35:
            st.warning(
                "High temperature. Monitor crops for heat stress."
            )
        elif temperature < 15:
            st.info(
                "Low temperature. Protect sensitive crops from cold."
            )

        if humidity > 80:
            st.info(
                "High humidity may increase the risk of some plant diseases."
            )

        st.session_state.report_lines = [
            "Manual Weather Advice",
            "Temperature: " + str(temperature) + " C",
            "Rainfall: " + str(rainfall) + " mm",
            "Humidity: " + str(humidity) + "%"
        ]

# --------------------------------------------------
# 5. CROP LIBRARY
# --------------------------------------------------

elif page == t("library"):

    st.title("📚 " + t("crop_library"))

    selected_crop = st.selectbox(
        t("select_crop"),
        list(crops.keys())
    )

    crop = crops[selected_crop]

    st.header("🌱 " + selected_crop)

    st.write("**" + t("description") + ":**")
    st.write(crop["description"])

    col1, col2, col3 = st.columns(3)

    col1.metric("Soil pH", crop["pH"])
    col2.metric(t("water"), crop["water"])
    col3.metric(t("season"), crop["season"])

    st.write("**" + t("soil_type") + ":** " + crop["soil"])

    st.markdown("---")
    st.subheader("All Crops")

    crop_table = pd.DataFrame(crops).T
    st.dataframe(crop_table, use_container_width=True)

# --------------------------------------------------
# 6. ABOUT PROJECT
# --------------------------------------------------

elif page == t("about"):

    st.title("ℹ️ " + t("about_project"))

    st.write("""
    **Smart Farming Assistant** is an educational project
    that demonstrates how technology can support farming.

    **Technologies Used:**
    - Python
    - Streamlit
    - Pandas
    - Rule-based logic
    - Open-Meteo weather service

    **Project Objectives:**
    - Provide basic crop suggestions.
    - Explain soil pH.
    - Display live city weather.
    - Give general weather-based farming advice.
    - Provide information about different crops.

    This project is designed for educational purposes.
    Its recommendations are not a replacement for local
    agricultural expertise.
    """)

# --------------------------------------------------
# PDF REPORT DOWNLOAD
# --------------------------------------------------

st.sidebar.markdown("---")

if st.sidebar.button("📄 " + t("report")):

    pdf_file = create_pdf_report(
        st.session_state.report_lines
    )

    st.sidebar.download_button(
        label="⬇️ Download PDF",
        data=pdf_file,
        file_name="smart_farming_report.pdf",
        mime="application/pdf"
    )
