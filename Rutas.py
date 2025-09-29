from collections import deque

# Lista de estaciones
estaciones = {
    1: "San Mateo",
    2: "Terreros Hospital C.V.",
    3: "León XIII",
    4: "La Despensa",
    5: "Bosa",
    6: "Portal Sur - JFK Coop.Financiera",
    7: "Perdomo",
    8: "C.C. Paseo Villa del Río - Madelena",
    9: "Sevillana",
    10: "Venecia",
    11: "Alquería",
    12: "General Santander",
    13: "NQS - CL 38A S.",
    14: "NQS Calle 30 Sur",
    15: "Santa Isabel",
    16: "Comuneros"
}

# Rutas de buses (orden exacto de estaciones)
rutas_buses = {
    "B11": [6,8,10,11,14,15],
    "G11": [15,14,11,10,8,6],
    "B12": [6,7,12,16],
    "G12": [16,12,7,6],
    "D22": [6,9,12,15],
    "G22": [15,12,9,6],
    "C30": [6,8,10,12,15],
    "G30": [15,12,10,8,6],
    "L41": [1,2,5,11,14],
    "G41": [14,11,5,2,1],
    "E42": [1,2,3,4,5,16],
    "G42": [16,5,4,3,2,1],
    "K43": [1,2,3,10,12],
    "G43": [12,10,3,2,1],
    "G45": [1,2,4,5,6],
    "B46": [1,2,5],
    "G46": [5,2,1],
    "M47": [6,7,8,9,11,13,16],
    "G47": [16,13,11,9,8,7,6],
    "A52": [6,7,8,10,11,12,14,15],
    "G52": [15,14,12,11,10,8,7,6]
}

# BFS para encontrar ruta con menos transbordos y tramos
def encontrar_ruta_min_transbordos(origen, destino):
    queue = deque()
    # (estacion_actual, ruta de estaciones, lista de tramos [(bus, lista de estaciones)], bus_actual)
    queue.append((origen, [origen], [], None))
    visitado = set()
    
    while queue:
        est_actual, ruta_est, tramos, bus_actual = queue.popleft()
        
        if est_actual == destino:
            return {"estaciones": ruta_est, "tramos": tramos}
        
        for bus, estaciones_bus in rutas_buses.items():
            if est_actual in estaciones_bus:
                idx_actual = estaciones_bus.index(est_actual)
                # recorrer estaciones siguientes
                for siguiente in estaciones_bus[idx_actual+1:]:
                    # construir nuevo tramo si se cambia de bus
                    if bus == bus_actual and tramos:
                        nuevo_tramos = tramos[:-1] + [(bus, tramos[-1][1] + [siguiente])]
                    else:
                        nuevo_tramos = tramos + [(bus, [est_actual, siguiente])]
                    estado = (siguiente, tuple((b, tuple(es)) for b, es in nuevo_tramos))
                    if estado not in visitado:
                        visitado.add(estado)
                        queue.append((siguiente, ruta_est + [siguiente], nuevo_tramos, bus))
    return {"mensaje": "No se encontró ruta"}

# Captura dinámica de origen y destino
print("Estaciones disponibles:")
for num, nombre in estaciones.items():
    print(f"{num}: {nombre}")

while True:
    try:
        origen_input = int(input("\nIngrese número de estación de ORIGEN: "))
        destino_input = int(input("Ingrese número de estación de DESTINO: "))
        if origen_input not in estaciones or destino_input not in estaciones:
            print("Número de estación inválido. Intente nuevamente.")
            continue
        break
    except ValueError:
        print("Debe ingresar un número válido.")

# Buscar ruta
ruta = encontrar_ruta_min_transbordos(origen_input, destino_input)

# Mostrar resultado
if "mensaje" in ruta:
    print("\n"+ruta["mensaje"])
else:
    print("\nRuta encontrada:")
print("Estaciones recorridas:")
for e in ruta["estaciones"]:
    print(f"{e}: {estaciones[e]}")

print("\nTramos y transbordos:")
for tramo in ruta["tramos"]:
    bus, estaciones_tramo = tramo
    print(f"Tomar bus {bus} desde {estaciones[estaciones_tramo[0]]} hasta {estaciones[estaciones_tramo[-1]]}")
