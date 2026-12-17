"""A foreign-owned ride-hailing platform in a dual economy (Streamlit app, WP11)

Run locally:   streamlit run apps/ride_hailing/app.py
Streamlit Community Cloud: main file path = apps/ride_hailing/app.py
"""
import streamlit as st

st.set_page_config(page_title="Ride-hailing platform: model and evidence", page_icon="🚕", layout="wide")

pages = {
    "Overview": [st.Page("views/home.py", title="Main results", default=True)],
    "The model": [
        st.Page("views/model.py", title="1. Development variables by shock", url_path="model"),
        st.Page("views/size.py", title="2. Size of the platform", url_path="size"),
        st.Page("views/policy.py", title="3. Ownership, commission and taxes", url_path="policy"),
    ],
    "The evidence": [
        st.Page("views/effects.py", title="4. Effects of entry in Mexican cities", url_path="effects"),
        st.Page("views/origins.py", title="5. Where new drivers came from", url_path="origins"),
        st.Page("views/cities.py", title="6. Entry dates and city estimates", url_path="cities"),
        st.Page("views/maps.py", title="7. Maps and checks of space", url_path="maps"),
        st.Page("views/mexico_city.py", title="8. App taxis in Mexico City", url_path="mexico-city"),
    ],
    "Method": [st.Page("views/data.py", title="Data, method and limits", url_path="data")],
}
st.navigation(pages).run()
