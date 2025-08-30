import streamlit as st
st.write("COMMON")
def get_chart_5130(use_container_width: bool,name:str):
    import altair as alt
    import pandas as pd
    import data
    name = name.lower()
    demo = data.disease_data[name]
    a = demo['symptoms']
    b = demo['percentages']
    
    source = pd.DataFrame({
        'Symptoms': a,
        'Symptom Certainity': b
    })

    chart = alt.Chart(source).mark_bar().encode(
        x='Symptoms',
        y='Symptom Certainity'
    )
    st.altair_chart(chart, theme="streamlit", use_container_width=True)
   
       

