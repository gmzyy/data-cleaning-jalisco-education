
import pandas as pd
from scipy.io import arff

# Cargar el CSV original
df = pd.read_csv("educacion_reducido.csv", encoding="utf-8", on_bad_lines="skip")

# Filtrar GRAPROES > 0
df = df[df["GRAPROES"] > 0]

# Seleccionar solo las columnas numéricas necesarias para modelos
columnas_utiles = [
    "P15YM_AN", "P15PRI_IN", "P15PRI_CO",
    "P15SEC_IN", "P15SEC_CO", "P15YM_SE",
    "P18YM_PB", "GRAPROES"
]
df = df[columnas_utiles]

# Guardar como CSV limpio
df.to_csv("educacion_reducido_filtrado.csv", index=False)

# Crear archivo ARFF manualmente (Weka-friendly)
with open("educacion_reducido_filtrado.arff", "w", encoding="utf-8") as f:
    f.write("@RELATION educacion_reducido_filtrado\n\n")
    for col in df.columns:
        f.write(f"@ATTRIBUTE {col} NUMERIC\n")
    f.write("\n@DATA\n")
    df.to_csv(f, header=False, index=False)

print("✅ Archivo ARFF generado: educacion_reducido_filtrado.arff")
