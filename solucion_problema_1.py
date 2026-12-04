# FASE 5 - EVALUACION FINAL POA
# Curso: Fundamentos de Programacion
# Problema 1: Clasificacion del compromiso de sesiones de clientes

def clasificar_compromiso(duracion, clics):
    """
    Clasifica el compromiso de una sesion segun su duracion y numero de clics.
    Alto: duracion > 180 y clics > 8.
    Bajo: duracion < 60 o clics < 3.
    Medio: cualquier otro caso.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(sesiones):
    """Muestra el ID de cada cliente y su nivel de compromiso."""
    print("\nINFORME DE COMPROMISO DE CLIENTES")
    print("----------------------------------")
    for sesion in sesiones:
        id_cliente, duracion, clics = sesion
        nivel = clasificar_compromiso(duracion, clics)
        print(f"Cliente: {id_cliente} - Compromiso: {nivel}")


def main():
    # Matriz: [ID del cliente, duracion en segundos, numero de clics]
    sesiones = [
        [101, 250, 12],
        [102, 40, 2],
        [103, 120, 5],
        [104, 200, 10],
        [105, 90, 2]
    ]

    mostrar_informe(sesiones)


if __name__ == "__main__":
    main()
