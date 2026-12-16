import streamlit as st
from PIL import Image
import hashlib

st.set_page_config(
    page_title="TruthLens AI",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 TruthLens AI")
st.subheader("AI-Assisted Image Authenticity Analysis")

st.write(
    "Upload an image to examine its basic properties."
)

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file)

    image_hash = hashlib.sha256(
        uploaded_file.getvalue()
    ).hexdigest()

    st.image(image, caption="Uploaded Image",
             use_container_width=True)

    st.success("Image uploaded successfully!")

    st.subheader("Image Information")

    col1, col2, col3 = st.columns(3)

    col1.metric("Width", f"{image.width} px")
    col2.metric("Height", f"{image.height} px")
    col3.metric("Format", str(image.format))

    st.subheader("SHA-256 Hash")
    st.code(image_hash)

    st.info(
        "Basic image analysis completed. "
        "Authenticity detection model is not yet connected."
    )
