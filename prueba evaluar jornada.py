from logica import evaluar_jornada, registrar_jornada

PUNTOS = {
    "Cafetería": {
        "papel_carton": 8, "plastico": 12, "vidrio": 2,
        "organicos": 70, "no_aprovechables": 8
    },
    "Bloques académicos": {
        "papel_carton": 15, "plastico": 8, "vidrio": 1,
        "organicos": 5, "no_aprovechables": 6
    },
    "Talleres de mantenimiento": {
        "papel_carton": 0, "plastico": 0, "vidrio": 0,
        "organicos": 0, "no_aprovechables": 75
    },
    "Zonas deportivas": {
        "papel_carton": 5, "plastico": 10, "vidrio": 1,
        "organicos": 12, "no_aprovechables": 7
    } }

PUNTOS2 = {
    "Cafetería": {
        "papel_carton": 8, "plastico": 12, "vidrio": 2,
        "organicos": 70, "no_aprovechables": 8
    },
    "Bloques académicos": {
        "papel_carton": 15, "plastico": 8, "vidrio": 1,
        "organicos": 5, "no_aprovechables": 6 } }

x =evaluar_jornada(PUNTOS2, PUNTOS)
historial = []
#for i in x:
#    print(x[i])

historial = registrar_jornada(x, historial)

for i in x:
    print(i)

print("------------------------")

PUNTOS3 = {
    "Talleres de mantenimiento": {
        "papel_carton": 0, "plastico": 0, "vidrio": 0,
        "organicos": 0, "no_aprovechables": 75
    },
    "Zonas deportivas": {
        "papel_carton": 5, "plastico": 10, "vidrio": 1,
        "organicos": 12, "no_aprovechables": 7
    } }
x =evaluar_jornada(PUNTOS3, PUNTOS)
for i in x:
   print(i)

historial = registrar_jornada(x, historial)


print("------------------------")

for i in historial:
    print(i)
