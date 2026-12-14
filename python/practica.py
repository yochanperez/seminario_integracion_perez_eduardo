for ronda in range(1,14):
    if ronda== 4:
        print(f"Ronda {ronda}: Vegeta toma una semilla del ermitaño para recuperarse")
        continue 
    elif ronda== 8:
        print(f"Ronda {ronda}: ¡Vegeta alcanzó el límite de resistencia! Finaliza el entrenamiento.")
        break

    print(f"Ronda {ronda}: Vegeta entrena aumentando su poder.")


guerreros_torneo = {
    "Krilin": 1800,
    "Ten Shin Han": 2500,
    "Piccolo": 7500,
    "Goku": 12000,
    "Yamcha": 900
}

for nombre,poder in guerreros_torneo.items():
    if poder >= 8000:
        print(f"{nombre} clasifica al Torneo del Poder directamente")
    elif  2000 <= poder <= 7999:
        print(f"{nombre} clasifica a la fase de repechaje")
    else:
        print(f"{nombre} queda eliminado del torneo")

energia = 15000

while energia > 0:
    energia -=2500
    print(f"Freezer recibe un impacto. Energía restante: {energia}")
    
    if energia == 5000:
        print("¡Cuidado! Freezer entra en fase crítica")

print("¡Freezer ha sido derrotado!")

for i in range(1,26,2):
    print(f"Frecuencia {i} MHz: Señal estable y registrada.")
    if i == 13:
        print("Frecuencia 13: Interferencia solar detectada. Saltando análisis...")
        continue
    elif i == 21:
        print("Frecuencia 21: ¡Alerta crítica de sobrecarga! Deteniendo escáner.")
        break


patrulleros = {
    "Jaco": {"ki": 1500, "estado": "Activo"},
    "Merus": {"ki": 95000, "estado": "Activo"},
    "Irico": {"ki": 800, "estado": "Inactivo"},
    "Calamis": {"ki": 3200, "estado": "Activo"},
    "Zuno": {"ki": 100, "estado": "Inactivo"}
}