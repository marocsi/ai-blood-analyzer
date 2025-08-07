
import streamlit as st

st.set_page_config(page_title="AI Blood Test Analyzer", page_icon="🧪")

st.title("🧬 AI Blood Test Analyzer")
st.write("Enter your blood test values below. The AI will analyze them and give you an interpretation.")

# User input
hemoglobin = st.number_input("Hemoglobin (g/dL)", 0.0, 25.0, step=0.1)
wbc = st.number_input("White Blood Cells (WBC) (/µL)", 0.0, 20000.0, step=100.0)
platelets = st.number_input("Platelets (/µL)", 0.0, 1000000.0, step=1000.0)
glucose = st.number_input("Glucose (mg/dL)", 0.0, 500.0, step=1.0)

# Function to simulate AI-based interpretation
def analyze_blood_test(hb, wbc, plts, glu):
    results = []
    if hb < 12.0:
        results.append("🔴 Hemoglobin is low – possible anemia.")
    elif hb > 16.5:
        results.append("🟥 Hemoglobin is high – could indicate dehydration or other issues.")
    else:
        results.append("✅ Hemoglobin is in the normal range.")

    if wbc < 4000:
        results.append("🔵 WBC is low – may suggest immune suppression.")
    elif wbc > 11000:
        results.append("🟠 WBC is high – possible infection or inflammation.")
    else:
        results.append("✅ WBC is in the normal range.")

    if plts < 150000:
        results.append("⚠️ Platelets are low – risk of bleeding.")
    elif plts > 450000:
        results.append("⚠️ Platelets are high – may be related to inflammation.")
    else:
        results.append("✅ Platelet count is normal.")

    if glu < 70:
        results.append("🔵 Glucose is low – hypoglycemia.")
    elif glu > 140:
        results.append("🟥 Glucose is high – possible diabetes.")
    else:
        results.append("✅ Glucose level is normal.")

    return "\n".join(results)

# Button to analyze
if st.button("Analyze"):
    st.subheader("🧠 AI Interpretation:")
    st.text(analyze_blood_test(hemoglobin, wbc, platelets, glucose))
