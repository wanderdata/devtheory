"""STI institutions and public budgets: a ministry or a coordinating office? (Streamlit app, WP10)

Run locally:   streamlit run apps/sti_gov/app.py
Streamlit Community Cloud: main file path = apps/sti_gov/app.py
"""
import streamlit as st

st.set_page_config(page_title="STI institutions and budgets", page_icon="🏛️", layout="wide")

pages = {
    "Overview": [st.Page("views/home.py", title="Findings at a glance", default=True)],
    "The evidence": [
        st.Page("views/bodies.py", title="1. Budgets of STI bodies", url_path="bodies"),
        st.Page("views/events.py", title="2. Before and after institutional changes", url_path="events"),
        st.Page("views/rd.py", title="3. Public R&D funding by governance type", url_path="rd"),
        st.Page("views/timeline.py", title="4. Who leads STI policy, and since when", url_path="timeline"),
    ],
    "Method": [st.Page("views/data.py", title="Data, method and caveats", url_path="data")],
}
st.navigation(pages).run()
