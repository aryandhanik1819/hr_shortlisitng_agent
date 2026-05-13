import streamlit as st
import os
import pandas as pd

from utils.parser import extract_text_from_pdf
from utils.embeddings import calculate_similarity
from utils.scorer import generate_scores
from utils.report import save_report

# Page Config
st.set_page_config(
    page_title="AI HR Resume Shortlisting Agent",
    layout="wide"
)

# Title
st.title("AI HR Resume Shortlisting Agent")

st.write(
    "Upload a Job Description and candidate resumes "
    "to generate AI-based shortlisting."
)

# Job Description Input
jd = st.text_area(
    "Paste Job Description",
    height=250
)

# Resume Upload
uploaded_files = st.file_uploader(
    "Upload Resumes (PDF)",
    type=["pdf"],
    accept_multiple_files=True
)

# Evaluate Button
if st.button("Evaluate Candidates"):

    # Validation
    if not jd:
        st.warning("Please enter a Job Description.")
        st.stop()

    if not uploaded_files:
        st.warning("Please upload at least one resume.")
        st.stop()

    results = []

    # Create folders if not exist
    os.makedirs("resumes", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)

    # Process each resume
    for file in uploaded_files:

        file_path = os.path.join(
            "resumes",
            file.name
        )

        # Save uploaded resume
        with open(file_path, "wb") as f:
            f.write(file.getbuffer())

        # Extract resume text
        resume_text = extract_text_from_pdf(file_path)

        # Calculate semantic similarity
        similarity = calculate_similarity(
            jd,
            resume_text
        )

        # Generate scores
        scores = generate_scores(similarity)

        # Store results
        results.append({
            "Candidate": file.name,
            **scores
        })

    # Create DataFrame
    df = pd.DataFrame(results)

    # Sort by score
    df = df.sort_values(
        by="Total Score",
        ascending=False
    )

    # Display Results
    st.subheader("Candidate Rankings")

    st.dataframe(df)

    # Ranking Chart
    st.subheader("Candidate Score Comparison")

    st.bar_chart(
        df.set_index("Candidate")["Total Score"]
    )

    # Top Candidate
    top_candidate = df.iloc[0]

    st.success(
        f"Top Candidate: "
        f"{top_candidate['Candidate']} "
        f"({top_candidate['Total Score']}%)"
    )

    # Save report
    report_path = save_report(df)

    # Download button
    with open(report_path, "rb") as file:

        st.download_button(
            label="Download Shortlist Report",
            data=file,
            file_name="shortlist_report.csv",
            mime="text/csv"
        )

    st.success("Shortlisting Completed Successfully!")