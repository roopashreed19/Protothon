import streamlit as st
from utils import extract_text_from_pdf
from engine import get_match_results

st.set_page_config(page_title="AI Competency Matcher",layout="wide")
st.title("AI-Based Competency Matching Engine")
st.subheader("Replace manual filtering with Semantic AI Analysis")

with st.sidebar:
    st.info("The engine evaluates projects and skills to generate a Match Probability Score.")

col1,col2=st.columns(2)

with col1:
    jd_input=st.text_area("Paste Job Description(JD)",height=250)
    resume_file=st.file_uploader("Upload Student Resume (PDF)", type="pdf")

if st.button("Generate Match Score"):
    with st.spinner("AI is evaluating competencies..."):
        resume_text = extract_text_from_pdf(resume_file)
        results=get_match_results(resume_text,jd_input)

    with col2:
        st.metric("Match Probability Score",f"{results['score']}%")
        st.progress(results['score']/100)

        st.write("Matched Competencies")
        st.write(", ".join(results['matched_skills']))

        st.write("Skill Gaps")
        st.write(", ".join(results['missing_skills']))

        st.info(f"Analysis: {results['summary']}")

else:
        st.error("Please provide both a JD and a Resume.")