from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, Flatten, Dense, Input
from tensorflow.keras.callbacks import EarlyStopping
import numpy as np

# -------------------------
# CREACIÓN DEL MODELO
# -------------------------

# Creamos un modelo secuencial
model = Sequential()

# Capa de entrada
model.add(
    Input(
        shape=(8, 8, 1)
    )
)

# Primera capa convolucional
model.add(
    Conv2D(
        filters=32,              # 32 filtros
        kernel_size=(3, 3),      # Ventana 3x3
        activation="relu",
        padding="same"           # Mantiene el tamaño 8x8
    )
)

# Segunda capa convolucional
model.add(
    Conv2D(
        filters=64,              # 64 filtros
        kernel_size=(3, 3),
        activation="relu",
        padding="same"
    )
)

# Convertimos la salida en un vector
model.add(
    Flatten()
)

# Capa totalmente conectada
model.add(
    Dense(
        64,
        activation="relu"
    )
)

# Capa de salida
model.add(
    Dense(
        1,
        activation="tanh"
    )
)

# -------------------------
# COMPILACIÓN
# -------------------------

model.compile(
    optimizer="adam",
    loss="mean_squared_error",
    metrics=["mae"]
)

# Mostrar arquitectura
model.summary()

# -------------------------
# CARGA DEL DATASET
# -------------------------

print("Cargando dataset...")

X = np.load("X_500.npy")
y = np.load("y_500.npy")

# Convertimos cada tablero de 64 posiciones a una matriz 8x8x1
X = X.reshape(-1, 8, 8, 1)

print(X.shape)
print(y.shape)

# -------------------------
# ENTRENAMIENTO
# -------------------------

print("Entrenando la red...")

early_stop = EarlyStopping(
    monitor="val_loss",
    patience=5,
    restore_best_weights=True
)

model.fit(
    X,
    y,
    epochs=100,
    batch_size=32,
    validation_split=0.2,
    callbacks=[early_stop]
)

# -------------------------
# GUARDAR MODELO
# -------------------------

model.save("modelo_otelo.keras")

print("Modelo guardado correctamente.")