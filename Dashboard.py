# STREAMLIT DASHBOARD (Latest & Clean Version)

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="VG University Dashboard", layout="wide")

# Title Section
st.title("🎓 VG University Dashboard")
st.subheader("Welcome to our interactive dashboard!")
st.markdown("---")

# Sidebar Section
st.sidebar.title("📌 User Inputs")

name = st.sidebar.text_input("Enter your name:")
age = st.sidebar.number_input("Enter your age:", min_value=1, max_value=120)
course = st.sidebar.selectbox("Select your course:", ["BCA", "BTECH", "MCA"])

if st.sidebar.button("Submit"):
    st.sidebar.success(f"Hello {name}! Age: {age} | Course: {course}")

# Main Section
st.header("📄 User Details (Live Preview)")
st.write(f"**Your Name:** {name}")
st.write(f"**Your Age:** {age}")
st.write(f"**Your Course:** {course}")
st.markdown("---")

# File Upload Section
st.header("📂 Upload Your File")
file = st.file_uploader("Upload any file")

if file:
    st.success("File uploaded successfully!")
    st.write("**File Name:**", file.name)
    st.write("**File Size:**", file.size, "bytes")
    st.write("**Preview:**")
    try:
        st.text(file.read().decode("utf-8")[:500])
    except:
        st.info("Cannot display this file type.")
st.markdown("---")

# Data Table Section
st.header("📊 Student Marks Table")
data = {"Name": ["TOM", "JACK", "POP", "HARRY"], "Marks": [10, 20, 20, 10]}
df = pd.DataFrame(data)
st.dataframe(df, width="stretch")

st.markdown("---")

# Line & Bar Charts
st.header("📈 Performance Charts")

chart_data = pd.DataFrame({"Marks": [10, 20, 20, 10]})

col1, col2 = st.columns(2)

with col1:
    st.subheader("Line Chart")
    st.line_chart(chart_data, width="stretch")

with col2:
    st.subheader("Bar Chart")
    st.bar_chart(chart_data, width="stretch")

st.markdown("---")

# Pie Chart Section
st.header("🥧 Subject-wise Marks Distribution")

subjects = ["Python", "C++", "JAVA"]
marks = [20, 10, 5]

fig, ax = plt.subplots()
ax.pie(marks, labels=subjects, autopct="%1.1f%%")
ax.set_title("Subject-wise Percentage")

st.pyplot(fig)

st.markdown("---")
st.success("Dashboard Loaded Successfully!")
