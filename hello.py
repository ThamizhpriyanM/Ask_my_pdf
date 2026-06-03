import streamlit as st
import time

st.title("Hello Streamlit")
st.write("Every time you interact, this script return from top.")

name = st.text_input("Your name")

if name : 
    st.success(f"Hello, {name}")

count = st.slider("Pick a number", 0, 100)
st.write(f"you picked : {count}")

@st.cache_data
def slow_function(text):
    time.sleep(3)
    return text.upper()

res = slow_function("hello")
st.write(res)




