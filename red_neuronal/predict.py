import numpy as np

from tensorflow.keras.models import load_model

# Cargar el modelo una sola vez
model = load_model("modelo_otelo.keras")


def evaluate(board):

    board = np.array(board, dtype=np.float32)

    board = board.reshape(1, 8, 8, 1)

    # Llamada directa al modelo
    prediction = model(board, training=False)

    return float(prediction.numpy()[0][0])