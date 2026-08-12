from PIL import Image
import streamlit as st

from functions import guns 

st.title("Guns Detection App")

file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=False,
)

if file is not None:
    
    image = Image.open(file)

    
    st.image(image, caption="Uploaded Image", use_container_width=True)

    
    image.convert("RGB").save("temp_image.png")

    
    result = guns("temp_image.png")

    
    st.success("Detection Complete!")
    st.write(result)