import streamlit as st
import torch
import hashlib
import io

from PIL import Image, ExifTags
from transformers import (
    AutoImageProcessor,
    AutoModelForImageClassification
)

# ==================================
# PAGE CONFIGURATION
# ==================================

st.set_page_config(
    page_title="TruthLens AI",
    page_icon="🔍",
    layout="wide"
)

MODEL_NAME = "Smogy/SMOGY-Ai-images-detector"

# ==================================
# CUSTOM DESIGN
# ==================================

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
}

[data-testid="stMetric"] {
    background-color: #1E293B;
    padding: 15px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

# ==================================
# LOAD AI MODEL
# ==================================

@st.cache_resource(show_spinner="Loading AI detection model...")
def load_ai_model():

    processor = AutoImageProcessor.from_pretrained(
        MODEL_NAME
    )

    model = AutoModelForImageClassification.from_pretrained(
        MODEL_NAME,
        use_safetensors=True
    )

    device = torch.device("cpu")

    model.to(device)
    model.eval()

    return processor, model, device


# ==================================
# IMAGE ANALYSIS
# ==================================

def analyze_image(image, processor, model, device):

    inputs = processor(
        images=image,
        return_tensors="pt"
    )

    inputs = {
        key: value.to(device)
        for key, value in inputs.items()
    }

    with torch.inference_mode():

        outputs = model(**inputs)

        probabilities = torch.softmax(
            outputs.logits,
            dim=-1
        )[0]

    predicted_id = int(
        probabilities.argmax().item()
    )

    labels = model.config.id2label

    label = labels.get(
        predicted_id,
        labels.get(str(predicted_id), "")
    )

    label = str(label).lower()

    if "artificial" in label or "fake" in label or "ai" in label:
        result = "AI-generated"

    elif "human" in label or "real" in label:
        result = "Human-made"

    else:
        result = "Unknown"

    score = float(
        probabilities[predicted_id].item()
    ) * 100

    return result, score, probabilities.tolist(), labels


# ==================================
# IMAGE METADATA
# ==================================

def get_image_metadata(image):

    metadata = {}

    metadata["Format"] = image.format
    metadata["Width"] = image.width
    metadata["Height"] = image.height
    metadata["Color Mode"] = image.mode

    exif_data = image.getexif()

    for tag_id, value in exif_data.items():

        tag_name = ExifTags.TAGS.get(
            tag_id,
            str(tag_id)
        )

        metadata[str(tag_name)] = str(value)

    metadata["Other Metadata Fields"] = ", ".join(
        str(key) for key in image.info.keys()
    ) or "None"

    return metadata


# ==================================
# MAIN HEADER
# ==================================

st.title("🔍 TruthLens AI")

st.subheader(
    "Advanced AI-Powered Image Verification Platform"
)

st.write(
    "Analyze images using AI classification, "
    "metadata inspection and digital image hashing."
)

st.divider()

# ==================================
# SIDEBAR
# ==================================

st.sidebar.title("TruthLens AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Image Analysis",
        "About"
    ]
)

# ==================================
# DASHBOARD
# ==================================

if page == "Dashboard":

    st.header("Project Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("AI Detection", "Available")
    col2.metric("Image Scanner", "Active")
    col3.metric("Metadata Analysis", "Active")

    st.info(
        "Upload an image in Image Analysis "
        "to begin verification."
    )

# ==================================
# IMAGE ANALYSIS PAGE
# ==================================

elif page == "Image Analysis":

    st.header("Image Verification")

    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["jpg", "jpeg", "png", "webp"]
    )

    if uploaded_file is not None:

        file_bytes = uploaded_file.getvalue()

        if len(file_bytes) > 15 * 1024 * 1024:

            st.error("Image size must be below 15 MB.")

        else:

            try:

                original_image = Image.open(
                    io.BytesIO(file_bytes)
                )

                image = original_image.convert("RGB")

                st.subheader("Uploaded Image")

                col1, col2 = st.columns(2)

                with col1:

                    st.image(
                        image,
                        caption="Uploaded Image",
                        use_container_width=True
                    )

                with col2:

                    st.write("### Image Information")

                    st.write(
                        "File Name:",
                        uploaded_file.name
                    )

                    st.write(
                        "Image Format:",
                        original_image.format
                    )

                    st.write(
                        "Image Dimensions:",
                        f"{image.width} x {image.height}"
                    )

                    st.write(
                        "File Size:",
                        f"{len(file_bytes) / 1024:.2f} KB"
                    )

                # IMAGE HASH

                image_hash = hashlib.sha256(
                    file_bytes
                ).hexdigest()

                st.divider()

                st.subheader("Digital Image Hash")

                st.code(image_hash)

                # METADATA

                st.subheader("Metadata Analysis")

                metadata = get_image_metadata(
                    original_image
                )

                has_metadata = bool(
                    original_image.getexif()
                    or original_image.info
                )

                if has_metadata:

                    st.success(
                        "Some metadata is present."
                    )

                else:

                    st.warning(
                        "No common image metadata detected."
                    )

                st.json(metadata)

                st.caption(
                    "Metadata presence or absence alone "
                    "cannot prove image authenticity."
                )

                st.divider()

                # AI MODEL ANALYSIS

                st.subheader("AI Image Detection")

                if st.button(
                    "Start AI Image Analysis",
                    use_container_width=True
                ):

                    try:

                        processor, model, device = load_ai_model()

                        with st.spinner(
                            "Analyzing image..."
                        ):

                            result, score, probabilities, labels = (
                                analyze_image(
                                    image,
                                    processor,
                                    model,
                                    device
                                )
                            )

                        st.subheader("Detection Results")

                        if result == "Unknown":

                            st.warning(
                                "Unknown model label. "
                                "No authenticity verdict produced."
                            )

                            st.write("Model labels:", labels)

                        elif score < 70:

                            st.warning(
                                "INCONCLUSIVE: The model score "
                                "is not strong enough for a clear result."
                            )

                        elif result == "AI-generated":

                            st.error(
                                "LIKELY AI-GENERATED IMAGE"
                            )

                        else:

                            st.success(
                                "LIKELY HUMAN-MADE IMAGE"
                            )

                        st.metric(
                            "Top Model Score",
                            f"{score:.2f}%"
                        )

                        st.write(
                            "Model classification:",
                            result
                        )

                        st.caption(
                            "This score is the model's output, "
                            "not a verified probability of authenticity."
                        )

                        st.write("Class Scores:")

                        for index, probability in enumerate(
                            probabilities
                        ):

                            label = labels.get(
                                index,
                                labels.get(
                                    str(index),
                                    f"Class {index}"
                                )
                            )

                            st.write(
                                f"{label}: "
                                f"{probability * 100:.2f}%"
                            )

                        st.divider()

                        st.warning(
                            "Important: AI detection is not 100% "
                            "accurate. This result is only a screening "
                            "signal and cannot independently prove "
                            "whether an image is authentic."
                        )

                    except Exception as error:

                        st.error(
                            "AI model could not complete the analysis."
                        )

                        st.code(str(error))

            except Exception as error:

                st.error(
                    "Unable to process this image."
                )

                st.code(str(error))


# ==================================
# ABOUT PAGE
# ==================================

elif page == "About":

    st.header("About TruthLens AI")

    st.write("""
    TruthLens AI is an AI-powered image verification
    project developed using Python and Streamlit.

    Main Features:

    1. AI-generated image classification.
    2. Human-made image classification.
    3. Image metadata inspection.
    4. SHA-256 digital image hashing.
    5. Model score reporting.
    6. Inconclusive result handling.

    The system provides screening results and does
    not guarantee image authenticity.
    """)

    st.divider()

    st.write("Technology Stack")

    st.write("""
    - Python
    - Streamlit
    - PyTorch
    - Hugging Face Transformers
    - Pillow
    """)

    st.caption(
        "Detection model: Smogy/SMOGY-Ai-images-detector. "
        "Model license: CC BY-NC 4.0. "
        "Academic, non-commercial use only; provide attribution."
    )

st.divider()

st.caption(
    "TruthLens AI | Image Verification Project"
)
