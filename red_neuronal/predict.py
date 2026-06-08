import numpy as np

from tensorflow.keras.models import load_model

# Cargar el modelo entrenado
model = load_model("modelo_otelo.keras")


def evaluate(board):

    # Convertimos el tablero a un array de NumPy
    board = np.array(
        board,
        dtype=np.float32
    )

    # Dar formato (1, 8, 8, 1)
    board = board.reshape(
        1,
        8,
        8,
        1
    )

    # Predicción de la red
    prediction = model.predict(
        board,
        verbose=0
    )

    return prediction[0][0]