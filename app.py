import streamlit as st
from PIL import Image
import io
import hashlib
from datetime import datetime

# PAGE CONFIGURATION
st.set_page_config(
    page_title="TruthLens AI",
    page_icon="🔍",
    layout="wide"
)

# CUSTOM DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #101827;
    color: white;
}

h1, h2, h3 {
    color: #60A5FA;
}

.stButton button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    border: none;
}

section[data-testid="stFileUploader"] {
    background-color: #1E293B;
    border-radius: 12px;
    padding: 15px;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.title("🔍 TruthLens AI")
st.caption("Advanced AI-Powered Image Verification Platform")

st.divider()

# SIDEBAR
st.sidebar.title("TruthLens AI")
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Image Analysis", "About"]
)

# DASHBOARD
if page == "Dashboard":

    st.header("Welcome to TruthLens AI")

    st.write(
        "Your smart platform for image examination "
        "and digital authenticity analysis."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("AI Analysis", "Ready")
    col2.metric("Image Scanner", "Active")
    col3.metric("Reports", "Available")

    st.divider()

    st.subheader("Platform Features")

    st.write("📷 Image Upload")
    st.write("🔎 Image Information")
    st.write("🧠 AI Analysis (Coming Soon)")
    st.write("📊 Analysis Reports (Coming Soon)")

# IMAGE ANALYSIS
elif page == "Image Analysis":

    st.header("📷 Image Analysis")

    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file)

        st.subheader("Uploaded Image")

        st.image(
            image,
            caption="Your Uploaded Image",
            use_container_width=True
        )

        st.divider()

        if st.button("Analyze Image"):

            width, height = image.size

            image_format = image.format or "Unknown"

            image_size = len(
                uploaded_file.getvalue()
            )

            image_hash = hashlib.sha256(
                uploaded_file.getvalue()
            ).hexdigest()

            st.success("Image examination completed!")

            st.subheader("📊 Image Information")

            col1, col2 = st.columns(2)

            col1.metric("Image Width", f"{width} px")
            col2.metric("Image Height", f"{height} px")

            st.write("**Image Format:**", image_format)

            st.write(
                "**File Size:**",
                f"{image_size / 1024:.2f} KB"
            )

            st.write("**Image Mode:**", image.mode)

            st.write("**SHA-256 Hash:**")

            st.code(image_hash)

            st.info(
                "This is basic image metadata analysis. "
                "AI-based fake image detection is not "
                "implemented yet."
            )

# ABOUT PAGE
elif page == "About":

    st.header("About TruthLens AI")

    st.write("""
    TruthLens AI is an image examination platform.

    Its goal is to help users understand digital
    image information and explore image authenticity.

    Future development features:

    - AI-generated image detection
    - Image manipulation analysis
    - Advanced metadata examination
    - Detailed analysis reports
    - PDF report generation
    """)

    st.success("TruthLens AI - Project Version 1.0")

# FOOTER
st.divider()

st.caption(
    "TruthLens AI | Built with Python and Streamlit"
)

st.caption(
    f"Last updated: {datetime.now().strftime('%d-%m-%Y')}"
)
