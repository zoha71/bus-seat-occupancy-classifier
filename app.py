import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Bus Occupancy", layout="centered")

BUS_LOOKUP = {'Low': 1, 'Medium': 2, 'High': 3}

@st.cache_resource
def load_model():
    return joblib.load('bus_model.pkl')

model = load_model()

st.title("Bus Occupancy Classifier")
st.caption("Plan the right number of buses for each trip")

with st.container(border=True):
    st.subheader("Trip details")
    col1, col2 = st.columns(2)
    with col1:
        route = st.selectbox("Route type", ['Main', 'Feeder', 'Express'])
    with col2:
        day = st.selectbox("Day type", ['Weekday', 'Weekend', 'Holiday'])

    hour = st.slider("Hour of day (24-hour)", 5, 23, 9)

    col3, col4 = st.columns(2)
    with col3:
        festival = st.checkbox("Festival day")
    with col4:
        rain = st.checkbox("Raining")

    clicked = st.button("Predict occupancy", type="primary")

if clicked:
    trip = pd.DataFrame([{
        'route_type': route,
        'hour': hour,
        'day_type': day,
        'festival_flag': int(festival),
        'rain_flag': int(rain)
    }])

    level = model.predict(trip)[0]
    buses = BUS_LOOKUP[level]

    with st.container(border=True):
        st.subheader("Result")
        col5, col6 = st.columns(2)
        col5.metric("Occupancy level", level)
        col6.metric("Buses to run", buses)

        show = {'Low': st.success, 'Medium': st.warning, 'High': st.error}
        advice = {
            'Low': "Regular service is enough.",
            'Medium': "Add one extra bus.",
            'High': "Heavy crowd expected. Add two extra buses."
        }
        show[level](advice[level])

    st.write("**Model confidence**")
    probs = pd.Series(model.predict_proba(trip)[0], index=model.classes_)
    st.bar_chart(probs[['Low', 'Medium', 'High']])