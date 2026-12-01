import pandas as pd
# ===
# EJERCICIO 4 - CARGA Y EXPLORA
# ==========================================

df = pd.read_csv("pacientes.csv")

print("\n========== EJERCICIO 4 ==========")

# Cuantos pacientes y columnas hay
print("Cantidad de pacientes y columnas:")
print(df.shape)

# Columnas con datos faltantes
print("\nDatos faltantes por columna:")
faltantes = df.isna().sum()
print(faltantes[faltantes > 0])

# Tipo de dato de cada columna
print("\nTipo de dato de cada columna:")
print(df.dtypes)


#EJERCICIO 5 - ALERTA CLINICA
# =============

print("\n========== EJERCICIO 5 ==========")

# Pacientes con fiebre y taquicardia
alerta = df[
    (df["temp_c"] >= 38) &
    (df["fc_lpm"] > 100)
]

# Mostrar pacientes encontrados
print("\nPacientes con fiebre y taquicardia:")
print(alerta)

# Cantidad de pacientes
print("\nCantidad de pacientes:")
print(alerta.shape[0])

# Mostrar datos solicitados
print("\nID, temperatura, FC y servicio:")
print(alerta[["id", "temp_c", "fc_lpm", "servicio"]])
# Servicios donde se encuentran
print("\nCantidad por servicio:")
print(alerta["servicio"].value_counts())

#EJERCICIO 6 - IMC Y CLASIFICACION
# ===================
print("\n========== EJERCICIO 6 ==========")
# Crear columna de IMC
df["imc"] = df["peso_kg"] / (df["estatura_m"] ** 2)
# Clasificar pacientes
bins = [0, 18.5, 25, 30, 100]

labels = [
    "Bajo peso",
    "Normal",
    "Sobrepeso",
    "Obesidad"
]

df["categoria_imc"] = pd.cut(
    df["imc"],
    bins=bins,
    labels=labels,
    right=False
)
# Mostrar IMC y clasificación
print("\nIMC y clasificación:")
print(df[["id", "imc", "categoria_imc"]])

# Contar pacientes por categoría
print("\nCantidad por categoría:")
print(df["categoria_imc"].value_counts())

# Pacientes sin IMC
print("\nPacientes sin IMC:")
print(df["imc"].isna().sum())


#EJERCICIO 7 - RESUMEN POR SERVICIO
# ======
print("\n========== EJERCICIO 7 ==========")

resumen = (
    df.groupby("servicio")
    .agg(
        pacientes=("id", "count"),
        temp_promedio=("temp_c", "mean"),
        fc_promedio=("fc_lpm", "mean")
    )
    .round(1)
    .sort_values("fc_promedio", ascending=False)
)

print("\nResumen por servicio:")
print(resumen)
