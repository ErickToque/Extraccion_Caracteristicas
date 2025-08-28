import numpy as np
import pandas as pd
import os

# --- Configuración ---
fs = 50             # frecuencia de muestreo (Hz)
duration = 10       # segundos
samples = fs * duration  # 500 muestras
window_size = fs    # 1 segundo = 50 muestras

# Crear carpetas
os.makedirs("raw_data", exist_ok=True)
os.makedirs("features", exist_ok=True)

# --- Simulación de datos crudos ---
time = np.arange(samples) / fs

# MPU6050 -> aceleración en 3 ejes
acc_x = np.random.normal(0, 1, samples)
acc_y = np.random.normal(0, 1, samples)
acc_z = np.random.normal(9.8, 1, samples)

# MAX30101 -> señal PPG
ppg_ir = np.random.normal(50000, 2000, samples)
ppg_red = np.random.normal(45000, 2000, samples)

# Guardar RAW en carpeta
df_raw = pd.DataFrame({
    "time": time,
    "acc_x": acc_x,
    "acc_y": acc_y,
    "acc_z": acc_z,
    "ppg_ir": ppg_ir,
    "ppg_red": ppg_red
})
df_raw.to_csv("raw_data/raw_signals.csv", index=False)

# --- Función de extracción de características ---
def feature_extraction(signal, prefix="sig"):
    feats = {}
    feats[f"{prefix}_mean"] = np.mean(signal)
    feats[f"{prefix}_std"] = np.std(signal)
    feats[f"{prefix}_min"] = np.min(signal)
    feats[f"{prefix}_max"] = np.max(signal)
    feats[f"{prefix}_rms"] = np.sqrt(np.mean(signal**2))
    feats[f"{prefix}_energy"] = np.sum(signal**2) / len(signal)
    return feats

# --- Extracción por ventanas ---
features_list = []
for i in range(0, samples, window_size):
    window = df_raw.iloc[i:i+window_size]

    feats = {}
    feats.update(feature_extraction(window["acc_x"], "acc_x"))
    feats.update(feature_extraction(window["acc_y"], "acc_y"))
    feats.update(feature_extraction(window["acc_z"], "acc_z"))
    feats.update(feature_extraction(window["ppg_ir"], "ppg_ir"))
    feats.update(feature_extraction(window["ppg_red"], "ppg_red"))
    feats["window"] = i // window_size  # número de ventana
    features_list.append(feats)

# Guardar features en carpeta
df_features = pd.DataFrame(features_list)
df_features.to_csv("features/extracted_features.csv", index=False)

print("✅ Datos crudos guardados en raw_data/raw_signals.csv")
print("✅ Features extraídas guardadas en features/extracted_features.csv")
print(df_features.head())
