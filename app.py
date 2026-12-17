import streamlit as st
from PIL import Image, ExifTags
import hashlib
from datetime import datetime
import io
import torch
from transformers import AutoImageProcessor, AutoModelForImageClassification

MODEL_NAME = "delpot/steganograph-ia-detector"

st.set_page_config(
    page_title="TruthLens AI",
    page_icon="🔍",
    layout="wide"
)

@st.cache_resource
def load_ai_model():
    processor = AutoImageProcessor.from_pretrained(MODEL_NAME)
    model = AutoModelForImageClassification.from_pretrained(MODEL_NAME)
    model.eval()
    return processor, model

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
    c3.metric("AI Detection", "Integrated")

    st.subheader("Platform Features")
    st.write("📷 Image Upload")
    st.write("🔎 Metadata Examination")
    st.write("🔐 SHA-256 Integrity Check")
    st.write("🧠 AI Image Detection")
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
            image = image.convert("RGB")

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

                st.write("Format:", uploaded.type)
                st.write("Image Mode:", image.mode)

                st.subheader("2. Metadata Examination")

                original_image = Image.open(io.BytesIO(data))
                exif = original_image.getexif()

                if exif:
                    for tag_id, value in exif.items():
                        tag = ExifTags.TAGS.get(tag_id, tag_id)
                        st.write(f"**{tag}:** {value}")
                else:
                    st.info("No EXIF metadata found.")

                st.subheader("3. Image Integrity")
                st.write("SHA-256 Hash:")
                st.code(image_hash)

                st.write(
                    "This hash identifies the exact uploaded "
                    "file. It does not prove authenticity."
                )

                st.subheader("4. AI Image Detection")

                ai_result = "Not available"
                ai_score = "Not available"

                try:
                    with st.spinner(
                        "AI model loading and analyzing image..."
                    ):
                        processor, model = load_ai_model()

                        inputs = processor(
                            images=image,
                            return_tensors="pt"
                        )

                        with torch.no_grad():
                            outputs = model(**inputs)
                            probabilities = torch.softmax(
                                outputs.logits, dim=-1
                            )[0]

                        predicted_id = int(
                            probabilities.argmax().item()
                        )

                        label = model.config.id2label[predicted_id]
                        st.write("Model labels:", model.config.id2label)
        st.write("All probabilities:", probabilities.tolist())
                        st.write("Model labels:", model.config.id2label)
st.write("All probabilities:", probabilities.tolist())
                        confidence = float(
                            probabilities[predicted_id].item()
                        ) * 100

                        ai_result = label
                        ai_score = f"{confidence:.2f}%"

                    st.write("Model Prediction:", label)
                    st.metric("Model Confidence", ai_score)

                    normalized_label = label.lower()

                    if any(word in normalized_label for word in
                           ["ai", "fake", "synthetic", "generated"]):
                        st.warning(
                            "Model indicates this image may be AI-generated."
                        )

                    elif any(word in normalized_label for word in
                             ["real", "human", "authentic"]):
                        st.success(
                            "Model indicates this image may be real."
                        )

                    else:
                        st.info(
                            "Model returned a classification that "
                            "needs further interpretation."
                        )

                    st.caption(
                        "This is an AI model estimate, not proof. "
                        "False results are possible."
                    )

                except Exception as model_error:
                    st.error(
                        "AI model could not run. "
                        "Please try again later."
                    )
                    st.caption(str(model_error))

                st.subheader("5. Authenticity Indicators")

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

                report = f"""
TRUTHLENS AI - IMAGE ANALYSIS REPORT

Date: {datetime.now()}

Width: {width}px
Height: {height}px
Format: {uploaded.type}
File Size: {file_size/1024:.2f} KB

SHA-256:
{image_hash}

EXIF Metadata:
{dict(exif)}

AI Detection:
{ai_result}

Model Confidence:
{ai_score}

Note: AI detection is an estimate, not proof.
Authenticity is not guaranteed.
"""

                st.subheader("6. Download Report")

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
    - AI-generated image classification
    - Downloadable reports

    AI detection is an estimate and cannot guarantee
    whether an image is authentic.
    """)

    st.success("TruthLens AI - Version 3.0")

st.divider()
st.caption("TruthLens AI | Python + Streamlit")
st.caption(
    f"Last Updated: {datetime.now().strftime('%d-%m-%Y')}"
)
