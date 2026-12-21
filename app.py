
import streamlit as st
import pandas as pd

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
</style>
""", unsafe_allow_html=True)

# Crop information database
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

# Navigation
st.sidebar.title("🌱 Smart Farming")
st.sidebar.caption("Intelligent Agriculture Assistant")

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

st.sidebar.divider()
st.sidebar.success("Smart Agriculture for a Better Future")

# Dashboard
if page == "🏠 Dashboard":

    st.title("🌱 Smart Farming Assistant")
    st.subheader("Welcome to the Future of Agriculture!")
    st.write(
        "An educational application that helps farmers "
        "understand crop selection, soil conditions and weather."
    )

    st.image(
        "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1200",
        use_container_width=True
    )

    st.markdown("## Our Features")

    c1, c2 = st.columns(2)

    with c1:
        st.info("🌾 **Crop Recommendation**\n\nFind suitable crops using soil and environmental information.")

        st.info("🧪 **Soil Analysis**\n\nUnderstand soil pH and soil suitability.")

    with c2:
        st.info("🌦️ **Weather Advice**\n\nGet general farming suggestions based on weather conditions.")

        st.info("📚 **Crop Library**\n\nExplore information about different crops.")

    st.markdown("---")
    st.subheader("Our Mission")
    st.write(
        "To demonstrate how data science can support "
        "agriculture and help farmers make informed decisions."
    )

# Crop recommendation
elif page == "🌾 Crop Recommendation":

    st.title("🌾 Smart Crop Recommendation")
    st.write("Enter your farm conditions to receive a crop suggestion.")

    col1, col2 = st.columns(2)

    with col1:
        nitrogen = st.number_input(
            "Nitrogen (N)",
            min_value=0,
            max_value=200,
            value=50
        )

        phosphorus = st.number_input(
            "Phosphorus (P)",
            min_value=0,
            max_value=200,
            value=40
        )

        potassium = st.number_input(
            "Potassium (K)",
            min_value=0,
            max_value=200,
            value=40
        )

    with col2:
        ph = st.slider(
            "Soil pH",
            min_value=0.0,
            max_value=14.0,
            value=6.5,
            step=0.1
        )

        rainfall = st.number_input(
            "Rainfall (mm)",
            min_value=0,
            max_value=3000,
            value=800
        )

        temperature = st.number_input(
            "Temperature (°C)",
            min_value=0.0,
            max_value=50.0,
            value=25.0
        )

    if st.button("🔍 Recommend My Crop", use_container_width=True):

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
            st.warning(
                "Your soil pH is outside the preferred range "
                "for many crops. Consider a proper soil test."
            )

        if recommendations:

            st.success("Your suggested crops:")

            for crop in recommendations:
                st.markdown(f"### 🌱 {crop}")
                st.write(crops[crop]["description"])

        else:
            st.warning(
                "No suitable crop was identified by these simple rules. "
                "Please consult a local agricultural expert."
            )

        st.caption(
            "Educational demonstration only. These suggestions are "
            "rule-based, not predictions from a trained ML model."
        )

# Soil analysis
elif page == "🧪 Soil Analysis":

    st.title("🧪 Soil Analysis")

    st.write("Enter your soil pH to understand its general condition.")

    soil_ph = st.slider(
        "Select Soil pH",
        0.0, 14.0, 6.5, 0.1
    )

    if st.button("Analyze Soil", use_container_width=True):

        if soil_ph < 5.5:
            st.warning("Your soil is strongly acidic or acidic.")
            st.write("Some crops may have difficulty growing.")

        elif soil_ph <= 7.5:
            st.success("Your soil is slightly acidic to neutral.")
            st.write("This pH range is suitable for many crops.")

        elif soil_ph <= 8.5:
            st.info("Your soil is alkaline.")
            st.write("Check crop-specific pH requirements.")

        else:
            st.warning("Your soil is strongly alkaline.")

    st.markdown("---")
    st.subheader("Understanding Soil pH")

    st.write("""
    - pH below 7: Acidic soil
    - pH equal to 7: Neutral soil
    - pH above 7: Alkaline soil
    """)

    st.caption("A pH reading alone cannot determine overall soil fertility.")

# Weather advice
elif page == "🌦️ Weather Advice":

    st.title("🌦️ Weather-Based Farming Advice")

    st.write("Select the current weather conditions.")

    temperature = st.slider(
        "Temperature (°C)", 0, 50, 28
    )

    rainfall = st.slider(
        "Rainfall (mm)", 0, 300, 50
    )

    humidity = st.slider(
        "Humidity (%)", 0, 100, 60
    )

    if st.button("Get Farming Advice", use_container_width=True):

        st.subheader("Your Farming Advice")

        if temperature > 35:
            st.warning("High temperature: Monitor crops for heat stress.")

        elif temperature < 15:
            st.info("Cool conditions: Check whether your crops suit this temperature.")

        else:
            st.success("Temperature is moderate.")

        if rainfall < 20:
            st.warning("Low rainfall: Monitor soil moisture and irrigation needs.")

        elif rainfall > 150:
            st.warning("Heavy rainfall: Check field drainage.")

        else:
            st.success("Rainfall is moderate.")

        if humidity > 80:
            st.info("High humidity: Monitor crops for fungal diseases.")

        else:
            st.info("Continue monitoring crop and soil conditions.")

    st.caption(
        "These are general educational suggestions, not live weather forecasts."
    )

# Crop library
elif page == "📚 Crop Library":

    st.title("📚 Crop Information Library")

    selected_crop = st.selectbox(
        "Choose a crop",
        list(crops.keys())
    )

    data = crops[selected_crop]

    st.subheader("🌱 " + selected_crop)

    st.success(data["description"])

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Preferred pH", data["ph"])
        st.metric("Water Requirement", data["water"])

    with col2:
        st.metric("Suitable Soil", data["soil"])
        st.metric("Growing Season", data["season"])

    st.markdown("---")

    st.subheader("All Available Crops")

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

    st.dataframe(df, use_container_width=True, hide_index=True)

# About
elif page == "ℹ️ About Project":

    st.title("ℹ️ About Our Project")

    st.subheader("Smart Farming Assistant")

    st.write("""
    Smart Farming Assistant is a school science exhibition project
    demonstrating how Python and data science concepts can help
    improve agricultural decision-making.
    """)

    st.markdown("### Technologies Used")

    st.write("""
    - Python: Main programming language
    - Streamlit: Web application development
    - Pandas: Data organisation and display
    - Rule-based logic: Demonstration of crop recommendations
    """)

    st.markdown("### Project Objectives")

    st.write("""
    1. Demonstrate the use of technology in agriculture.
    2. Explain the importance of soil and weather conditions.
    3. Demonstrate how input data can produce useful suggestions.
    4. Encourage smart and sustainable farming.
    """)

    st.markdown("---")

    st.success("🌱 Smart Farming Today, Better Harvest Tomorrow!")

    st.caption(
        "Developed as an educational science exhibition project."
    )

st.sidebar.divider()
st.sidebar.caption("© Smart Farming Assistant | Educational Project")

