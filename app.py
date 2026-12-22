
import streamlit as st
import pandas as pd
import io
import requests
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import textwrap
from datetime import datetime

# --------------------------------
# SMART FARMING ASSISTANT
# School Science Exhibition Project
# --------------------------------

st.set_page_config(
    page_title="Smart Farming Assistant",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional styling
st.markdown("""
<style>
.main {
    background-color: #f5f9f5;
}
[data-testid="stSidebar"] {
    background-color: #e5f1e7;
}
h1, h2, h3 {
    color: #176b3a;
}
.stButton button {
    background-color: #168348;
    color: white;
    border-radius: 10px;
    border: none;
    font-weight: bold;
}
.metric-card {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #dce9df;
    text-align: center;
}

/* BOTTOM NAVIGATION BAR ONLY */
[data-testid="stRadio"] {
    position: fixed;
    bottom: 0;
    left: 0;
    width: 100%;
    z-index: 999999;
    background: #ffffff;
    border-top: 2px solid #dce9df;
    padding: 10px 5px 12px 5px;
    box-shadow: 0 -3px 12px rgba(0,0,0,0.08);
}

[data-testid="stRadio"] > label {
    display: none;
}

[data-testid="stRadio"] div[role="radiogroup"] {
    display: flex;
    flex-direction: row;
    flex-wrap: nowrap;
    justify-content: space-around;
    gap: 4px;
    overflow-x: auto;
}

[data-testid="stRadio"] label {
    font-size: 11px;
    white-space: nowrap;
}

[data-testid="stMainBlockContainer"] {
    padding-bottom: 90px;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------
# LANGUAGE SELECTOR AND TRANSLATIONS
# --------------------------------

translations = {
    "English": {
        "language": "🌐 Select Language",
        "dashboard": "🏠 Dashboard",
        "recommend": "🌾 Crop Recommendation",
        "soil": "🧪 Soil Analysis",
        "weather": "🌦️ Weather Advice",
        "library": "📚 Crop Library",
        "about": "ℹ️ About Project",
        "menu": "MAIN MENU",
        "sidebar_title": "🌱 Smart Farming",
        "sidebar_caption": "Intelligent Agriculture Assistant",
        "sidebar_success": "Smart Agriculture for a Better Future",
        "download": "📄 Download PDF Report",
        "title": "🌱 Smart Farming Assistant",
        "welcome": "Welcome to the Future of Agriculture!",
        "intro": "An educational application that helps farmers understand crop selection, soil conditions and weather.",
        "features": "Our Features",
        "crop_feature": "🌾 **Crop Recommendation**\n\nFind suitable crops using soil and environmental information.",
        "soil_feature": "🧪 **Soil Analysis**\n\nUnderstand soil pH and soil suitability.",
        "weather_feature": "🌦️ **Weather Advice**\n\nGet general farming suggestions based on weather conditions.",
        "library_feature": "📚 **Crop Library**\n\nExplore information about different crops.",
        "mission": "Our Mission",
        "mission_text": "To demonstrate how data science can support agriculture and help farmers make informed decisions.",
        "crop_title": "🌾 Smart Crop Recommendation",
        "crop_intro": "Enter your farm conditions to receive a crop suggestion.",
        "nitrogen": "Nitrogen (N)",
        "phosphorus": "Phosphorus (P)",
        "potassium": "Potassium (K)",
        "ph": "Soil pH",
        "rainfall": "Rainfall (mm)",
        "temperature": "Temperature (°C)",
        "recommend_button": "🔍 Recommend My Crop",
        "suggested": "Your suggested crops:",
        "ph_warning": "Your soil pH is outside the preferred range for many crops. Consider a proper soil test.",
        "no_crop": "No suitable crop was identified by these simple rules. Please consult a local agricultural expert.",
        "rule_note": "Educational demonstration only. These suggestions are rule-based, not predictions from a trained ML model.",
        "soil_title": "🧪 Soil Analysis",
        "soil_intro": "Enter your soil pH to understand its general condition.",
        "select_ph": "Select Soil pH",
        "analyze": "Analyze Soil",
        "acidic": "Your soil is strongly acidic or acidic.",
        "acidic_info": "Some crops may have difficulty growing.",
        "neutral": "Your soil is slightly acidic to neutral.",
        "neutral_info": "This pH range is suitable for many crops.",
        "alkaline": "Your soil is alkaline.",
        "alkaline_info": "Check crop-specific pH requirements.",
        "strong_alkaline": "Your soil is strongly alkaline.",
        "understanding": "Understanding Soil pH",
        "weather_title": "🌦️ Weather-Based Farming Advice",
        "weather_intro": "Select the current weather conditions.",
        "humidity": "Humidity (%)",
        "advice_button": "Get Farming Advice",
        "advice_heading": "Your Farming Advice",
        "hot": "High temperature: Monitor crops for heat stress.",
        "cold": "Cool conditions: Check whether your crops suit this temperature.",
        "moderate_temp": "Temperature is moderate.",
        "low_rain": "Low rainfall: Monitor soil moisture and irrigation needs.",
        "heavy_rain": "Heavy rainfall: Check field drainage.",
        "moderate_rain": "Rainfall is moderate.",
        "high_humidity": "High humidity: Monitor crops for fungal diseases.",
        "normal_humidity": "Continue monitoring crop and soil conditions.",
        "weather_note": "These are general educational suggestions, not live weather forecasts.",
        "library_title": "📚 Crop Information Library",
        "choose_crop": "Choose a crop",
        "water": "Water Requirement",
        "suitable_soil": "Suitable Soil",
        "season": "Growing Season",
        "all_crops": "All Available Crops",
        "about_title": "ℹ️ About Our Project",
        "about_intro": "Smart Farming Assistant is a school science exhibition project demonstrating how Python and data science concepts can help improve agricultural decision-making.",
        "technologies": "Technologies Used",
        "objectives": "Project Objectives",
        "about_success": "🌱 Smart Farming Today, Better Harvest Tomorrow!",
        "about_footer": "Developed as an educational science exhibition project.",
        "footer": "© Smart Farming Assistant | Educational Project",
        "report_title": "SMART FARMING ASSISTANT REPORT",
        "report_date": "Generated on",
        "report_empty": "No activity has been recorded yet.",
        "report_project": "School Science Exhibition Project",
        "crop_description": "Crop Description",
        "report_downloaded": "Your PDF report is ready to download.",
        "live_weather": "🌍 Live City Weather",
        "city_name": "Enter City Name",
        "get_city_weather": "🔍 Get City Weather",
        "city_not_found": "City not found. Please check the spelling.",
        "weather_error": "Unable to get weather information. Check your internet connection.",
        "current_weather": "Current Weather",
        "wind_speed": "Wind Speed",
        "weather_condition": "Weather Condition",
        "local_time": "Local Time"
    },

    "Hindi": {
        "language": "🌐 भाषा चुनें",
        "dashboard": "🏠 डैशबोर्ड",
        "recommend": "🌾 फसल सुझाव",
        "soil": "🧪 मिट्टी का विश्लेषण",
        "weather": "🌦️ मौसम की सलाह",
        "library": "📚 फसल पुस्तकालय",
        "about": "ℹ️ प्रोजेक्ट के बारे में",
        "menu": "मुख्य मेनू",
        "sidebar_title": "🌱 स्मार्ट फार्मिंग",
        "sidebar_caption": "स्मार्ट कृषि सहायक",
        "sidebar_success": "बेहतर भविष्य के लिए स्मार्ट कृषि",
        "download": "📄 PDF रिपोर्ट डाउनलोड करें",
        "title": "🌱 स्मार्ट फार्मिंग असिस्टेंट",
        "welcome": "कृषि के भविष्य में आपका स्वागत है!",
        "intro": "यह शैक्षिक ऐप किसानों को फसल चयन, मिट्टी और मौसम को समझने में मदद करता है।",
        "features": "हमारी विशेषताएँ",
        "crop_feature": "🌾 **फसल सुझाव**\n\nमिट्टी और पर्यावरण की जानकारी से उपयुक्त फसल खोजें।",
        "soil_feature": "🧪 **मिट्टी का विश्लेषण**\n\nमिट्टी का pH और उसकी उपयुक्तता समझें।",
        "weather_feature": "🌦️ **मौसम की सलाह**\n\nमौसम के आधार पर खेती की सामान्य सलाह प्राप्त करें।",
        "library_feature": "📚 **फसल पुस्तकालय**\n\nअलग-अलग फसलों की जानकारी प्राप्त करें।",
        "mission": "हमारा उद्देश्य",
        "mission_text": "यह दिखाना कि डेटा साइंस कृषि में कैसे मदद कर सकता है और किसानों को सही निर्णय लेने में सहायता कर सकता है।",
        "crop_title": "🌾 स्मार्ट फसल सुझाव",
        "crop_intro": "फसल का सुझाव प्राप्त करने के लिए अपने खेत की जानकारी भरें।",
        "nitrogen": "नाइट्रोजन (N)",
        "phosphorus": "फॉस्फोरस (P)",
        "potassium": "पोटैशियम (K)",
        "ph": "मिट्टी का pH",
        "rainfall": "वर्षा (mm)",
        "temperature": "तापमान (°C)",
        "recommend_button": "🔍 मेरी फसल सुझाएँ",
        "suggested": "आपके लिए सुझाई गई फसलें:",
        "ph_warning": "मिट्टी का pH कई फसलों के लिए उपयुक्त सीमा से बाहर है। मिट्टी की जाँच करवाएँ।",
        "no_crop": "इन नियमों से कोई उपयुक्त फसल नहीं मिली। स्थानीय कृषि विशेषज्ञ से सलाह लें।",
        "rule_note": "यह केवल शैक्षिक प्रदर्शन है। ये सुझाव नियमों पर आधारित हैं, प्रशिक्षित ML मॉडल पर नहीं।",
        "soil_title": "🧪 मिट्टी का विश्लेषण",
        "soil_intro": "मिट्टी की सामान्य स्थिति समझने के लिए उसका pH भरें।",
        "select_ph": "मिट्टी का pH चुनें",
        "analyze": "मिट्टी का विश्लेषण करें",
        "acidic": "आपकी मिट्टी अम्लीय है।",
        "acidic_info": "कुछ फसलों को उगने में कठिनाई हो सकती है।",
        "neutral": "आपकी मिट्टी हल्की अम्लीय से तटस्थ है।",
        "neutral_info": "यह pH सीमा कई फसलों के लिए उपयुक्त है।",
        "alkaline": "आपकी मिट्टी क्षारीय है।",
        "alkaline_info": "फसल के अनुसार pH की आवश्यकता जाँचें।",
        "strong_alkaline": "आपकी मिट्टी बहुत अधिक क्षारीय है।",
        "understanding": "मिट्टी का pH समझें",
        "weather_title": "🌦️ मौसम के आधार पर खेती की सलाह",
        "weather_intro": "मौसम की वर्तमान स्थितियाँ चुनें।",
        "humidity": "नमी (%)",
        "advice_button": "खेती की सलाह प्राप्त करें",
        "advice_heading": "आपके लिए खेती की सलाह",
        "hot": "अधिक तापमान: फसलों को गर्मी से बचाने पर ध्यान दें।",
        "cold": "ठंडा मौसम: जाँचें कि आपकी फसल इस तापमान के अनुकूल है या नहीं।",
        "moderate_temp": "तापमान सामान्य है।",
        "low_rain": "कम वर्षा: मिट्टी की नमी और सिंचाई पर ध्यान दें।",
        "heavy_rain": "भारी वर्षा: खेत में पानी की निकासी जाँचें।",
        "moderate_rain": "वर्षा सामान्य है।",
        "high_humidity": "अधिक नमी: फसलों में फंगल रोगों पर ध्यान दें।",
        "normal_humidity": "फसल और मिट्टी की निगरानी जारी रखें।",
        "weather_note": "ये सामान्य शैक्षिक सुझाव हैं, लाइव मौसम पूर्वानुमान नहीं।",
        "library_title": "📚 फसल जानकारी पुस्तकालय",
        "choose_crop": "फसल चुनें",
        "water": "पानी की आवश्यकता",
        "suitable_soil": "उपयुक्त मिट्टी",
        "season": "फसल का मौसम",
        "all_crops": "सभी उपलब्ध फसलें",
        "about_title": "ℹ️ हमारे प्रोजेक्ट के बारे में",
        "about_intro": "स्मार्ट फार्मिंग असिस्टेंट स्कूल विज्ञान प्रदर्शनी का प्रोजेक्ट है। यह दिखाता है कि Python और डेटा साइंस कृषि के निर्णयों में कैसे मदद कर सकते हैं।",
        "technologies": "उपयोग की गई तकनीकें",
        "objectives": "प्रोजेक्ट के उद्देश्य",
        "about_success": "🌱 आज स्मार्ट खेती, कल बेहतर फसल!",
        "about_footer": "शैक्षिक विज्ञान प्रदर्शनी प्रोजेक्ट के रूप में विकसित।",
        "footer": "© स्मार्ट फार्मिंग असिस्टेंट | शैक्षिक प्रोजेक्ट",
        "report_title": "स्मार्ट फार्मिंग असिस्टेंट रिपोर्ट",
        "report_date": "रिपोर्ट बनाने की तारीख",
        "report_empty": "अभी तक कोई गतिविधि दर्ज नहीं हुई है।",
        "report_project": "स्कूल विज्ञान प्रदर्शनी प्रोजेक्ट",
        "crop_description": "फसल का विवरण",
        "report_downloaded": "आपकी PDF रिपोर्ट डाउनलोड के लिए तैयार है।",
        "live_weather": "🌍 शहर का लाइव मौसम",
        "city_name": "शहर का नाम लिखें",
        "get_city_weather": "🔍 शहर का मौसम देखें",
        "city_not_found": "शहर नहीं मिला। कृपया नाम जाँचें।",
        "weather_error": "मौसम की जानकारी नहीं मिल सकी। इंटरनेट कनेक्शन जाँचें।",
        "current_weather": "वर्तमान मौसम",
        "wind_speed": "हवा की गति",
        "weather_condition": "मौसम की स्थिति",
        "local_time": "स्थानीय समय"
    },

    "Marathi": {
        "language": "🌐 भाषा निवडा",
        "dashboard": "🏠 डॅशबोर्ड",
        "recommend": "🌾 पीक शिफारस",
        "soil": "🧪 मातीचे विश्लेषण",
        "weather": "🌦️ हवामान सल्ला",
        "library": "📚 पीक माहिती",
        "about": "ℹ️ प्रकल्पाबद्दल",
        "menu": "मुख्य मेनू",
        "sidebar_title": "🌱 स्मार्ट फार्मिंग",
        "sidebar_caption": "स्मार्ट शेती सहाय्यक",
        "sidebar_success": "उज्ज्वल भविष्यासाठी स्मार्ट शेती",
        "download": "📄 PDF अहवाल डाउनलोड करा",
        "title": "🌱 स्मार्ट फार्मिंग असिस्टंट",
        "welcome": "शेतीच्या भविष्यामध्ये आपले स्वागत आहे!",
        "intro": "हे शैक्षणिक ॲप शेतकऱ्यांना पीक निवड, माती आणि हवामान समजून घेण्यास मदत करते.",
        "features": "आमची वैशिष्ट्ये",
        "crop_feature": "🌾 **पीक शिफारस**\n\nमाती आणि पर्यावरणाच्या माहितीनुसार योग्य पीक शोधा.",
        "soil_feature": "🧪 **मातीचे विश्लेषण**\n\nमातीचा pH आणि तिची उपयुक्तता समजून घ्या.",
        "weather_feature": "🌦️ **हवामान सल्ला**\n\nहवामानानुसार शेतीविषयक सामान्य सूचना मिळवा.",
        "library_feature": "📚 **पीक माहिती**\n\nवेगवेगळ्या पिकांची माहिती जाणून घ्या.",
        "mission": "आमचे ध्येय",
        "mission_text": "डेटा सायन्स शेतीला कशी मदत करू शकते आणि शेतकऱ्यांना योग्य निर्णय घेण्यास कशी मदत करू शकते हे दाखवणे.",
        "crop_title": "🌾 स्मार्ट पीक शिफारस",
        "crop_intro": "पीक शिफारस मिळवण्यासाठी आपल्या शेताची माहिती भरा.",
        "nitrogen": "नायट्रोजन (N)",
        "phosphorus": "फॉस्फरस (P)",
        "potassium": "पोटॅशियम (K)",
        "ph": "मातीचा pH",
        "rainfall": "पाऊस (mm)",
        "temperature": "तापमान (°C)",
        "recommend_button": "🔍 माझे पीक सुचवा",
        "suggested": "तुमच्यासाठी सुचवलेली पिके:",
        "ph_warning": "मातीचा pH अनेक पिकांसाठी योग्य मर्यादेबाहेर आहे. मातीची तपासणी करा.",
        "no_crop": "या सोप्या नियमांनुसार योग्य पीक आढळले नाही. स्थानिक कृषी तज्ज्ञांचा सल्ला घ्या.",
        "rule_note": "हे केवळ शैक्षणिक प्रात्यक्षिक आहे. या शिफारसी नियमांवर आधारित आहेत, प्रशिक्षित ML मॉडेलवर नाहीत.",
        "soil_title": "🧪 मातीचे विश्लेषण",
        "soil_intro": "मातीची सामान्य स्थिती समजून घेण्यासाठी तिचा pH भरा.",
        "select_ph": "मातीचा pH निवडा",
        "analyze": "मातीचे विश्लेषण करा",
        "acidic": "तुमची माती आम्लयुक्त आहे.",
        "acidic_info": "काही पिकांना वाढण्यास अडचण येऊ शकते.",
        "neutral": "तुमची माती किंचित आम्लयुक्त ते तटस्थ आहे.",
        "neutral_info": "ही pH मर्यादा अनेक पिकांसाठी योग्य आहे.",
        "alkaline": "तुमची माती अल्कधर्मी आहे.",
        "alkaline_info": "पिकानुसार pH ची गरज तपासा.",
        "strong_alkaline": "तुमची माती खूप अल्कधर्मी आहे.",
        "understanding": "मातीचा pH समजून घ्या",
        "weather_title": "🌦️ हवामानावर आधारित शेती सल्ला",
        "weather_intro": "सध्याची हवामान परिस्थिती निवडा.",
        "humidity": "आर्द्रता (%)",
        "advice_button": "शेतीविषयक सल्ला मिळवा",
        "advice_heading": "तुमच्यासाठी शेती सल्ला",
        "hot": "जास्त तापमान: पिकांवर उष्णतेचा परिणाम होतो का ते पाहा.",
        "cold": "थंड वातावरण: तुमचे पीक या तापमानासाठी योग्य आहे का ते तपासा.",
        "moderate_temp": "तापमान सामान्य आहे.",
        "low_rain": "कमी पाऊस: मातीतील ओलावा आणि सिंचनाकडे लक्ष द्या.",
        "heavy_rain": "मुसळधार पाऊस: शेतातील पाण्याचा निचरा तपासा.",
        "moderate_rain": "पाऊस सामान्य आहे.",
        "high_humidity": "जास्त आर्द्रता: पिकांवरील बुरशीजन्य रोगांकडे लक्ष द्या.",
        "normal_humidity": "पीक आणि मातीचे निरीक्षण सुरू ठेवा.",
        "weather_note": "या सामान्य शैक्षणिक सूचना आहेत, थेट हवामान अंदाज नाही.",
        "library_title": "📚 पीक माहिती संग्रह",
        "choose_crop": "पीक निवडा",
        "water": "पाण्याची गरज",
        "suitable_soil": "योग्य माती",
        "season": "हंगाम",
        "all_crops": "सर्व उपलब्ध पिके",
        "about_title": "ℹ️ आमच्या प्रकल्पाबद्दल",
        "about_intro": "स्मार्ट फार्मिंग असिस्टंट हा शाळेच्या विज्ञान प्रदर्शनासाठीचा प्रकल्प आहे. Python आणि डेटा सायन्स शेतीविषयक निर्णयांमध्ये कशी मदत करू शकतात हे यात दाखवले आहे.",
        "technologies": "वापरलेली तंत्रज्ञाने",
        "objectives": "प्रकल्पाची उद्दिष्टे",
        "about_success": "🌱 आज स्मार्ट शेती, उद्या चांगले पीक!",
        "about_footer": "शैक्षणिक विज्ञान प्रदर्शन प्रकल्प म्हणून विकसित.",
        "footer": "© स्मार्ट फार्मिंग असिस्टंट | शैक्षणिक प्रकल्प",
        "report_title": "स्मार्ट फार्मिंग असिस्टंट अहवाल",
        "report_date": "अहवाल तयार केल्याची तारीख",
        "report_empty": "अद्याप कोणतीही कृती नोंदवलेली नाही.",
        "report_project": "शाळेचा विज्ञान प्रदर्शन प्रकल्प",
        "crop_description": "पिकाचे वर्णन",
        "report_downloaded": "तुमचा PDF अहवाल डाउनलोडसाठी तयार आहे.",
        "live_weather": "🌍 शहराचे थेट हवामान",
        "city_name": "शहराचे नाव टाका",
        "get_city_weather": "🔍 शहराचे हवामान पहा",
        "city_not_found": "शहर सापडले नाही. कृपया नाव तपासा.",
        "weather_error": "हवामानाची माहिती मिळाली नाही. इंटरनेट कनेक्शन तपासा.",
        "current_weather": "सध्याचे हवामान",
        "wind_speed": "वाऱ्याचा वेग",
        "weather_condition": "हवामानाची स्थिती",
        "local_time": "स्थानिक वेळ"
    }
}

# Current language
if "language" not in st.session_state:
    st.session_state.language = "English"

def t(key):
    return translations[st.session_state.language].get(
        key,
        translations["English"].get(key, key)
    )

# --------------------------------
# CROP INFORMATION DATABASE
# --------------------------------

crops = {
    "Rice": {
        "ph": "5.5 - 7.0",
        "water": "High",
        "soil": "Clayey or loamy",
        "season": "Kharif",
        "description": "Rice grows well in warm conditions with plenty of water."
    },
    "Wheat": {
        "ph": "6.0 - 7.5",
        "water": "Medium",
        "soil": "Loamy",
        "season": "Rabi",
        "description": "Wheat grows well in cool weather and well-drained soil."
    },
    "Maize": {
        "ph": "5.5 - 7.5",
        "water": "Medium",
        "soil": "Loamy",
        "season": "Kharif",
        "description": "Maize needs sunlight, moderate water and fertile soil."
    },
    "Cotton": {
        "ph": "5.8 - 8.0",
        "water": "Medium",
        "soil": "Black soil",
        "season": "Kharif",
        "description": "Cotton grows well in warm weather and black soil."
    },
    "Sugarcane": {
        "ph": "6.0 - 7.5",
        "water": "High",
        "soil": "Loamy",
        "season": "Annual",
        "description": "Sugarcane needs a warm climate and regular water."
    },
    "Groundnut": {
        "ph": "6.0 - 7.0",
        "water": "Medium",
        "soil": "Sandy loam",
        "season": "Kharif",
        "description": "Groundnut prefers loose, well-drained soil."
    },
    "Soybean": {
        "ph": "6.0 - 7.5",
        "water": "Medium",
        "soil": "Loamy",
        "season": "Kharif",
        "description": "Soybean grows well in warm weather and fertile soil."
    }
}

crop_translations = {
    "Hindi": {
        "Rice": "चावल की फसल गर्म मौसम और अधिक पानी में अच्छी होती है।",
        "Wheat": "गेहूँ ठंडे मौसम और अच्छी जल निकासी वाली मिट्टी में उगता है।",
        "Maize": "मक्का को धूप, मध्यम पानी और उपजाऊ मिट्टी की आवश्यकता होती है।",
        "Cotton": "कपास गर्म मौसम और काली मिट्टी में अच्छी होती है।",
        "Sugarcane": "गन्ने को गर्म जलवायु और नियमित पानी की आवश्यकता होती है।",
        "Groundnut": "मूँगफली ढीली और अच्छी जल निकासी वाली मिट्टी पसंद करती है।",
        "Soybean": "सोयाबीन गर्म मौसम और उपजाऊ मिट्टी में अच्छी होती है।"
    },
    "Marathi": {
        "Rice": "भाताचे पीक उबदार हवामानात आणि भरपूर पाण्यात चांगले वाढते.",
        "Wheat": "गहू थंड हवामानात आणि चांगला निचरा असलेल्या मातीत वाढतो.",
        "Maize": "मक्याला सूर्यप्रकाश, मध्यम पाणी आणि सुपीक माती लागते.",
        "Cotton": "कापूस उबदार हवामानात आणि काळ्या मातीत चांगला वाढतो.",
        "Sugarcane": "उसाला उबदार हवामान आणि नियमित पाणी लागते.",
        "Groundnut": "भुईमूग मोकळी आणि चांगला निचरा असलेली माती पसंत करतो.",
        "Soybean": "सोयाबीन उबदार हवामानात आणि सुपीक मातीत चांगले वाढते."
    }
}

# --------------------------------
# PDF REPORT FUNCTION
# --------------------------------

if "report_lines" not in st.session_state:
    st.session_state.report_lines = []

def add_report(title, details):
    st.session_state.report_lines.append({
        "title": title,
        "details": details
    })

def create_pdf():
    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)

    width, height = A4
    y = height - 55

    pdf.setTitle("Smart Farming Assistant Report")

    pdf.setFont("Helvetica-Bold", 17)
    pdf.drawString(45, y, "SMART FARMING ASSISTANT")
    y -= 25

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(45, y, "SCIENCE EXHIBITION PROJECT")
    y -= 25

    pdf.setFont("Helvetica", 10)
    pdf.drawString(
        45,
        y,
        "Generated: " + datetime.now().strftime("%d-%m-%Y %H:%M")
    )
    y -= 35

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(45, y, "Project Activity Report")
    y -= 25

    if not st.session_state.report_lines:
        pdf.setFont("Helvetica", 10)
        pdf.drawString(45, y, "No activity has been recorded yet.")
        y -= 20
    else:
        for item in st.session_state.report_lines:
            if y < 75:
                pdf.showPage()
                y = height - 55

            pdf.setFont("Helvetica-Bold", 11)
            pdf.drawString(45, y, item["title"])
            y -= 20

            pdf.setFont("Helvetica", 10)

            for detail in item["details"]:
                wrapped_lines = textwrap.wrap(
                    str(detail),
                    width=85
                )

                for line in wrapped_lines:
                    if y < 55:
                        pdf.showPage()
                        y = height - 55
                        pdf.setFont("Helvetica", 10)

                    safe_line = line.encode(
                        "latin-1",
                        "replace"
                    ).decode("latin-1")

                    pdf.drawString(50, y, safe_line)
                    y -= 16

            y -= 15

    pdf.save()
    buffer.seek(0)

    return buffer

# --------------------------------
# NAVIGATION AND SIDEBAR
# --------------------------------

st.sidebar.title(t("sidebar_title"))
st.sidebar.caption(t("sidebar_caption"))

st.sidebar.selectbox(
    t("language"),
    ["English", "Hindi", "Marathi"],
    key="language"
)

st.sidebar.divider()
st.sidebar.success(t("sidebar_success"))

st.sidebar.divider()

st.sidebar.download_button(
    label=t("download"),
    data=create_pdf(),
    file_name="Smart_Farming_Assistant_Report.pdf",
    mime="application/pdf",
    use_container_width=True
)

# --------------------------------
# BOTTOM NAVIGATION BAR
# --------------------------------

page_keys = [
    "dashboard",
    "recommend",
    "soil",
    "weather",
    "library",
    "about"
]

page = st.radio(
    "Navigation",
    page_keys,
    format_func=lambda key: t(key),
    horizontal=True,
    label_visibility="collapsed",
    key="bottom_navigation"
)

# --------------------------------
# DASHBOARD
# --------------------------------

if page == "dashboard":

    st.title(t("title"))
    st.subheader(t("welcome"))
    st.write(t("intro"))

    st.image(
        "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1200",
        use_container_width=True
    )

    st.markdown("## " + t("features"))

    c1, c2 = st.columns(2)

    with c1:
        st.info(t("crop_feature"))
        st.info(t("soil_feature"))

    with c2:
        st.info(t("weather_feature"))
        st.info(t("library_feature"))

    st.markdown("---")
    st.subheader(t("mission"))
    st.write(t("mission_text"))

# --------------------------------
# CROP RECOMMENDATION
# --------------------------------

elif page == "recommend":

    st.title(t("crop_title"))
    st.write(t("crop_intro"))

    col1, col2 = st.columns(2)

    with col1:
        nitrogen = st.number_input(
            t("nitrogen"),
            min_value=0,
            max_value=200,
            value=50
        )

        phosphorus = st.number_input(
            t("phosphorus"),
            min_value=0,
            max_value=200,
            value=40
        )

        potassium = st.number_input(
            t("potassium"),
            min_value=0,
            max_value=200,
            value=40
        )

    with col2:
        ph = st.slider(
            t("ph"),
            min_value=0.0,
            max_value=14.0,
            value=6.5,
            step=0.1
        )

        rainfall = st.number_input(
            t("rainfall"),
            min_value=0,
            max_value=3000,
            value=800
        )

        temperature = st.number_input(
            t("temperature"),
            min_value=0.0,
            max_value=50.0,
            value=25.0
        )

    if st.button(
        t("recommend_button"),
        use_container_width=True
    ):

        recommendations = []

        if rainfall >= 1000 and temperature >= 20:
            recommendations.append("Rice")

        if 400 <= rainfall <= 1000 and 15 <= temperature <= 30:
            recommendations.append("Maize")

        if 300 <= rainfall <= 800 and 10 <= temperature <= 25:
            recommendations.append("Wheat")

        if 500 <= rainfall <= 1200 and 20 <= temperature <= 35:
            recommendations.append("Soybean")

        if 400 <= rainfall <= 900 and 20 <= temperature <= 35:
            recommendations.append("Groundnut")

        if 500 <= rainfall <= 1200 and 20 <= temperature <= 35:
            recommendations.append("Cotton")

        if ph < 5.0 or ph > 8.5:
            st.warning(t("ph_warning"))

        if recommendations:

            st.success(t("suggested"))

            for crop in recommendations:
                st.markdown(f"### 🌱 {crop}")

                description = crops[crop]["description"]

                if st.session_state.language != "English":
                    description = crop_translations[
                        st.session_state.language
                    ][crop]

                st.write(description)

            add_report(
                "Crop Recommendation",
                [
                    f"Nitrogen: {nitrogen}",
                    f"Phosphorus: {phosphorus}",
                    f"Potassium: {potassium}",
                    f"Soil pH: {ph}",
                    f"Rainfall: {rainfall} mm",
                    f"Temperature: {temperature} C",
                    "Suggested crops: " + ", ".join(recommendations)
                ]
            )

        else:
            st.warning(t("no_crop"))

            add_report(
                "Crop Recommendation",
                [
                    "No suitable crop was identified.",
                    f"Soil pH: {ph}",
                    f"Rainfall: {rainfall} mm",
                    f"Temperature: {temperature} C"
                ]
            )

        st.caption(t("rule_note"))

# --------------------------------
# SOIL ANALYSIS
# --------------------------------

elif page == "soil":

    st.title(t("soil_title"))

    st.write(t("soil_intro"))

    soil_ph = st.slider(
        t("select_ph"),
        0.0, 14.0, 6.5, 0.1
    )

    if st.button(
        t("analyze"),
        use_container_width=True
    ):

        if soil_ph < 5.5:
            st.warning(t("acidic"))
            st.write(t("acidic_info"))
            soil_result = t("acidic")

        elif soil_ph <= 7.5:
            st.success(t("neutral"))
            st.write(t("neutral_info"))
            soil_result = t("neutral")

        elif soil_ph <= 8.5:
            st.info(t("alkaline"))
            st.write(t("alkaline_info"))
            soil_result = t("alkaline")

        else:
            st.warning(t("strong_alkaline"))
            soil_result = t("strong_alkaline")

        add_report(
            "Soil Analysis",
            [
                f"Soil pH: {soil_ph}",
                "Result: " + soil_result
            ]
        )

    st.markdown("---")
    st.subheader(t("understanding"))

    if st.session_state.language == "English":
        st.write("""
        - pH below 7: Acidic soil
        - pH equal to 7: Neutral soil
        - pH above 7: Alkaline soil
        """)
    elif st.session_state.language == "Hindi":
        st.write("""
        - pH 7 से कम: अम्लीय मिट्टी
        - pH 7 के बराबर: तटस्थ मिट्टी
        - pH 7 से अधिक: क्षारीय मिट्टी
        """)
    else:
        st.write("""
        - pH 7 पेक्षा कमी: आम्लयुक्त माती
        - pH 7 समान: तटस्थ माती
        - pH 7 पेक्षा जास्त: अल्कधर्मी माती
        """)

    st.caption(
        "A pH reading alone cannot determine overall soil fertility."
        if st.session_state.language == "English"
        else (
            "केवल pH से मिट्टी की पूरी उर्वरता पता नहीं चलती।"
            if st.session_state.language == "Hindi"
            else "फक्त pH वरून मातीची संपूर्ण सुपीकता समजत नाही."
        )
    )

# --------------------------------
# WEATHER ADVICE
# --------------------------------

elif page == "weather":

    st.title(t("weather_title"))

    # --------------------------------
    # NEW FEATURE: LIVE CITY WEATHER
    # --------------------------------

    st.subheader(t("live_weather"))

    city = st.text_input(
        t("city_name"),
        placeholder="Example: Mumbai, Pune, Delhi"
    )

    if st.button(
        t("get_city_weather"),
        use_container_width=True
    ):

        if not city.strip():
            st.warning(t("city_not_found"))

        else:
            try:
                with st.spinner("Getting live weather..."):

                    # Find city coordinates
                    geo_response = requests.get(
                        "https://geocoding-api.open-meteo.com/v1/search",
                        params={
                            "name": city.strip(),
                            "count": 1,
                            "language": "en",
                            "format": "json"
                        },
                        timeout=15
                    )

                    geo_response.raise_for_status()
                    geo_data = geo_response.json()

                    if not geo_data.get("results"):
                        st.error(t("city_not_found"))

                    else:
                        location = geo_data["results"][0]

                        # Get weather for city coordinates
                        weather_response = requests.get(
                            "https://api.open-meteo.com/v1/forecast",
                            params={
                                "latitude": location["latitude"],
                                "longitude": location["longitude"],
                                "current": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m,weather_code",
                                "timezone": "auto"
                            },
                            timeout=15
                        )

                        weather_response.raise_for_status()
                        weather_data = weather_response.json()

                        current = weather_data["current"]

                        weather_codes = {
                            0: "Clear Sky",
                            1: "Mainly Clear",
                            2: "Partly Cloudy",
                            3: "Cloudy",
                            45: "Fog",
                            48: "Fog",
                            51: "Light Drizzle",
                            53: "Drizzle",
                            55: "Heavy Drizzle",
                            61: "Light Rain",
                            63: "Moderate Rain",
                            65: "Heavy Rain",
                            71: "Light Snow",
                            73: "Snow",
                            75: "Heavy Snow",
                            80: "Rain Showers",
                            81: "Moderate Rain Showers",
                            82: "Heavy Rain Showers",
                            95: "Thunderstorm",
                            96: "Thunderstorm with Hail",
                            99: "Heavy Thunderstorm"
                        }

                        condition = weather_codes.get(
                            current["weather_code"],
                            "Weather Information Available"
                        )

                        city_location = (
                            location["name"] + ", " +
                            location.get("country", "")
                        )

                        st.success(city_location)

                        st.caption(
                            t("local_time") + ": " + current["time"]
                        )

                        st.subheader(t("current_weather"))

                        w1, w2, w3 = st.columns(3)

                        w1.metric(
                            "🌡️ " + t("temperature"),
                            str(current["temperature_2m"]) + " °C"
                        )

                        w2.metric(
                            "💧 " + t("humidity"),
                            str(current["relative_humidity_2m"]) + "%"
                        )

                        w3.metric(
                            "🌧️ " + t("rainfall"),
                            str(current["precipitation"]) + " mm"
                        )

                        w4, w5 = st.columns(2)

                        w4.metric(
                            "💨 " + t("wind_speed"),
                            str(current["wind_speed_10m"]) + " km/h"
                        )

                        w5.metric(
                            "☁️ " + t("weather_condition"),
                            condition
                        )

                        # Add live weather to PDF report
                        add_report(
                            "Live City Weather: " + city_location,
                            [
                                "Temperature: " + str(current["temperature_2m"]) + " C",
                                "Humidity: " + str(current["relative_humidity_2m"]) + "%",
                                "Precipitation: " + str(current["precipitation"]) + " mm",
                                "Wind Speed: " + str(current["wind_speed_10m"]) + " km/h",
                                "Weather Condition: " + condition,
                                "Local Time: " + str(current["time"])
                            ]
                        )

            except requests.exceptions.RequestException:
                st.error(t("weather_error"))

            except (KeyError, IndexError, TypeError, ValueError):
                st.error(t("weather_error"))

    st.markdown("---")

    # --------------------------------
    # ORIGINAL MANUAL WEATHER ADVICE
    # --------------------------------

    st.write(t("weather_intro"))

    temperature = st.slider(
        t("temperature"), 0, 50, 28
    )

    rainfall = st.slider(
        t("rainfall"), 0, 300, 50
    )

    humidity = st.slider(
        t("humidity"), 0, 100, 60
    )

    if st.button(
        t("advice_button"),
        use_container_width=True
    ):

        st.subheader(t("advice_heading"))

        advice = []

        if temperature > 35:
            st.warning(t("hot"))
            advice.append(t("hot"))

        elif temperature < 15:
            st.info(t("cold"))
            advice.append(t("cold"))

        else:
            st.success(t("moderate_temp"))
            advice.append(t("moderate_temp"))

        if rainfall < 20:
            st.warning(t("low_rain"))
            advice.append(t("low_rain"))

        elif rainfall > 150:
            st.warning(t("heavy_rain"))
            advice.append(t("heavy_rain"))

        else:
            st.success(t("moderate_rain"))
            advice.append(t("moderate_rain"))

        if humidity > 80:
            st.info(t("high_humidity"))
            advice.append(t("high_humidity"))

        else:
            st.info(t("normal_humidity"))
            advice.append(t("normal_humidity"))

        add_report(
            "Weather Advice",
            [
                f"Temperature: {temperature} C",
                f"Rainfall: {rainfall} mm",
                f"Humidity: {humidity}%",
                *advice
            ]
        )

    st.caption(t("weather_note"))

# --------------------------------
# CROP LIBRARY
# --------------------------------

elif page == "library":

    st.title(t("library_title"))

    selected_crop = st.selectbox(
        t("choose_crop"),
        list(crops.keys())
    )

    data = crops[selected_crop]

    st.subheader("🌱 " + selected_crop)

    description = data["description"]

    if st.session_state.language != "English":
        description = crop_translations[
            st.session_state.language
        ][selected_crop]

    st.success(description)

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Preferred pH", data["ph"])
        st.metric(t("water"), data["water"])

    with col2:
        st.metric(t("suitable_soil"), data["soil"])
        st.metric(t("season"), data["season"])

    st.markdown("---")

    st.subheader(t("all_crops"))

    df = pd.DataFrame([
        {
            "Crop": name,
            "Soil": info["soil"],
            "Water": info["water"],
            "Season": info["season"],
            "pH": info["ph"]
        }
        for name, info in crops.items()
    ])

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    if st.button("Add Crop Information to PDF"):
        add_report(
            "Crop Library",
            [
                "Selected crop: " + selected_crop,
                "Description: " + data["description"],
                "Preferred pH: " + data["ph"],
                "Water requirement: " + data["water"],
                "Suitable soil: " + data["soil"],
                "Growing season: " + data["season"]
            ]
        )
        st.success("Crop information added to your PDF report.")

# --------------------------------
# ABOUT PROJECT
# --------------------------------

elif page == "about":

    st.title(t("about_title"))

    st.subheader("Smart Farming Assistant")

    st.write(t("about_intro"))

    st.markdown("### " + t("technologies"))

    if st.session_state.language == "English":
        st.write("""
        - Python: Main programming language
        - Streamlit: Web application development
        - Pandas: Data organisation and display
        - Rule-based logic: Demonstration of crop recommendations
        """)

        st.markdown("### " + t("objectives"))

        st.write("""
        1. Demonstrate the use of technology in agriculture.
        2. Explain the importance of soil and weather conditions.
        3. Demonstrate how input data can produce useful suggestions.
        4. Encourage smart and sustainable farming.
        """)

    elif st.session_state.language == "Hindi":
        st.write("""
        - Python: मुख्य प्रोग्रामिंग भाषा
        - Streamlit: वेब ऐप बनाने के लिए
        - Pandas: डेटा व्यवस्थित करने के लिए
        - नियम आधारित प्रणाली: फसल सुझाव दिखाने के लिए
        """)

        st.markdown("### " + t("objectives"))

        st.write("""
        1. कृषि में तकनीक का उपयोग दिखाना।
        2. मिट्टी और मौसम का महत्व समझाना।
        3. जानकारी से उपयोगी सुझाव प्राप्त करना दिखाना।
        4. स्मार्ट और टिकाऊ खेती को बढ़ावा देना।
        """)

    else:
        st.write("""
        - Python: मुख्य प्रोग्रामिंग भाषा
        - Streamlit: वेब ॲप तयार करण्यासाठी
        - Pandas: डेटा व्यवस्थित करण्यासाठी
        - नियमांवर आधारित प्रणाली: पीक शिफारस दाखवण्यासाठी
        """)

        st.markdown("### " + t("objectives"))

        st.write("""
        1. शेतीमध्ये तंत्रज्ञानाचा वापर दाखवणे.
        2. माती आणि हवामानाचे महत्त्व समजावणे.
        3. माहितीमधून उपयुक्त सूचना कशा मिळतात हे दाखवणे.
        4. स्मार्ट आणि शाश्वत शेतीला प्रोत्साहन देणे.
        """)

    st.markdown("---")

    st.success(t("about_success"))

    st.caption(t("about_footer"))

# --------------------------------
# FOOTER
# --------------------------------

st.sidebar.divider()
st.sidebar.caption(t("footer"))
