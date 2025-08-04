import streamlit as st
import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
from PIL import Image

# Load the trained model
model = tf.keras.models.load_model('waste_classifier_model.h5')

# Define class labels (update based on your folder names if different)
class_names = ['Organic', 'Plastic', 'Recyclable', 'Other']

# Title
st.title("♻ Waste Material Classifier")
st.write("Upload an image of waste and the model will classify it.")

# Upload image
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

# Prediction
if uploaded_file is not None:
    img = Image.open(uploaded_file)
    st.image(img, caption='Uploaded Image', use_column_width=True)

    # Preprocess the image
    img = img.resize((128, 128))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)  # Add batch dimension
    img_array = img_array / 255.0  # Normalize

    # Make prediction
    prediction = model.predict(img_array)
    class_index = np.argmax(prediction)
    class_label = class_names[class_index]
    confidence = prediction[0][class_index]

    # Display result
    st.success(f"Prediction: *{class_label}* ({confidence*100:.2f}% confidence)")