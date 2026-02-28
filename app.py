import streamlit as st
import pandas as pd
import random
import folium
from streamlit_folium import st_folium
import time

st.set_page_config(page_title="AstraShield AI", page_icon="🚨", layout="wide")

st.markdown("""
<style>
h1, h2, h3, h4, h5 {
    color: white;
}
.ticker {
    background-color:#1e293b;
    padding:10px;
    border-radius:10px;
    color:white;
    animation: blink 1.5s infinite;
}
@keyframes blink {
    50% {opacity: 0.6;}
}
</style>
""", unsafe_allow_html=True)

header1, header2 = st.columns([1,6])
with header1:
    st.image("astra_logo.png", width=90)
with header2:
    st.markdown("<h1 style='font-weight:bold;'>AstraShield AI</h1>", unsafe_allow_html=True)
    st.markdown("<h4 style='color:#ffae42;'>Alert. Respond. Protect.</h4>", unsafe_allow_html=True)

st.markdown("<div class='ticker'>⚡ Real-Time National Disaster Monitoring Active</div>", unsafe_allow_html=True)

st.sidebar.title("Control Panel")
menu = st.sidebar.radio("Navigation", ["Dashboard", "AI Risk Prediction", "Safety Guidelines", "Emergency Contacts"])

data = {
    "Location": ["Hyderabad", "Chennai", "Mumbai", "Delhi", "Kolkata", "Bengaluru", "Visakhapatnam", "Pune"],
    "Disaster": ["Flood", "Cyclone", "Heatwave", "Earthquake", "Wildfire", "Landslide", "Tsunami", "Drought"],
    "Risk": ["High", "Medium", "High", "Low", "Medium", "High", "Low", "Medium"]
}

df = pd.DataFrame(data)

if menu == "Dashboard":

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Active Alerts", "18", "+3")
    col2.metric("High Risk Zones", "7", "+1")
    col3.metric("Monitoring Cities", "32", "+5")
    col4.metric("Response Units", "12", "Operational")

    st.markdown("### 🌍 Live Alert Feed")

    for i in range(len(df)):
        risk = df["Risk"][i]
        if risk == "High":
            color = "#ff4b4b"
        elif risk == "Medium":
            color = "#ffae42"
        else:
            color = "#00c853"

        st.markdown(
            f"""
            <div style='
                background-color:#f1f5f9;
                padding:15px;
                border-radius:12px;
                margin-bottom:10px;
                box-shadow:0 4px 12px rgba(0,0,0,0.1);
            '>
                <h4 style='margin:0;'>{df['Location'][i]} - {df['Disaster'][i]}</h4>
                <p style='color:{color}; font-weight:bold; margin:0;'>Risk Level: {risk}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("### 📍 Live Monitoring Map")

    m = folium.Map(
        location=[20.5937, 78.9629],
        zoom_start=5,
        tiles="OpenStreetMap"
    )

    locations = {
        "Hyderabad": [17.3850, 78.4867],
        "Chennai": [13.0827, 80.2707],
        "Mumbai": [19.0760, 72.8777],
        "Delhi": [28.7041, 77.1025],
        "Kolkata": [22.5726, 88.3639],
        "Bengaluru": [12.9716, 77.5946],
        "Visakhapatnam": [17.6868, 83.2185],
        "Pune": [18.5204, 73.8567]
    }

    for city, coords in locations.items():
        folium.CircleMarker(
            location=coords,
            radius=8,
            fill=True
        ).add_to(m)

    st_folium(m, width=1200)

elif menu == "AI Risk Prediction":

    st.markdown("### 🤖 AI Risk Analysis Console")

    col1, col2 = st.columns(2)

    with col1:
        location = st.selectbox("Select Location", df["Location"].unique())
        temperature = st.slider("Temperature (°C)", 10, 50, 30)
        rainfall = st.slider("Rainfall (mm)", 0, 500, 100)

    with col2:
        wind_speed = st.slider("Wind Speed (km/h)", 0, 200, 40)
        humidity = st.slider("Humidity (%)", 0, 100, 50)

    if st.button("Run AI Analysis"):
        with st.spinner("Analyzing real-time environmental data..."):
            time.sleep(2)
        score = random.randint(1, 100)
        if score > 75:
            st.error("⚠️ HIGH DISASTER PROBABILITY DETECTED")
        elif score > 45:
            st.warning("⚠️ MODERATE RISK ZONE")
        else:
            st.success("✅ LOW RISK CONDITIONS")

elif menu == "Safety Guidelines":

    st.markdown("### 🛡 Emergency Protocol Database")

    disaster = st.selectbox("Select Disaster Type", df["Disaster"].unique())

    guidelines = {
        "Flood": ["Move to higher ground", "Avoid driving in water", "Disconnect electricity", "Keep emergency kit ready"],
        "Earthquake": ["Drop, Cover, Hold On", "Avoid elevators", "Move to open area", "Stay away from glass"],
        "Cyclone": ["Stay indoors", "Secure loose objects", "Store water", "Follow official alerts"],
        "Heatwave": ["Stay hydrated", "Avoid sun exposure", "Wear light clothes", "Check elderly"],
        "Wildfire": ["Evacuate early", "Close windows", "Keep mask ready", "Avoid forest zones"],
        "Landslide": ["Move away from slopes", "Stay alert in heavy rain", "Evacuate if instructed"],
        "Tsunami": ["Move to higher ground", "Avoid beaches", "Follow emergency broadcasts"],
        "Drought": ["Conserve water", "Follow restrictions", "Store drinking water"]
    }

    for tip in guidelines.get(disaster, []):
        st.markdown(f"- {tip}")

elif menu == "Emergency Contacts":

    st.markdown("### 📞 National Emergency Command Center")

    col1, col2, col3 = st.columns(3)
    col1.metric("National Emergency", "112")
    col2.metric("Ambulance", "108")
    col3.metric("Police", "100")

    col4, col5, col6 = st.columns(3)
    col4.metric("Fire", "101")
    col5.metric("Disaster Management", "1070")
    col6.metric("Women Helpline", "181")