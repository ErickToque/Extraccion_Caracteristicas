import pandas as pd
import matplotlib.pyplot as plt

# Cargar señales crudas
df_raw = pd.read_csv("raw_data/raw_signals.csv")

# --- Graficar ---
fig, axs = plt.subplots(2, 1, figsize=(12, 6), sharex=True)

# Señales MPU6050
axs[0].plot(df_raw["time"], df_raw["acc_x"], label="Acc X")
axs[0].plot(df_raw["time"], df_raw["acc_y"], label="Acc Y")
axs[0].plot(df_raw["time"], df_raw["acc_z"], label="Acc Z")
axs[0].set_ylabel("Aceleración (m/s²)")
axs[0].set_title("Señales crudas - MPU6050")
axs[0].legend(loc="upper right")

# Señales MAX30101
axs[1].plot(df_raw["time"], df_raw["ppg_ir"], label="PPG IR")
axs[1].plot(df_raw["time"], df_raw["ppg_red"], label="PPG RED")
axs[1].set_ylabel("Intensidad PPG")
axs[1].set_xlabel("Tiempo (s)")
axs[1].set_title("Señales crudas - MAX30101")
axs[1].legend(loc="upper right")

plt.tight_layout()
plt.show()
