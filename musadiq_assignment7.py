import streamlit as st
import pandas as pd

st.title("🧩 Student Progressing Monitoring System")
name = st.text_input("Enter your name:")
grade = st.text_input("Enter your grade:")
date = st.date_input("Enter your date of admission")
study_duration = st.slider("Choose our study hours per day", 0, 15, 0)
subjects = ["Mathematics", "Computer Science", "Phsics", "English"]
fvrt_subject = st.selectbox("Choose your favourite subject", subjects)
file = st.file_uploader("Upload your marksheet")
if file is not None:
    df= pd.read_csv(file)
    st.write("### Uploaded file:")
    st.dataframe(df)
    Total_marks = df["Marks"].sum()
    Average_marks = df["Marks"].mean()
    Highest_marks = df["Marks"].max()
    Lowest_marks = df["Marks"].min()
    Highest_subject = df.loc[df["Marks"].idxmax(), "Subject"]
    Lowest_subject = df.loc[df["Marks"].idxmin(), "Subject"]
    st.write(f"Total marks: {Total_marks}")
    st.write(f"Average marks: {Average_marks: .2f}")
    st.write(f"Highest Scoring Subject: {Highest_subject} ({Highest_marks})")
    st.write(f"Lowest Scoring Subject: {Lowest_subject} ({Lowest_marks})")
    st.write("### Marks line chart")
    st.line_chart(df.set_index("Subject") ["Marks"])
    st.write("### Marks bar chart")
    st.bar_chart(df.set_index("Subject") ["Marks"])
    st.write("### Performance Analysis")
    if Average_marks >= 85:
        st.success("Excellent performance 🎉")
    elif 70 <= Average_marks < 85:
        st.info("Good performance 🙂")
    elif 50 <= Average_marks < 70:
        st.warning("Needs improvement ⚠️")
    else:
        st.error("At risk ❌")






