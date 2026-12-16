import streamlit as st

st.set_page_config(
    page_title="TruthLens AI",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 TruthLens AI")
st.subheader("AI-Powered Image Analysis System")

st.write(
    "Upload an image and let TruthLens AI "
    "analyze the information."
)

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    st.image(
        uploaded_file,
        caption="Uploaded Image",
        use_container_width=True
    )

    st.success("Image uploaded successfully!")
