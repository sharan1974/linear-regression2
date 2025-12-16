## app.py

```python
import streamlit as st
import numpy as np

st.set_page_config(page_title="Salary Input App", layout="centered")

st.title("💼 Salary Input Application")
st.write("Enter employee details below")

# User Inputs
Age = st.number_input("Age", min_value=18, max_value=65, value=25)
Gender = st.selectbox("Gender", ["Female", "Male"])
Education_Level = st.selectbox(
    "Education Level",
    ["High School", "Bachelor", "Master", "PhD"]
)
Job_Title = st.text_input("Job Title", "Software Engineer")
Years_of_Experience = st.number_input("Years of Experience", min_value=0, max_value=50, value=2)
Salary = st.number_input("Salary", min_value=0.0, value=50000.0)

# Encode categorical values (example encoding)
Gender_encoded = 0 if Gender == "Female" else 1
Education_mapping = {
    "High School": 1,
    "Bachelor": 2,
    "Master": 3,
    "PhD": 4
}
Education_encoded = Education_mapping[Education_Level]

# Prepare data
input_data = np.array([[Age, Gender_encoded, Education_encoded, Years_of_Experience, Salary]])

if st.button("Submit"):
    st.success("Input data captured su
```
