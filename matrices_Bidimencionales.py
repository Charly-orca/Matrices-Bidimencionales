# carlos_Alberto_ochoa
# 362
# 1.

runners, times = ["Juan", "Carlos", "Pedro", "Roberto", "Raúl", "David"], {}

# 1. Captura de datos (con validación de rango 10.1-10.5)
print("--- Registro de Tiempos (6 carreras por atleta) ---")
for r in runners:
    print(f"\nAtleta: {r}")
    times[r] = []
    for i in range(6):
        while True:
            try:
                # Captura y validación de rango en una línea
                t = float(input(f"  Tiempo carrera {i + 1} (10.1-10.5): "))
                if 10.1 <= t <= 10.5: break
                print("Error: El tiempo debe estar entre 10.1 y 10.5.")
            except ValueError:
                print("Error: Ingrese un número válido.")
        times[r].append(t)

# 2. Filtrado de atletas elegibles (ningún tiempo > 10.4)
# Usamos una 'dict comprehension' para filtrar
eligible = {r: ts for r, ts in times.items() if all(t <= 10.4 for t in ts)}

# 3. Mostrar Matriz (Información completa)
print("\n--- Matriz de Tiempos Generada ---")
for runner, t_list in times.items():
    # Se añade un indicador (*) si el atleta fue descalificado (no elegible)
    status = "" if runner in eligible else " (Descalificado: > 10.4s)"
    print(f"{runner.ljust(8)}: {t_list}{status}")

# 4. Determinar y Mostrar Clasificados (si hay elegibles)
print("\n--- Atletas Clasificados ---")
if eligible:
    # Criterio 1: Mejor tiempo (el mínimo del mínimo)
    # Encontramos al corredor (r) cuya lista (eligible[r]) tiene el valor mínimo (min)
    clasificado_mejor_tiempo = min(eligible, key=lambda r: min(eligible[r]))

    # Criterio 2: Mejor promedio (el mínimo de la suma)
    # Encontramos al corredor (r) cuya suma de tiempos (sum(eligible[r])) es la mínima
    # (No es necesario dividir por 6 para la comparación)
    clasificado_mejor_promedio = min(eligible, key=lambda r: sum(eligible[r]))

    print(
        f"1. Por Mejor Tiempo: {clasificado_mejor_tiempo} (Mejor carrera: {min(eligible[clasificado_mejor_tiempo]):.2f}s)")
    print(
        f"2. Por Mejor Promedio: {clasificado_mejor_promedio} (Promedio: {sum(eligible[clasificado_mejor_promedio]) / 6:.2f}s)")
else:
    print("Ningún atleta cumplió el requisito de no exceder 10.4 segundos.")