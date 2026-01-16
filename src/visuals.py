import pandas as pd
import streamlit as st


def render_lab_chart(findings):
    df = pd.DataFrame(findings)

    st.bar_chart(
        data=df.set_index("test")["value"]
    )
