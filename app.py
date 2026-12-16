import streamlit as st

st.set_page_config(
    page_title="TruthLens AI",
    page_icon="🔍",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #101827;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.title("🔍 TruthLens AI")
st.caption("Advanced AI-Powered Image Verification Platform")

st.divider()

st.subheader("Welcome to TruthLens AI")

st.write(
    "Analyze images, examine digital information "
    "and explore image authenticity using AI."
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("AI Analysis", "Ready")

with col2:
    st.metric("Image Scanner", "Active")

with col3:
    st.metric("Reports", "Available Soon")

st.divider()

st.subheader("📤 Upload Your Image")

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    st.image(uploaded_file, use_container_width=True)
    st.success("Image uploaded successfully!")

st.info("More advanced features are coming soon!")
""")
