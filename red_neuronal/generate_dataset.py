import numpy as np

from red_neuronal.dataset_generator import create_dataset

# Al principio generamos un dataset con 150 partidas, pero creemos que es mejor uno de 500 asi que hemos reutilzado esas 150 ya creadas
X_old = np.load("X.npy")
y_old = np.load("y.npy")

print("Ejemplos actuales:", len(X_old))

# Generar 350 partidas nuevas para tener un total de 500
X_new, y_new = create_dataset(350)

X_new = np.array(X_new, dtype=np.float32)
y_new = np.array(y_new, dtype=np.float32)

print("Ejemplos nuevos:", len(X_new))

# Unir ambos datasets
X_total = np.concatenate((X_old, X_new), axis=0)
y_total = np.concatenate((y_old, y_new), axis=0)

print("Total ejemplos:", len(X_total))

# Guardar sobrescribiendo los antiguos
np.save("X_500.npy", X_total)
np.save("y_500.npy", y_total)

print("Dataset actualizado correctamente.")