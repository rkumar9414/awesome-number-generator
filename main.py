import random
import streamlit as st
st.title("The Awesome Number Generator")
if st.button("Generate Random Number", icon=":material/casino:"):
    number = random.randint(1, 10)
    st.write(number)