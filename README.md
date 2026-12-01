
# AI Image Recognition System

**BSD3513 Introduction to Artificial Intelligence — Lab Report 5**  
**Chan Wan Wen | SD24059 | UMPSA**

A simple image recognition web application developed with Streamlit and PyTorch. It uses a pre-trained ResNet18 model to classify images into 1,000 ImageNet categories, running entirely on CPU.

**Live Application:**  https://lab-report-5-d5zbbgkapp23dwnpdxwoqbh.streamlit.app/

## Key Features

- Upload JPG, JPEG or PNG images
- Capture images directly using a webcam
- Classify images with a pre-trained ResNet18 model
- CPU-based inference with automatic image preprocessing
- Interactive "Classify Image" button
- Display the predicted class and confidence score
- View the top five predictions in a table
- Compare confidence scores using a bar chart

## Application Preview

### Image Input
![Image Input](screenshots/image_input.png)

### Classification Output
![Classification Output](screenshots/classification.png)

### Confidence Visualization
![Confidence Chart](screenshots/bar_chart.png)

## Getting Started

1. Download or clone this repository.
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Launch the application:

```bash
streamlit run SD24059_Lab5.py
```

4. Upload an image or take a photo, then click **Classify Image** to view the predictions.

## Project Files

```text
SD24059_Lab5.py       # Main Streamlit application
requirements.txt      # Python dependencies
README.md             # Project documentation
screenshots/          # Application screenshots
testing_images/       # Sample images for testing
```

## Model Information

- **Architecture:** ResNet18
- **Framework:** PyTorch / Torchvision
- **Training Dataset:** ImageNet-1K
- **Number of Classes:** 1,000
- **Processing Device:** CPU
- **Output:** Top-5 classes with confidence percentages

## Version

**v1.0** — Image classification with upload, webcam input, confidence scores and bar chart visualization.
