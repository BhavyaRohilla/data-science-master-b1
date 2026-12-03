import streamlit as st
import pandas as pd

st.title("Streamlit text input")
name = st.text_input("Enter yous name")

age = st.slider("select you age",0,100,25)
st.write(f"Your age is {age}")

if name:
    st.write(f"Hello, {name}")


data = {
    "Name":["John","Jane","Jake","jill"],
    "Age":[28,24,35,40],
    "city":["New york","Los Angeles","Chicago","Houston"]
}

df = pd.DataFrame(data)
df.to_csv("sampledata.csv")
st.write(df)

upload_file = st.file_uploader("Choose a CSV FILE",type="csv")

if upload_file is not None:
    df = pd.read_csv(upload_file)
    st.write(df)