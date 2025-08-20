import pandas as pd

# 1. Cargar el archivo CSV original (ajusta la ruta a la tuya)
archivo = r"D:\resageburb_14csv20\RESAGEBURB_14CSV20.csv"
df = pd.read_csv(archivo, encoding='latin1')

# 2. Eliminar columnas innecesarias si existen
df.drop(columns=['ENTIDAD', 'NOM_ENT'], inplace=True, errors='ignore')

# 3. Eliminar filas con "Total" o similares
df = df[~df['NOM_LOC'].astype(str).str.contains('Total', case=False, na=False)]
df = df[~df['NOM_MUN'].astype(str).str.contains('Total', case=False, na=False)]

# 4. Eliminar filas con valores nulos o vacíos en columnas clave
columnas_clave = ['MUN', 'LOC', 'AGEB', 'MZA']
for col in columnas_clave:
    df = df[df[col].notnull()]
    df = df[df[col].astype(str).str.strip() != '']

# 5. Identificar columnas numéricas para conversión
columnas_nombres = ['NOM_MUN', 'NOM_LOC']
columnas_convertir = [col for col in df.columns if col not in columnas_nombres]

# 6. Convertir valores a número, reemplazar errores como "*"
for col in columnas_convertir:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# 7. Reemplazar NaN por 0 en columnas numéricas
df[columnas_convertir] = df[columnas_convertir].fillna(0)

# 8. Eliminar filas donde TODAS las columnas numéricas sean 0
df = df.loc[~(df[columnas_convertir] == 0).all(axis=1)]

# 9. Eliminar columnas que siguen llenas de 0 (opcionales)
df = df.loc[:, (df != 0).any(axis=0)]

# 10. Guardar el archivo limpio
salida = r"D:\resageburb_14csv20\Jalisco_limpio3.csv"
df.to_csv(salida, index=False)

print(f"✅ Limpieza finalizada. Archivo limpio guardado en: {salida}")
