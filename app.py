import streamlit as st
from utils.report_generator import generate_report

st.set_page_config(
    page_title="AI Student Intelligence Platform",
    page_icon="🎓",
    layout="wide"
)
from utils.resume_score import calculate_resume_score
from utils.predictor import predict
from utils.suggestions import generate_suggestions
from utils.charts import create_skill_chart
from utils.report_generator import generate_report

from utils.company import recommend_company




with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.sidebar.title("🎯 Student Inputs")

st.sidebar.info(
    """
Fill student details and click **Predict Placement**.
"""
)



st.markdown(
"""
<div class='main-title'>
🎓 AI Student Intelligence Platform
</div>
""",
unsafe_allow_html=True
)

st.markdown(
"""
<div class='sub-title'>
Machine Learning based Placement Prediction & Career Intelligence System
</div>
""",
unsafe_allow_html=True
)



##st.title("🎓 AI Student Intelligence Platform")
st.subheader("Placement Readiness Prediction System")

st.sidebar.header("Student Details")

role = st.sidebar.selectbox(
    "Target Role",
    [
        "Data Analyst",
        "ML Engineer",
        "Python Developer",
        "AI Engineer"
    ]
)

cgpa = st.sidebar.slider("CGPA", 4.5, 10.0, 7.5)

attendance = st.sidebar.slider("Attendance", 50, 100, 80)

python_score = st.sidebar.slider("Python Score", 0, 100, 70)

sql_score = st.sidebar.slider("SQL Score", 0, 100, 70)

ml_score = st.sidebar.slider("ML Score", 0, 100, 70)

communication_score = st.sidebar.slider("Communication", 0, 100, 70)

projects_count = st.sidebar.slider("Projects", 0, 8, 2)

internship_count = st.sidebar.slider("Internships", 0, 3, 1)

certifications_count = st.sidebar.slider("Certifications", 0, 9, 2)

coding_score = st.sidebar.slider("Coding Score", 0, 100, 70)

if st.sidebar.button("Predict Placement"):

    student = {
        "target_role": role,
        "cgpa": cgpa,
        "attendance": attendance,
        "python_score": python_score,
        "sql_score": sql_score,
        "ml_score": ml_score,
        "communication_score": communication_score,
        "projects_count": projects_count,
        "internship_count": internship_count,
        "certifications_count": certifications_count,
        "coding_score": coding_score,
    }

    prediction, probability = predict(student)



    
    resume_score = calculate_resume_score(student)

    st.markdown("---")
    st.subheader("📄 Resume Score")


    col1, col2 = st.columns([3,1])

    with col1:

        st.metric(
            "Resume Score",
            f"{resume_score}/100"
        )

        st.progress(resume_score/100)

    with col2:

        if resume_score >= 80:
            st.success("Excellent")
        elif resume_score >= 60:
            st.warning("Good")
        else:
            st.error("Needs Improvement")


    companies = recommend_company(probability)

    st.markdown("---")
    st.subheader("🏢 Recommended Companies")

    for company in companies:
        st.write("✅", company)




    generate_report(
    student,
    prediction,
    probability,
    "Student_Report.pdf"
    )  

    
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Placement Probability",
            f"{probability*100:.1f}%"
        )

    with col2:
        st.metric(
            "CGPA",
            cgpa
        )

    with col3:
        if prediction == 1:
            st.success("Likely Placed ✅")
        else:
            st.error("Placement Risk")



   
    st.progress(float(probability))
   

    st.success(f"🎯 Model Confidence: {probability*100:.1f}%")

    st.subheader("AI Suggestions")

    suggestions = generate_suggestions(student)

    for s in suggestions:
        st.write("✅", s)


    if probability >= 0.90:
        st.success("🏆 Excellent Candidate")
    elif probability >= 0.80:
        st.info("⭐ Strong Candidate")
    elif probability >= 0.70:
        st.warning("👍 Good Candidate")

    else:
        st.error("📚 Needs Improvement")



     
    
    st.markdown("---")
    
    st.subheader("📈 Skill Radar Chart")
    
    fig = create_skill_chart(student)
    
    st.plotly_chart(fig, use_container_width=True)





    st.markdown("---")

    st.subheader("📊 Student Performance Summary")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Python", python_score)
        st.metric("SQL", sql_score)
        st.metric("ML", ml_score)

    with col2:
        st.metric("Communication", communication_score)
        st.metric("Coding", coding_score)
        st.metric("Attendance", attendance)   


    st.markdown("---")
    

    st.subheader("📈 Model Feature Importance")

    st.image(
         "reports/feature_importance.png",
           use_container_width=True
    )
    st.markdown("---")

    st.subheader("👤 Student Profile")
    
    col1, col2 = st.columns(2)

    with col1:

        st.info(f"""

    **Target Role:** {role}

    **CGPA:** {cgpa}

    **Attendance:** {attendance}%
    """)
    with col2:
        st.info(f"""
    **Projects:** {projects_count}

    **Internships:** {internship_count}

    **Certificates:** {certifications_count}
    """)




    import pandas as pd

    st.markdown("---")
    st.subheader("📥 Download Student Data")

    result = pd.DataFrame([student])

    st.download_button(
        label="⬇ Download Student Data (CSV)",
        data=result.to_csv(index=False),
        file_name="student_data.csv",
        mime="text/csv"
    )



 
    st.markdown("---")
    st.subheader("📄 Download Report")
    if st.button("📄 Generate PDF Report"):
        generate_report(
            student,
            prediction,
            probability,
            "Student_Report.pdf"
        )

    with open("Student_Report.pdf", "rb") as pdf:

        st.download_button(
            label="⬇ Download Report",
            data=pdf,
            file_name="Student_Report.pdf",
            mime="application/pdf"
        )






