import streamlit as st
import pandas as pd
st.title("📚 Student Marks")
Subject=st.text_input("Write Subject Name")
Marks=st.number_input("Write Marks")
st.session_state.subjects=[]
if st.button("Add Subject"):
    st.session_state.subjects.append({
        "subject_name":Subject,
        "Marks":Marks
})
    st.success("Data Added Successfully!")
df=pd.DataFrame(st.session_state.subjects)
st.write(df)