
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
# ==========================================

st.set_page_config(
    page_title="Smart Farming Assistant",
    page_icon="🌱",
    layout="wide"
)

# ==========================================
# SETTINGS
# ==========================================

DATA_URL = (
    "https://raw.githubusercontent.com/"
    "PAIshanMadusha/crop-recommendation-model/"
    "main/dataset/Crop_recommendation.csv"
)

FEATURES = [
    "n", "p", "k", "temperature",
    "humidity", "ph", "rainfall"
]

# ==========================================
# PROFESSIONAL DESIGN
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
    background-color: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #dcebdc;
}
.stButton button {
    background-color: #218c50;
    color: white;
    border-radius: 9px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# LOAD CROP DATASET
# ==========================================

@st.cache_data(ttl=3600)
def load_data():

    df = pd.read_csv(DATA_URL)

    # Convert every column name to lowercase
    df.columns = df.columns.str.strip().str.lower()

    expected = [
        "n", "p", "k", "temperature",
        "humidity", "ph", "rainfall", "label"
    ]

    missing = [
        column for column in expected
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Dataset is missing these columns: {missing}"
        )

    df = df[expected].copy()

    for column in expected[:-1]:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

    df = df.dropna()

    if df.empty:
        raise ValueError("The crop dataset is empty.")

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

    accuracy = accuracy_score(
        y_test,
        predictions
    )

    # Train the final model using all dataset records
    model.fit(X, y)

    return model, accuracy, df


# ==========================================
# START APPLICATION
# ==========================================

st.sidebar.title("🌱 Smart Farming")
st.sidebar.caption("Intelligent Agriculture Assistant")

try:

    with st.spinner(
        "Loading agricultural data and training AI model..."
    ):
        model, accuracy, df = train_model()

    st.sidebar.success("AI Model Ready")

except Exception as error:

    st.error("Could not load the crop dataset.")
    st.write(
        "Please check your internet connection "
        "and try refreshing the application."
    )
    st.code(str(error))
    st.stop()


# ==========================================
# MAIN MENU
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
st.sidebar.caption(
    "Smart Agriculture for a Better Future 🌍"
)


# ==========================================
# 1. DASHBOARD
# ==========================================

if page == "🏠 Dashboard":

    st.title("🌱 Smart Farming Assistant")

    st.subheader(
        "Welcome to the Future of Agriculture!"
    )

    st.write("""
    An educational application that demonstrates how
    Machine Learning can help with crop selection,
    soil analysis and weather information.
    """)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Dataset Records",
        f"{len(df):,}"
    )

    col2.metric(
        "Crop Categories",
        df["label"].nunique()
    )

    col3.metric(
        "AI Test Accuracy",
        f"{accuracy * 100:.1f}%"
    )

    st.markdown("---")

    st.subheader("Explore Smart Farming")

    left, right = st.columns(2)

    with left:

        st.info("""
        🌾 **Crop Recommendation**

        Predict a suitable crop using seven agricultural inputs.
        """)

        st.info("""
        🧪 **Soil Analysis**

        Understand soil nutrients and pH values.
        """)

        st.info("""
        🌦️ **Weather Advice**

        Check current weather information.
        """)

    with right:

        st.info("""
        📚 **Crop Library**

        Explore crops from the training dataset.
        """)

        st.info("""
        🧠 **Machine Learning**

        Uses a Random Forest classification model.
        """)

        st.info("""
        📊 **Data Science**

        Explore crop data and statistics.
        """)

    st.subheader("Crop Distribution")

    crop_counts = df["label"].value_counts()

    st.bar_chart(crop_counts)

    st.caption(
        "Accuracy is calculated using a held-out test dataset."
    )


# ==========================================
# 2. CROP RECOMMENDATION
# ==========================================

elif page == "🌾 Crop Recommendation":

    st.title("🌾 AI Crop Recommendation")

    st.write(
        "Enter the soil and climate information "
        "to receive a machine-learning prediction."
    )

    with st.form("crop_form"):

        col1, col2 = st.columns(2)

        with col1:

            nitrogen = st.number_input(
                "Nitrogen (N)",
                min_value=0.0,
                max_value=150.0,
                value=90.0
            )

            phosphorus = st.number_input(
                "Phosphorus (P)",
                min_value=0.0,
                max_value=150.0,
                value=42.0
            )

            potassium = st.number_input(
                "Potassium (K)",
                min_value=0.0,
                max_value=150.0,
                value=43.0
            )

            temperature = st.number_input(
                "Temperature (°C)",
                min_value=0.0,
                max_value=50.0,
                value=25.0
            )

        with col2:

            humidity = st.number_input(
                "Humidity (%)",
                min_value=0.0,
                max_value=100.0,
                value=80.0
            )

            ph = st.number_input(
                "Soil pH",
                min_value=0.0,
                max_value=14.0,
                value=6.5
            )

            rainfall = st.number_input(
                "Rainfall (mm)",
                min_value=0.0,
                max_value=500.0,
                value=200.0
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

        probabilities = model.predict_proba(
            input_data
        )[0]

        st.success(
            f"🌾 Recommended Crop: {prediction.upper()}"
        )

        st.subheader("Top 3 Model Predictions")

        top_indices = np.argsort(
            probabilities
        )[::-1][:3]

        for index in top_indices:

            crop = model.classes_[index]

            confidence = probabilities[index] * 100

            st.write(
                f"**{crop.title()} — {confidence:.1f}%**"
            )

            st.progress(
                float(probabilities[index])
            )

        st.info("""
        This is an educational machine-learning prediction.
        It does not guarantee crop success. Actual farming
        decisions should also consider local conditions,
        soil tests and agricultural expert advice.
        """)


# ==========================================
# 3. SOIL ANALYSIS
# ==========================================

elif page == "🧪 Soil Analysis":

    st.title("🧪 Soil Analysis")

    st.write(
        "Enter soil nutrient values for a basic educational report."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        n = st.number_input(
            "Nitrogen (N)",
            0.0, 150.0, 50.0,
            key="soil_n"
        )

    with col2:

        p = st.number_input(
            "Phosphorus (P)",
            0.0, 150.0, 40.0,
            key="soil_p"
        )

    with col3:

        k = st.number_input(
            "Potassium (K)",
            0.0, 150.0, 40.0,
            key="soil_k"
        )

    soil_ph = st.slider(
        "Soil pH",
        0.0, 14.0, 6.5,
        key="soil_ph"
    )

    if st.button("Analyze My Soil"):

        st.subheader("Your Soil Report")

        a, b, c = st.columns(3)

        a.metric("Nitrogen", f"{n:.1f}")
        b.metric("Phosphorus", f"{p:.1f}")
        c.metric("Potassium", f"{k:.1f}")

        st.write(f"**Soil pH:** {soil_ph:.1f}")

        if soil_ph < 5.5:

            st.warning("Soil is acidic.")

        elif soil_ph > 7.5:

            st.warning("Soil is alkaline.")

        else:

            st.success(
                "Soil pH is in a broadly suitable range for many crops."
            )

        if n < 40:
            st.warning("Nitrogen value is relatively low.")
        else:
            st.success("Nitrogen value is not low in this screening.")

        if p < 20:
            st.warning("Phosphorus value is relatively low.")

        if k < 20:
            st.warning("Potassium value is relatively low.")

        st.caption(
            "For reliable soil recommendations, use a laboratory soil test."
        )


# ==========================================
# 4. WEATHER ADVICE
# ==========================================

elif page == "🌦️ Weather Advice":

    st.title("🌦️ Live Weather Advice")

    st.write(
        "Enter a city name to check current weather conditions."
    )

    city = st.text_input(
        "Enter City Name",
        "Mumbai"
    )

    if st.button("Check Live Weather"):

        try:

            geo_query = urllib.parse.urlencode({
                "name": city,
                "count": 1,
                "language": "en",
                "format": "json"
            })

            geo_url = (
                "https://geocoding-api.open-meteo.com/v1/search?"
                + geo_query
            )

            with urllib.request.urlopen(
                geo_url,
                timeout=15
            ) as response:

                geo = json.loads(
                    response.read().decode()
                )

            if not geo.get("results"):

                st.error(
                    "City not found. Please enter another city."
                )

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
                    weather_url,
                    timeout=15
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
                    "Weather data provided by Open-Meteo."
                )

                if current["precipitation"] > 0:

                    st.info(
                        "Precipitation is being reported. "
                        "Check field drainage and local forecasts."
                    )

                else:

                    st.info(
                        "No current precipitation is reported. "
                        "Check soil moisture before irrigation."
                    )

                if current["temperature_2m"] > 35:

                    st.warning(
                        "High temperature. Monitor crops and soil moisture."
                    )

                elif current["temperature_2m"] < 10:

                    st.warning(
                        "Low temperature. Check local crop protection advice."
                    )

                else:

                    st.success(
                        "Temperature is within a moderate range."
                    )

        except Exception as error:

            st.error(
                "Could not retrieve weather information."
            )

            st.caption(str(error))


# ==========================================
# 5. CROP LIBRARY
# ==========================================

elif page == "📚 Crop Library":

    st.title("📚 Crop Information Library")

    crops = sorted(
        df["label"].unique()
    )

    selected_crop = st.selectbox(
        "Select a Crop",
        crops
    )

    crop_data = df[
        df["label"] == selected_crop
    ]

    st.subheader(
        selected_crop.title()
    )

    st.metric(
        "Dataset Samples",
        len(crop_data)
    )

    st.write("### Average Agricultural Conditions")

    averages = crop_data[FEATURES].mean().round(2)

    for feature, value in averages.items():

        st.write(
            f"**{feature.upper()}:** {value}"
        )

    st.write("### Sample Dataset Records")

    st.dataframe(
        crop_data.head(10),
        use_container_width=True
    )

    st.caption(
        "These are averages from the training dataset, "
        "not universal crop requirements."
    )


# ==========================================
# 6. ABOUT PROJECT
# ==========================================

elif page == "ℹ️ About Project":

    st.title("ℹ️ About Smart Farming Assistant")

    st.subheader("🌱 Project Overview")

    st.write("""
    Smart Farming Assistant is an educational data-science
    project demonstrating how machine learning can support
    agricultural decision-making.

    It uses soil nutrients and climate information to predict
    suitable crops from a sample agricultural dataset.
    """)

    st.subheader("🧠 Technologies Used")

    technologies = [
        "Python",
        "Streamlit",
        "Pandas",
        "NumPy",
        "Scikit-learn",
        "Random Forest",
        "Open-Meteo Weather API"
    ]

    for technology in technologies:

        st.write("✅", technology)

    st.subheader("📊 Machine Learning Information")

    st.write(
        f"Dataset records: {len(df)}"
    )

    st.write(
        f"Crop categories: {df['label'].nunique()}"
    )

    st.write(
        f"Test accuracy: {accuracy * 100:.2f}%"
    )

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
        "Predictions do not replace agricultural expertise."
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    """
    <center>
    🌱 Smart Farming Assistant |
    AI Agriculture Science Project
    </center>
    """,
    unsafe_allow_html=True
)
