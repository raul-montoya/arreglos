nombres = []
artistas = []
duraciones = []
popularidades = []

def agregar_canciones():
    cantidad = int(input("¿Cuántas canciones deseas agregar? "))
    for i in range(cantidad):
        print(f"\nCanción {i+1}:")
        nombre = input("Nombre: ")
        artista = input("Artista: ")
        duracion = float(input("Duración en minutos: "))
        popularidad = int(input("Popularidad (1–100): "))
        
        nombres.append(nombre)
        artistas.append(artista)
        duraciones.append(duracion)
        popularidades.append(popularidad)

def ver_reportes():
    if not nombres:
        print("\nNo hay canciones registradas.")
        return
    
    total_canciones = len(nombres)
    duracion_total = sum(duraciones)
    max_pop = max(popularidades)
    min_pop = min(popularidades)
    promedio_pop = sum(popularidades) / total_canciones
    
    cancion_max = nombres[popularidades.index(max_pop)]
    cancion_min = nombres[popularidades.index(min_pop)]
    
    print("\n--- Reportes ---")
    print(f"Número total de canciones: {total_canciones}")
    print(f"Duración total de la playlist: {duracion_total:.2f} minutos")
    print(f"Canción más popular: {cancion_max} ({max_pop})")
    print(f"Canción menos popular: {cancion_min} ({min_pop})")
    print(f"Promedio de popularidad: {promedio_pop:.2f}")

def buscar_canciones():
    if not nombres:
        print("\nNo hay canciones registradas.")
        return
    
    print("\n--- Buscar canciones ---")
    print("1. Por artista")
    print("2. Por rango de popularidad")
    opcion = input("Elige una opción: ")
    
    if opcion == "1":
        artista_buscar = input("Nombre del artista: ")
        print(f"\nCanciones de {artista_buscar}:")
        for i in range(len(nombres)):
            if artistas[i].lower() == artista_buscar.lower():
                print(f"- {nombres[i]} ({popularidades[i]})")
    elif opcion == "2":
        min_pop = int(input("Popularidad mínima: "))
        max_pop = int(input("Popularidad máxima: "))
        print(f"\nCanciones con popularidad entre {min_pop} y {max_pop}:")
        for i in range(len(nombres)):
            if min_pop <= popularidades[i] <= max_pop:
                print(f"- {nombres[i]} ({popularidades[i]})")
    else:
        print("Opción inválida.")

def playlist_recomendada():
    if not nombres:
        print("\nNo hay canciones registradas.")
        return
    
    promedio_pop = sum(popularidades) / len(popularidades)
    print("\n--- Playlist recomendada ---")
    for i in range(len(nombres)):
        if popularidades[i] > promedio_pop:
            print(f"- {nombres[i]} de {artistas[i]} ({popularidades[i]})")

while True:
    print("\n--- Menú ---")
    print("1. Agregar canciones")
    print("2. Ver reportes")
    print("3. Buscar canciones")
    print("4. Playlist recomendada")
    print("5. Salir")
    
    opcion = input("Elige una opción: ")
    
    if opcion == "1":
        agregar_canciones()
    elif opcion == "2":
        ver_reportes()
    elif opcion == "3":
        buscar_canciones()
    elif opcion == "4":
        playlist_recomendada()
    elif opcion == "5":
        print("Saliendo del programa...")
        break
    else:
        print("Opción inválida, intenta de nuevo.")
