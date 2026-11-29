import streamlit as st
import torch
from torchvision import models
from PIL import Image
import pandas as pd

# 1. Page configuration
st.set_page_config(
    page_title="AI Image Recognition",
    page_icon="🔍",
    layout="centered"
)

st.title(":blue[AI Image Recognition System]")
st.caption("CHAN WAN WEN | SD24059")
st.write("BSD3513 - Introduction to Artificial Intelligence")
st.write("Lab Report 5: Computer Vision")
st.info("Image classification using ResNet18 on CPU")
st.divider()

# 2. Load pretrained model on CPU
device = torch.device("cpu")

@st.cache_resource
def load_model():
    weights = models.ResNet18_Weights.DEFAULT
    model = models.resnet18(weights=weights).to(device)
    model.eval()
    return model, weights

model, weights = load_model()
transform = weights.transforms()
class_names = weights.meta["categories"]

# 3. Select image input
st.subheader("Image Input")

source = st.radio(
    "Select your preferred input method:",
    ["Upload Image", "Use Camera"],
    horizontal=True
)

if source == "Upload Image":
    image_file = st.file_uploader(
        "Choose a JPG or PNG image",
        type=["jpg", "jpeg", "png"]
    )
else:
    image_file = st.camera_input("Capture an image")

# 4. Image preprocessing and prediction
if image_file is not None:
    image = Image.open(image_file).convert("RGB")
    st.image(image, caption="Selected Image", width=300)

    if st.button("Classify Image", type="primary"):
        input_image = transform(image).unsqueeze(0).to(device)

        with torch.no_grad():
            output = model(input_image)
            probabilities = torch.softmax(output, dim=1)

        scores, indices = probabilities[0].topk(5)

        # 5. Display classification results
        results = pd.DataFrame({
            "Class": [class_names[i.item()] for i in indices],
            "Confidence (%)": [round(s.item() * 100, 2) for s in scores]
        })

        st.divider()
        st.subheader("Classification Results")

        st.success(f"Predicted Class: {results.iloc[0]['Class']}")
        st.metric("Confidence Score", f"{scores[0].item():.2%}")

        st.subheader("Top 5 Predictions")
        st.dataframe(results, hide_index=True)

        # 6. Visualize prediction probabilities
        st.subheader("Prediction Confidence Chart")
        st.bar_chart(
            results,
            x="Class",
            y="Confidence (%)",
            color="#16A085"
        )

else:
    st.warning("Please upload or capture an image to begin.")