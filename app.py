# app.py
import streamlit as st

st.set_page_config(page_title="Temperature Converter", page_icon="🌡️")

st.title("🌡️ Temperature Converter")

# User input
option = st.radio("Choose Conversion", ("Fahrenheit ➝ Celsius", "Celsius ➝ Fahrenheit"))

temperature = st.number_input("Enter Temperature Value", format="%.2f")

# Conversion logic
def f_to_c(f):
    return (f - 32) * 5/9

def c_to_f(c):
    return (c * 9/5) + 32

# Display result
if st.button("Convert"):
    if option == "Fahrenheit ➝ Celsius":
        result = f_to_c(temperature)
        st.success(f"{temperature:.2f} °F = {result:.2f} °C")
    else:
        result = c_to_f(temperature)
        st.success(f"{temperature:.2f} °C = {result:.2f} °F")
