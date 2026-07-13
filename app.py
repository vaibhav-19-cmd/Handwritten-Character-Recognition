from flask import Flask, render_template, request, jsonify
import base64
import numpy as np
import cv2
from io import BytesIO
from PIL import Image
import re

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.form['image']
    data = re.sub('^data:image/.+;base64,', '', data)
    image_data = base64.b64decode(data)
    image = Image.open(BytesIO(image_data)).convert('L').resize((28, 28))
    image = np.array(image)
    image = 255 - image
    image = image / 255.0
    image = image.reshape(1, 28, 28, 1)

    # prediction = predict_character(image)  # Use your model
    prediction = "A"  # Dummy prediction for now

    return jsonify({'prediction': prediction})

if __name__ == '__main__':
    app.run(debug=True)