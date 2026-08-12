import streamlit as st
from functions import guns

st.title("Guns Detection App")

file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=False,
)

if file:
    with open("image.png", "wb") as f:
        f.write(file.getbuffer())

    result = guns("image.png")

    print(result)
    