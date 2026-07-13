# ✍️ Handwritten Character Recognition (HCR)

A web-based **Handwritten Character Recognition (HCR)** application developed using **Flask**, **OpenCV**, **NumPy**, and **Pillow**. The application allows users to draw or upload handwritten characters, preprocesses the image, and predicts the corresponding character using a machine learning model.

---

## 📖 Overview

This project demonstrates how image processing and machine learning can be combined to recognize handwritten characters. The frontend captures the user's handwritten input, while the Flask backend processes the image and sends it to a trained model for prediction.

> **Note:** The current version returns a dummy prediction (`"A"`). Replace the placeholder with your trained model to enable actual character recognition.

---

## ✨ Features

- Interactive web interface
- Flask-based backend
- Image preprocessing using OpenCV and Pillow
- Converts images to 28×28 grayscale format
- Normalizes image data for machine learning
- REST API for prediction
- Easy integration with TensorFlow/Keras or PyTorch models

---

## 🛠️ Tech Stack

- **Backend:** Flask
- **Programming Language:** Python 3
- **Libraries:**
  - NumPy
  - OpenCV
  - Pillow (PIL)
- **Frontend:** HTML, CSS, JavaScript
- **Machine Learning:** TensorFlow/Keras (Optional)

---

## 📂 Project Structure

```
HCR-Project/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
└── model/
    └── model.h5      # Trained model (optional)
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/your-username/HCR-Project.git
```

### Move into the project directory

```bash
cd HCR-Project
```

### Create a virtual environment (Optional)

```bash
python -m venv venv
```

### Activate the environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Start the Flask server:

```bash
python app.py
```

The application will be available at:

```
http://127.0.0.1:5000/
```

---

## 🔄 Workflow

1. Open the application in your browser.
2. Draw or upload a handwritten character.
3. The image is sent to the Flask backend.
4. The backend:
   - Decodes the Base64 image.
   - Converts it to grayscale.
   - Resizes it to **28 × 28** pixels.
   - Inverts pixel colors.
   - Normalizes pixel values.
   - Reshapes the image for prediction.
5. The machine learning model predicts the character.
6. The prediction is displayed on the webpage.

---

## 📡 API

### POST `/predict`

**Request**

```
Form Data:
image = Base64 Encoded Image
```

**Response**

```json
{
    "prediction": "A"
}
```

---

## 📦 Dependencies

```
Flask
numpy
opencv-python
Pillow
```

Install them using:

```bash
pip install Flask numpy opencv-python Pillow
```

---

## 🚀 Future Enhancements

- Integrate a trained CNN model
- Recognize both digits and alphabets
- Display prediction confidence
- Support multiple languages
- Add real-time drawing canvas
- Deploy on Render, Railway, or Heroku

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Your Name**

GitHub: https://github.com/your-username

Email: your-email@example.com

---

## ⭐ Acknowledgements

- Flask
- OpenCV
- NumPy
- Pillow
- TensorFlow/Keras