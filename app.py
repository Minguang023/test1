import streamlit as st

st.set_page_config(page_title="My Simple Site", page_icon="🌟", layout="centered")

st.title("🌟 My Simple Streamlit Website")
st.write("Hello! This is a simple Streamlit site.")

name = st.text_input("What's your name?")
if name:
    st.success(f"Nice to meet you, {name}!")

age = st.slider("Your age", 1, 100, 20)
st.write(f"You selected: **{age}**")

if st.button("Click me"):
    st.balloons()
    st.info("Button clicked!")
