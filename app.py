import streamlit as st
import pandas as pd
import os

# Page configuration
st.set_page_config(page_title="Raasta Republic Survey", layout="centered", initial_sidebar_state="collapsed")

# 🔒 HIDDEN TRICK: Inject Custom CSS to completely hide the sidebar navigation from respondents
st.markdown(
    """
    <style>
        [data-testid="stSidebar"] {
            display: none;
        }
        [data-testid="collapsedControl"] {
            display: none;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# File path for persistent storage
DATA_FILE = "survey_results.csv"

st.title("📋 Raasta Republic POC Validation Survey")
st.markdown("Please fill out this short survey to help us validate our concept.")
st.markdown("---")

with st.form(key="survey_form", clear_on_submit=True):
    
    # Q1: Barriers
    st.markdown("**1. What is your primary barrier when planning an outdoor road trip or camping experience? (Select all that apply)**")
    b1 = st.checkbox("I don't have a specialized 4x4 or off-road vehicle.")
    b2 = st.checkbox("Planning logistics, routes, and finding safe, vetted campsites takes too much time.")
    b3 = st.checkbox("Unpredictable weather and safety/breakdown risks in remote areas.")
    b4 = st.checkbox("Finding premium, genuinely pet-friendly accommodations/campsites.")
    b5 = st.checkbox("I want to bring my elderly family members, but the terrain/transit is too harsh for them.")
    
    # Q2: Duration
    st.markdown("**2. What is your ideal trip duration for a curated vehicle convoy experience?**")
    q2 = st.radio("Select one:", [
        "Short-haul: Quick 1–2 day weekend resets (within 200 km of the city).",
        "Long-haul: Extended 4–7 day multi-state frontier expeditions.",
        "I am equally interested in both depending on the season."
    ], index=None)
    
    # Q3: Safety Impact
    st.markdown("**3. If an experienced team provided live app-based vehicle tracking, predictive AI weather routing, and certified safety marshals, how much would that impact your willingness to explore difficult terrains?**")
    q3 = st.radio("Select impact level:", [
        "High Impact: I’d travel to places I usually avoid.",
        "Medium Impact: It gives me peace of mind, but I'd still be cautious.",
        "Low Impact: I am comfortable navigating remote terrains entirely on my own."
    ], index=None)
    
    # Q4: Travel Preference
    st.markdown("**4. How do you prefer to travel on a structured road trip?**")
    q4 = st.radio("Select preference:", [
        "Driving my own standard passenger car (Hatchback/Sedan/Crossover/SUV).",
        "Sitting back in a premium, ultra-comfortable managed group mini-bus (ideal for low-stress or elderly pilgrimage tracks).",
        "A mix of both depending on the nature of the trip."
    ], index=None)
    
    # Q5: Weekend Budget
    st.markdown("**5. On a fully managed weekend trip, what per-person budget feels reasonable to you?**")
    q5 = st.radio("Select weekend budget:", ["₹3,000 – ₹5,000 per day", "₹5,000 – ₹8,000 per day", "₹8,000+ per day"], index=None)
    
    # Q6: Pets
    st.markdown("**6. How important is it to you that an adventure trip explicitly curates premium options for your pets?**")
    q6 = st.radio("Select pet priority:", [
        "Non-negotiable: I only travel if my pet is welcomed as a full passenger.",
        "Nice to have: I'd prefer it, but it doesn't stop me from traveling.",
        "Not applicable: I do not travel with pets."
    ], index=None)
    
    # Q7: Tech-enabled interest
    st.markdown("**7. Imagine a trip where you can drive at your own independent pace but still have a tech-enabled safety net (mechanics, medical aid) monitoring you via an app. Rate your interest level:**")
    q7 = st.radio("Select interest score:", [
        "1 – Not interested at all (Prefer completely solo or completely rigid tour packages)",
        "2 – Moderately interested",
        "3 – Extremely interested (This is exactly how I want to explore)"
    ], index=None)
    
    # Q8: Long Trip Budget
    st.markdown("**8. On a fully managed long road trip, what per-person budget feels reasonable to you? (Vehicle/fuel costs born by you)**")
    q8 = st.radio("Select long trip budget:", ["₹3,000 – ₹5,000 per day", "₹5,000 – ₹8,000 per day", "₹8,000+ per day"], index=None)
    
    # Open-ended
    st.markdown("**9. Open-Ended: What does a perfect 'digital detox' or 'off-grid' weekend look like to you?**")
    q9 = st.text_area("Describe the environment and vibe:", placeholder="Type here...", key="open_ended_input")
    
    submit = st.form_submit_button("Submit Response")
    
    if submit:
        if not all([q2, q3, q4, q5, q6, q7, q8]):
            st.error("⚠️ Please answer all multiple-choice questions before submitting.")
        else:
            barriers_count = sum([b1, b2, b3, b4, b5])
            
            pmf_score = 0
            if "High Impact" in q3: pmf_score += 40
            if "Medium Impact" in q3: pmf_score += 20
            if "3 – Extremely interested" in q7: pmf_score += 40
            if "2 – Moderately interested" in q7: pmf_score += 20
            if barriers_count >= 2: pmf_score += 20
            pmf_score = min(pmf_score, 100)
            
            new_response = {
                "Q2_Duration": q2.split(":")[0],
                "Q3_Impact": q3.split(":")[0],
                "Q5_Weekend_Budget": q5,
                "Q7_Interest": q7[:1],
                "Q8_Long_Budget": q8,
                "PMF_Score": pmf_score
            }
            
            new_df = pd.DataFrame([new_response])
            try:
                file_exists = os.path.exists(DATA_FILE)
                new_df.to_csv(DATA_FILE, mode='a', header=not file_exists, index=False)
                # Success message updated so it doesn't give away the dashboard's existence to users
                st.success("🎉 Thank you! Your response has been recorded successfully.")
            except Exception as e:
                st.error(f"Error saving your response: {e}")