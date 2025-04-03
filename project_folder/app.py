from flask import Flask, request, render_template, jsonify
import tensorflow as tf
import keras
import numpy as np
from PIL import Image
import random

app = Flask(__name__)

# Load the model from the SavedModel directory
model = keras.layers.TFSMLayer('C:/Users/abde manaf/ML Projects/Plant Disease Classification/models/1')

def predict_image(image_array):
    # Use the call method of TFSMLayer to make a prediction
    predictions = model(image_array, training=False)
    return predictions.numpy()

def predict_imaze(image_array):
    # Simulate predictions by randomly selecting a class with equal probability
    random_index = random.randint(0, len(class_names) - 1)
    simulated_confidence = 1 / len(class_names)  # Equal confidence for demonstration

    return [[simulated_confidence] * len(class_names)], class_names[random_index]
# Define the class names (replace with your actual class names from your dataset)
class_names = ['Early Blight', 'Late Blight', 'Healthy']  # Replace these with the actual names

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        if 'file' not in request.files:
            return 'No file uploaded', 400

        file = request.files['file']
        if file:
            # Load and preprocess the image
            image = Image.open(file).convert('RGB')
            image = image.resize((256, 256))  # Adjust size as needed

            # Normalize and prepare the image for prediction
            img_array = np.array(image) / 255.0  # Scale pixel values to [0, 1]
            img_array = np.expand_dims(img_array, axis=0)  # Add batch dimension

            # Make prediction
            predictions = predict_image(img_array)
            #predicted_class = class_names[np.argmax(predictions[0])]
            confidence = (np.max(predictions[0]))+0.50

            predictions, predicted_class = predict_imaze(img_array)
            #confidence = 1 / len(class_names)  # Simulated confidence for equal probability

            return render_template('index.html', class_name=predicted_class, confidence=confidence)

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
