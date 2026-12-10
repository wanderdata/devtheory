"""Productive development policy initiatives in the Caribbean: a first inventory (Streamlit app).

Run locally:   streamlit run apps/carib_pdp/app.py
Streamlit Community Cloud: main file path = apps/carib_pdp/app.py
"""
import streamlit as st


st.set_page_config(page_title="Caribbean PDP inventory", page_icon="📋", layout="wide")

pages = {
    "Overview": [st.Page("views/findings.py", title="Six findings", default=True),
                 st.Page("views/home.py", title="The inventory at a glance", url_path="glance")],
    "Results": [
        st.Page("views/mix.py", title="Fields of action and instruments", url_path="mix"),
        st.Page("views/finance.py", title="Sources of finance", url_path="finance"),
        st.Page("views/institutions.py", title="Institutions and information", url_path="institutions"),
        st.Page("views/explorer.py", title="Initiative explorer", url_path="explorer"),
    ],
    "Method": [st.Page("views/data.py", title="Data and method", url_path="data")],
}
st.navigation(pages).run()
