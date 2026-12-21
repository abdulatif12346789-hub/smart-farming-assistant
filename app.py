
import streamlit as st
import pandas as pd
import numpy as np
import urllib.request
import urllib.parse
import json

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# ==========================================
# SMART FARMING ASSISTANT
# AI AGRICULTURE SCIENCE EXHIBITION PROJECT
# ==========================================

st.set_page_config(
    page_title="Smart Farming Assistant",
    page_icon="🌱",
    layout="wide"
)

DATA_URL = (
    "https://raw.githubusercontent.com/"
    "PAIshanMadusha/crop-recommendation-model/"
    "main/dataset/Crop_recommendation.csv"
)

FEATURES = [
    "N", "P", "K", "temperature",
    "humidity", "ph", "rainfall"
]

# ==========================================
# DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #f5faf5;
}
h1, h2, h3 {
    color: #176b3a;
}
div[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #dcebdc;
}
.stButton button {
    background-color: #218c50;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# LOAD DATASET
# ==========================================

@st.cache_data(ttl=3600)
def load_data():
    df = pd.read_csv(DATA_URL)
    df.columns = df.columns.str.strip().str.lower()

    expected = [
        "n", "p", "k", "temperature",
        "humidity", "ph", "rainfall", "label"
    ]

    if not all(col in df.columns for col in expected):
        raise ValueError("Dataset columns are incorrect.")

    df = df[expected].dropna()
    return df


# ==========================================
# TRAIN MACHINE LEARNING MODEL
# ==========================================

@st.cache_resource
def train_model():
    df = load_data()

    X = df[FEATURES]
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        max_depth=15
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    # Train final model on all available records
    model.fit(X, y)

    return model, accuracy, df


# ==========================================
# LOAD APPLICATION DATA
# ==========================================

st.sidebar.title("🌱 Smart Farming")
st.sidebar.caption("Intelligent Agriculture Assistant")

try:
    with st.spinner("Loading agricultural dataset and training AI..."):
        model, accuracy, df = train_model()

    st.sidebar.success("AI Model Ready")

except Exception as error:
    st.error("Could not load the crop dataset.")
    st.write("Please check your internet connection.")
    st.code(str(error))
    st.stop()


# ==========================================
# NAVIGATION
# ==========================================

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "🏠 Dashboard",
        "🌾 Crop Recommendation",
        "🧪 Soil Analysis",
        "🌦️ Weather Advice",
        "📚 Crop Library",
        "ℹ️ About Project"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Smart Agriculture for a Better Future 🌍")


# ==========================================
# DASHBOARD
# ==========================================

if page == "🏠 Dashboard":

    st.title("🌱 Smart Farming Assistant")
    st.subheader("Welcome to the Future of Agriculture!")

    st.write(
        "An intelligent educational application that uses "
        "Machine Learning to help understand crop selection, "
        "soil conditions and weather."
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Dataset Records", f"{len(df):,}")
    c2.metric("Crop Categories", df["label"].nunique())
    c3.metric("Model Test Accuracy", f"{accuracy * 100:.1f}%")

    st.markdown("---")

    st.subheader("🌾 Explore Your Farming Assistant")

    col1, col2 = st.columns(2)

    with col1:
        st.info("🌾 **Crop Recommendation**\n\n"
                "Find a suitable crop using seven agricultural inputs.")

        st.info("🧪 **Soil Analysis**\n\n"
                "Understand soil nutrients and pH.")

        st.info("🌦️ **Weather Advice**\n\n"
                "Check current weather conditions for a city.")

    with col2:
        st.info("📚 **Crop Library**\n\n"
                "Explore the crops included in the dataset.")

        st.info("🧠 **Machine Learning**\n\n"
                "Uses a Random Forest classification model.")

    st.subheader("📊 Crop Distribution")

    crop_counts = df["label"].value_counts()
    st.bar_chart(crop_counts)

    st.caption(
        "Model accuracy is measured on a held-out test portion "
        "of the educational dataset."
    )


# ==========================================
# CROP RECOMMENDATION
# ==========================================

elif page == "🌾 Crop Recommendation":

    st.title("🌾 AI Crop Recommendation")
    st.write(
        "Enter the soil and climate values to predict a suitable crop."
    )

    with st.form("crop_form"):

        col1, col2 = st.columns(2)

        with col1:
            nitrogen = st.number_input(
                "Nitrogen (N)", 0.0, 150.0, 90.0
            )
            phosphorus = st.number_input(
                "Phosphorus (P)", 0.0, 150.0, 42.0
            )
            potassium = st.number_input(
                "Potassium (K)", 0.0, 150.0, 43.0
            )
            temperature = st.number_input(
                "Temperature (°C)", 0.0, 50.0, 25.0
            )

        with col2:
            humidity = st.number_input(
                "Humidity (%)", 0.0, 100.0, 80.0
            )
            ph = st.number_input(
                "Soil pH", 0.0, 14.0, 6.5
            )
            rainfall = st.number_input(
                "Rainfall (mm)", 0.0, 500.0, 200.0
            )

        submitted = st.form_submit_button(
            "🌱 Predict Suitable Crop",
            use_container_width=True
        )

    if submitted:

        input_data = pd.DataFrame(
            [[
                nitrogen,
                phosphorus,
                potassium,
                temperature,
                humidity,
                ph,
                rainfall
            ]],
            columns=FEATURES
        )

        prediction = model.predict(input_data)[0]
        probabilities = model.predict_proba(input_data)[0]

        st.success(
            f"🌾 Recommended crop: {prediction.upper()}"
        )

        st.subheader("Top 3 Model Predictions")

        top_indices = np.argsort(probabilities)[::-1][:3]

        for index in top_indices:
            crop = model.classes_[index]
            confidence = probabilities[index] * 100

            st.write(f"**{crop.title()}** — {confidence:.1f}%")
            st.progress(float(probabilities[index]))

        st.info(
            "This is an educational model prediction, "
            "not a guarantee of crop success. Actual results "
            "depend on local conditions and expert advice."
        )


# ==========================================
# SOIL ANALYSIS
# ==========================================

elif page == "🧪 Soil Analysis":

    st.title("🧪 Soil Analysis")
    st.write("Enter the soil nutrient values for a basic analysis.")

    col1, col2, col3 = st.columns(3)

    with col1:
        n = st.number_input("Nitrogen (N)", 0.0, 150.0, 50.0)

    with col2:
        p = st.number_input("Phosphorus (P)", 0.0, 150.0, 40.0)

    with col3:
        k = st.number_input("Potassium (K)", 0.0, 150.0, 40.0)

    soil_ph = st.slider("Soil pH", 0.0, 14.0, 6.5, 0.1)

    if st.button("Analyze My Soil"):

        st.subheader("Soil Report")

        a, b, c = st.columns(3)

        a.metric("Nitrogen", f"{n:.1f}")
        b.metric("Phosphorus", f"{p:.1f}")
        c.metric("Potassium", f"{k:.1f}")

        st.write(f"**Soil pH:** {soil_ph:.1f}")

        if soil_ph < 5.5:
            st.warning("The soil is acidic.")
        elif soil_ph > 7.5:
            st.warning("The soil is alkaline.")
        else:
            st.success("The soil is in a broadly suitable pH range for many crops.")

        if n < 40:
            st.warning("Nitrogen value is relatively low.")
        else:
            st.success("Nitrogen value is not low in this simple screening.")

        if p < 20:
            st.warning("Phosphorus value is relatively low.")

        if k < 20:
            st.warning("Potassium value is relatively low.")

        st.caption(
            "These are simplified educational indicators. "
            "Laboratory soil testing is needed for reliable nutrient advice."
        )


# ==========================================
# WEATHER ADVICE
# ==========================================

elif page == "🌦️ Weather Advice":

    st.title("🌦️ Live Weather Advice")

    st.write(
        "Enter a city name to retrieve current weather conditions."
    )

    city = st.text_input("Enter city name", "Mumbai")

    if st.button("Check Live Weather"):

        try:
            query = urllib.parse.urlencode({
                "name": city,
                "count": 1,
                "language": "en",
                "format": "json"
            })

            geo_url = (
                "https://geocoding-api.open-meteo.com/v1/search?"
                + query
            )

            with urllib.request.urlopen(geo_url, timeout=15) as response:
                geo = json.loads(response.read().decode())

            if not geo.get("results"):
                st.error("City not found. Please try another name.")
            else:
                place = geo["results"][0]
                latitude = place["latitude"]
                longitude = place["longitude"]

                weather_query = urllib.parse.urlencode({
                    "latitude": latitude,
                    "longitude": longitude,
                    "current": (
                        "temperature_2m,"
                        "relative_humidity_2m,"
                        "precipitation,"
                        "weather_code"
                    ),
                    "timezone": "auto"
                })

                weather_url = (
                    "https://api.open-meteo.com/v1/forecast?"
                    + weather_query
                )

                with urllib.request.urlopen(
                    weather_url, timeout=15
                ) as response:
                    weather = json.loads(
                        response.read().decode()
                    )

                current = weather["current"]

                st.subheader(
                    f"Weather in {place['name']}, "
                    f"{place.get('country', '')}"
                )

                a, b, c = st.columns(3)

                a.metric(
                    "Temperature",
                    f"{current['temperature_2m']} °C"
                )

                b.metric(
                    "Humidity",
                    f"{current['relative_humidity_2m']}%"
                )

                c.metric(
                    "Precipitation",
                    f"{current['precipitation']} mm"
                )

                st.caption(
                    "Live weather data provided by Open-Meteo."
                )

                if current["precipitation"] > 0:
                    st.info(
                        "Precipitation is currently being reported. "
                        "Check field drainage and local forecasts."
                    )
                else:
                    st.info(
                        "No current precipitation is reported. "
                        "Check soil moisture before irrigation."
                    )

                if current["temperature_2m"] > 35:
                    st.warning(
                        "High temperature: monitor crops and soil moisture."
                    )

                elif current["temperature_2m"] < 10:
                    st.warning(
                        "Low temperature: check local crop protection guidance."
                    )

                else:
                    st.success(
                        "Temperature is within a moderate range."
                    )

        except Exception as error:
            st.error("Could not retrieve weather information.")
            st.caption(str(error))


# ==========================================
# CROP LIBRARY
# ==========================================

elif page == "📚 Crop Library":

    st.title("📚 Crop Information Library")

    crops = sorted(df["label"].unique())

    selected_crop = st.selectbox(
        "Select a crop",
        crops
    )

    crop_data = df[df["label"] == selected_crop]

    st.subheader(selected_crop.title())

    st.metric(
        "Dataset Samples",
        len(crop_data)
    )

    st.write("### Average Agricultural Conditions")

    averages = crop_data[FEATURES].mean().round(2)

    for feature, value in averages.items():
        st.write(f"**{feature.upper()}**: {value}")

    st.write("### Sample Dataset Records")

    st.dataframe(
        crop_data.head(10),
        use_container_width=True
    )

    st.caption(
        "These values describe the training dataset. "
        "They are not universal requirements for every farm."
    )


# ==========================================
# ABOUT PROJECT
# ==========================================

elif page == "ℹ️ About Project":

    st.title("ℹ️ About Smart Farming Assistant")

    st.subheader("🌱 Project Overview")

    st.write("""
    Smart Farming Assistant is an educational data-science
    project designed to demonstrate how machine learning
    can support agricultural decision-making.

    The application uses soil nutrients and climate information
    to predict a suitable crop from a sample dataset.
    """)

    st.subheader("🧠 Technology Used")

    technologies = [
        "Python",
        "Streamlit",
        "Pandas",
        "NumPy",
        "Scikit-learn",
        "Random Forest Machine Learning",
        "Open-Meteo Weather API"
    ]

    for technology in technologies:
        st.write("✅", technology)

    st.subheader("📊 Machine Learning Information")

    st.write(f"Training dataset records: {len(df)}")
    st.write(f"Crop categories: {df['label'].nunique()}")
    st.write(f"Test accuracy: {accuracy * 100:.2f}%")

    st.subheader("🎯 Project Objectives")

    st.write("""
    1. Demonstrate machine learning in agriculture.
    2. Understand soil nutrient information.
    3. Explore crop recommendation.
    4. Display live weather information.
    5. Promote data-driven farming education.
    """)

    st.success(
        "Smart Agriculture for a Better Future! 🌍"
    )

    st.caption(
        "Educational school science exhibition project. "
        "Predictions should not replace local agricultural expertise."
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    "<center>🌱 Smart Farming Assistant | "
    "AI Agriculture Science Project</center>",
    unsafe_allow_html=True
)
