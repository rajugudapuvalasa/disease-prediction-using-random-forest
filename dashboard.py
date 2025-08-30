import streamlit as st
import pandas as pd
import plotly.express as px
import data
def plotter(disease_name):
    try:
# Dashboard creation
        st.title(f"Disease Dashboard: {disease_name}")
        st.header("Overview 📖")
        st.write(data.disease_data[disease_name]["overview"])

        st.header("Key Information ℹ️")
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Rarity ⭐")
            st.write(data.disease_data[disease_name]["rarity"].capitalize())
            st.subheader("Spreads By 🦠")
            st.write(data.disease_data[disease_name]["spreads by"])

        with col2:
            st.subheader("Specialists ⚕️")
            for specialist, description in data.disease_data[disease_name]["specialist"].items():
                st.write(f"**{specialist}:** {description[0]}")

        st.header("Symptoms 🤒")
        symptom_data = pd.DataFrame({
                "Symptom": data.disease_data[disease_name]["symptoms"],
                "Occurrence (%)": data.disease_data[disease_name]["percentages"]
            })
        fig_bar = px.bar(symptom_data, x="Symptom", y="Occurrence (%)", color="Occurrence (%)",
                            title="Symptoms and Their Occurrence Percentages")
        st.plotly_chart(fig_bar)
    
        #col3, col4 = st.columns(2)
        #with col3:
        st.header("Symptoms Distribution 📊")
        fig_pie = px.pie(symptom_data, names="Symptom", values="Occurrence (%)", title="Symptoms Distribution")
        st.plotly_chart(fig_pie)
        '''with col4:
            st.header("Symptom Profile 🧬")
            fig_radar = px.line_polar(symptom_data, r="Occurrence (%)", theta="Symptom", line_close=True,
                                    title="Symptom Profile", color_discrete_sequence=["cyan"])
            st.plotly_chart(fig_radar)'''

        # Specialists Expertise Chart
        st.header("Specialists Expertise Distribution ⚕️📈")
        sp = list(data.disease_data[disease_name]["specialist"].values())
        expert = []
        for i in sp:
            expert.append(i[1])
        specialist_data = pd.DataFrame({
            "Specialist": list(data.disease_data[disease_name]["specialist"].keys()),
            "Expertise (%)": expert  # Example data
        })
        fig_specialist = px.bar(specialist_data, x="Specialist", y="Expertise (%)", color="Expertise (%)",
                                title="Specialists Expertise Distribution")
        st.plotly_chart(fig_specialist)

        st.title("Treatments 💉")
        st.write(f"{data.disease_data[disease_name]['treatments'][0]}")
        st.title("Medications 💊")
        treats = list(data.disease_data[disease_name]['treatments'][1])
        for l in treats:
            st.write(f"{l}")
    except KeyError:
        st.title("Disease Not Found!!")


    




