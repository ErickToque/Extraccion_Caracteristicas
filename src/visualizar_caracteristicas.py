import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Cargar características
df_features = pd.read_csv("features/extracted_features.csv")

# --- Heatmap de características ---
plt.figure(figsize=(12, 6))
sns.heatmap(df_features.drop(columns=["window"]).T, 
            cmap="viridis", 
            annot=False,
            cbar=True)
plt.title("Mapa de calor de características por ventana")
plt.ylabel("Características")
plt.xlabel("Ventanas (1 seg)")
plt.show()

# --- Ejemplo alternativo: evolución de la media de acc_x ---
plt.figure(figsize=(10, 4))
plt.plot(df_features["window"], df_features["acc_x_mean"], marker="o")
plt.title("Evolución de la media de Acc X por ventana")
plt.xlabel("Ventana")
plt.ylabel("Media Acc X")
plt.grid(True)
plt.show()
