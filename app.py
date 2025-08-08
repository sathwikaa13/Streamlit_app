import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.title(" Hello,Streamlit!")
st.write("This is your first streamlit app")
st.text("Lets get stared ")

#conditional logic with widgets

name = st.text_input("Enter your name:")
if st.button("Greet"):
    st.success(f"Hello, {name}!")

# Displaying a Data and charts
df = pd.DataFrame(np.random.rand(10,2),columns =['A', 'B'])
st.line_chart(df)
st.bar_chart(df)

#Media layout and addvance widget
st.sidebar.title("Navigation")
st.image("https://i.pinimg.com/1200x/4e/f8/6c/4ef86c6045c4a04ae1ab0c94d8e07ac8.jpg", caption="Blue Ocean")
st.video("https://youtu.be/vEhYTJpC2No?si=0tsHOCQVqBir0pin")

#File uploading and caching topics
upload_file = st.file_uploader("Upload a csv", type="csv")
if upload_file:
    df = pd.read_csv(upload_file)
    st.dataframe(df)

st.title(" Text and Markdown Demo")
st.header("This is a header")
st.subheader("This is a subheader")
st.markdown("**Bold**, *Italic*, `Code`, [Link](https://www.streamlit.io)")
st.code("for i in range(5): print(i)", language="python")

st.text_input("What's your name?")
st.text_area("Write something...")
st.number_input("Enter a number", min_value=0, max_value=100, value=50)
st.slider("Choose a range", 0, 100)
st.selectbox("Select a fruit", ["Apple", "Banana", "Mango"])
st.multiselect("Choose toppings", ["Cheese", "Tomato", "Olives"])
st.radio("Pick one", ["Option A", "Option B"])
st.checkbox("I agree to the terms")

if st.button("Click me"):
    st.success("Button clicked!")
if st.checkbox("Show Details"):
    st.info("Here are some details...")

option = st.radio("Choose view", ("Show Chart", "Show Table"))
if option == "Show Chart":
    st.write("Chart would appear here.")
else:
    st.write("Table would appear here.")

with st.form("Login form "):
    username=st.text_input("Username")
    password=st.text_input("Password",type="password")
    submitted=st.form_submit_button("Login")
    if submitted:
        st.success(f"Welcome,{username}!")

col1, col2 = st.columns(2)

with col1:
    st.button("Press me in Column 1")
with col2:
    st.button("Press me in Column 2")

audio_file = open("audio.mp3", "rb")
st.audio(audio_file.read(), format="audio/mp3")

fig, ax = plt.subplots()
ax.plot([1, 2, 3], [1, 4, 9])
st.pyplot(fig)

import plotly.express as px

df = px.data.iris()
fig = px.scatter(df, x="sepal_width", y="sepal_length",)
st.plotly_chart(fig)