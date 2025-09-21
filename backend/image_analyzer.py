import tensorflow as tf
import numpy as np

MODEL_PATH = "models/model.h5"
LABELS_PATH = "models/labels.txt"

model = tf.keras.models.load_model(MODEL_PATH)
with open(LABELS_PATH) as f:
    labels = [line.strip() for line in f]

def analyze_image(file_bytes):
    img = tf.image.decode_image(file_bytes, channels=3)
    img = tf.image.resize(img, [224, 224]) / 255.0
    img = np.expand_dims(img, axis=0)

    preds = model.predict(img)
    idx = np.argmax(preds)
    return labels[idx]
