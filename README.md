# 📊 Extracción y Visualización de Características - Sensores (MPU6050 y MAX30101)

Este proyecto muestra un **ejemplo básico de extracción de características** a partir de datos simulados de sensores inerciales (**MPU6050**) y sensores de pulso (**MAX30101**).  

Se generan **datos crudos artificiales (RAW)** durante 10 segundos, se segmentan en **ventanas de 1 segundo** y luego se extraen características estadísticas comunes (media, desviación estándar, mínimo, máximo, RMS, energía, etc.).  
Finalmente, se guardan los datos y se visualizan tanto las señales como las características extraídas.

---

## 📂 Estructura del proyecto

Extraccion_Caracteristicas/
│── src/
│ ├── generar_datos.py # Genera datos crudos y características
│ ├── visualizar_raw.py # Visualiza las señales crudas
│ ├── visualizar_caracteristicas.py # Visualiza las características extraídas
│
│── raw_data/
│ └── raw_signals.csv # Datos crudos simulados (10s)
│
│── features/
│ └── extracted_features.csv # Características por ventana (1s)
│
│── README.md

yaml
Copiar código

---

## ⚙️ Instalación

Clona el repositorio y asegúrate de tener **Python 3.8+** instalado.

```bash
git clone https://github.com/tu_usuario/Extraccion_Caracteristicas.git
cd Extraccion_Caracteristicas
Instala las dependencias necesarias:

bash
Copiar código
pip install pandas numpy matplotlib seaborn
🔹 Si no deseas usar seaborn, el script ya incluye una alternativa con matplotlib puro.

🚀 Uso
Generar datos crudos y extraer características

bash
Copiar código
python src/generar_datos.py
Esto creará:

raw_data/raw_signals.csv

features/extracted_features.csv

Visualizar señales RAW

bash
Copiar código
python src/visualizar_raw.py
Se mostrarán las señales crudas:

Acelerómetro (X, Y, Z) del MPU6050

Señales PPG (IR y RED) del MAX30101

Visualizar características extraídas

bash
Copiar código
python src/visualizar_caracteristicas.py
Se mostrarán:

Heatmap de las características por ventana (1s).

Evolución temporal de alguna característica seleccionada (ejemplo: media de acc_x).
