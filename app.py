import streamlit as st
from PIL import Image, ExifTags
import hashlib
from datetime import datetime
import io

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
h1,h2,h3 {
    color: #60A5FA;
}
.stButton button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.title("🔍 TruthLens AI")
st.caption("Advanced AI-Powered Image Verification Platform")

st.sidebar.title("TruthLens AI")
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Image Analysis", "About"]
)

if page == "Dashboard":
    st.header("Welcome to TruthLens AI")

    c1, c2, c3 = st.columns(3)
    c1.metric("Image Scanner", "Active")
    c2.metric("Metadata Analysis", "Ready")
    c3.metric("Reports", "Available")

    st.subheader("Platform Features")
    st.write("📷 Image Upload")
    st.write("🔎 Metadata Examination")
    st.write("🔐 SHA-256 Integrity Check")
    st.write("🧠 AI Detection Integration - Pending")
    st.write("📊 Downloadable Reports")

elif page == "Image Analysis":
    st.header("📷 Advanced Image Analysis")

    uploaded = st.file_uploader(
        "Upload your image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded:
        try:
            data = uploaded.getvalue()
            image = Image.open(io.BytesIO(data))
            image.load()

            st.image(
                image,
                caption="Uploaded Image",
                use_container_width=True
            )

            if st.button("Analyze Image"):
                width, height = image.size
                file_size = len(data)
                image_hash = hashlib.sha256(data).hexdigest()

                st.success("Image examination completed!")

                st.subheader("1. Image Information")

                c1, c2, c3 = st.columns(3)
                c1.metric("Width", f"{width} px")
                c2.metric("Height", f"{height} px")
                c3.metric("File Size", f"{file_size/1024:.2f} KB")

                st.write("Format:", image.format)
                st.write("Image Mode:", image.mode)

                st.subheader("2. Metadata Examination")

                exif = image.getexif()

                if exif:
                    for tag_id, value in exif.items():
                        tag = ExifTags.TAGS.get(tag_id, tag_id)
                        st.write(f"**{tag}:** {value}")
                else:
                    st.info("No EXIF metadata found.")

                st.subheader("3. Image Integrity")

                st.write("**SHA-256 Hash:**")
                st.code(image_hash)

                st.write(
                    "This hash identifies the exact uploaded "
                    "file. It does not prove image authenticity."
                )

                st.subheader("4. Authenticity Indicators")

                if exif:
                    st.info(
                        "Metadata is present. This alone does "
                        "not prove the image is genuine."
                    )
                else:
                    st.warning(
                        "Metadata is missing. This can happen "
                        "with ordinary images too."
                    )

                st.subheader("5. AI Detection")

                st.warning(
                    "AI detection model is not connected yet. "
                    "No AI-generated or fake-image verdict "
                    "has been produced."
                )

                report = f"""
TRUTHLENS AI - IMAGE ANALYSIS REPORT

Date: {datetime.now()}

Width: {width}px
Height: {height}px
Format: {image.format}
File Size: {file_size/1024:.2f} KB
Image Mode: {image.mode}

SHA-256:
{image_hash}

EXIF Metadata:
{dict(exif)}

AI Detection: Not connected
Authenticity: Not verified
"""

                st.download_button(
                    "📥 Download Analysis Report",
                    data=report,
                    file_name="TruthLens_Report.txt",
                    mime="text/plain"
                )

        except Exception as e:
            st.error(f"Image analysis error: {e}")

elif page == "About":
    st.header("About TruthLens AI")

    st.write("""
    TruthLens AI is a digital image examination platform.

    Features:
    - Image metadata analysis
    - EXIF examination
    - SHA-256 integrity checking
    - Authenticity indicators
    - Downloadable reports

    Future Features:
    - AI-generated image detection model
    - Image manipulation detection
    - PDF reports
    """)

    st.success("TruthLens AI - Version 2.0")

st.divider()
st.caption("TruthLens AI | Python + Streamlit")
st.caption(f"Last Updated: {datetime.now().strftime('%d-%m-%Y')}")
