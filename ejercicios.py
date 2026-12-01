# ==========================================
# EJERCICIO 1: PRESIÓN SISTÓLICA
# ==========================================

sistolica = [118, 135, 142, 110, 128, 155, 121]

# Calcular promedio
promedio = sum(sistolica) / len(sistolica)

print("\n--- EJERCICIO 1 ---")
print("Promedio:", promedio)

# Calcular desviación estándar
suma = 0

for dato in sistolica:
    suma += (dato - promedio) ** 2

desviacion = (suma / len(sistolica)) ** 0.5

print("Desviación estándar:", desviacion)

# Contar lecturas >= 130
contador = 0

for dato in sistolica:
    if dato >= 130:
        contador += 1

print("Lecturas >= 130:", contador)

# Encontrar posiciones
posiciones = []

for i in range(len(sistolica)):
    if sistolica[i] >= 130:
        posiciones.append(i)

print("Posiciones:", posiciones)

# ==========================================
# EJERCICIO 2: GLUCOSA
# ==========================================

glucosa = [
    [95, 102, 99],
    [140, 155, 148],
    [88, 91, 85],
    [110, 118, 125]
]

print("\n--- EJERCICIO 2 ---")

# Promedio por paciente
for i in range(len(glucosa)):
    promedio = sum(glucosa[i]) / len(glucosa[i])
    print("Paciente", i + 1, "promedio:", promedio)

# Promedio por día
dia1 = (glucosa[0][0] + glucosa[1][0] + glucosa[2][0] + glucosa[3][0]) / 4
dia2 = (glucosa[0][1] + glucosa[1][1] + glucosa[2][1] + glucosa[3][1]) / 4
dia3 = (glucosa[0][2] + glucosa[1][2] + glucosa[2][2] + glucosa[3][2]) / 4

print("Promedio día 1:", dia1)
print("Promedio día 2:", dia2)
print("Promedio día 3:", dia3)

# Encontrar el valor máximo
mayor = max(max(fila) for fila in glucosa)

print("Valor máximo:", mayor)

# Encontrar paciente y día del valor máximo
for i in range(len(glucosa)):
    for j in range(len(glucosa[i])):
        if glucosa[i][j] == mayor:
            print("Paciente:", i + 1)
            print("Día:", j + 1)

# ==========================================
# EJERCICIO 3: NORMALIZACIÓN DE DATOS
# ==========================================
datos = [
    [36.5, 72, 95],
    [36.2, 104, 140],
    [37.0, 80, 88],
    [36.8, 65, 110],
    [39.1, 112, 125]
]
print("\n--- EJERCICIO 3 ---")

# Separar columnas
temp = [36.5, 36.2, 37.0, 36.8, 39.1]
fc = [72, 104, 80, 65, 112]
glucosa = [95, 140, 88, 110, 125]

# Obtener mínimos y máximos
min_temp = min(temp)
max_temp = max(temp)

min_fc = min(fc)
max_fc = max(fc)

min_glucosa = min(glucosa)
max_glucosa = max(glucosa)

# Normalizar temperatura
temp_n = [
    (36.5 - min_temp) / (max_temp - min_temp),
    (36.2 - min_temp) / (max_temp - min_temp),
    (37.0 - min_temp) / (max_temp - min_temp),
    (36.8 - min_temp) / (max_temp - min_temp),
    (39.1 - min_temp) / (max_temp - min_temp)
]

# Normalizar frecuencia cardíaca
fc_n = [
    (72 - min_fc) / (max_fc - min_fc),
    (104 - min_fc) / (max_fc - min_fc),
    (80 - min_fc) / (max_fc - min_fc),
    (65 - min_fc) / (max_fc - min_fc),
    (112 - min_fc) / (max_fc - min_fc)
]

# Normalizar glucosa
glucosa_n = [
    (95 - min_glucosa) / (max_glucosa - min_glucosa),
    (140 - min_glucosa) / (max_glucosa - min_glucosa),
    (88 - min_glucosa) / (max_glucosa - min_glucosa),
    (110 - min_glucosa) / (max_glucosa - min_glucosa),
    (125 - min_glucosa) / (max_glucosa - min_glucosa)
]

# Crear matriz normalizada
normalizados = [
    [temp_n[0], fc_n[0], glucosa_n[0]],
    [temp_n[1], fc_n[1], glucosa_n[1]],
    [temp_n[2], fc_n[2], glucosa_n[2]],
    [temp_n[3], fc_n[3], glucosa_n[3]],
    [temp_n[4], fc_n[4], glucosa_n[4]]
]

# Mostrar resultados
print("Datos normalizados:")

for fila in normalizados:
    print(fila)

# Comprobar mínimos y máximos
print("Mínimos:", min(temp_n), min(fc_n), min(glucosa_n))
print("Máximos:", max(temp_n), max(fc_n), max(glucosa_n))