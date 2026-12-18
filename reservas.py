"""
Sistema de reservas por consola.

Permite registrar, ver, modificar y eliminar reservas de un alojamiento
de una sola unidad, calculando las noches y evitando que las fechas se crucen.

Autor: Gustavo Alvarez
"""
from datetime import date

reservas = []


def pedir_fecha(mensaje):
    print(mensaje)
    while True:
        try:
            dia = int(input("  Día: "))
            mes = int(input("  Mes: "))
            anio = int(input("  Año: "))
            return date(anio, mes, dia)
        except ValueError:
            print("Fecha no válida, intenta de nuevo.")


def pedir_rango_fechas():
    entrada = pedir_fecha("Fecha de entrada:")
    salida = pedir_fecha("Fecha de salida:")

    while salida <= entrada:
        print("La salida debe ser posterior a la entrada.")
        salida = pedir_fecha("Fecha de salida:")

    return entrada, salida


def hay_cruce(entrada, salida, ignorar=None):
    for posicion, reserva in enumerate(reservas):
        if posicion == ignorar:
            continue
        if entrada < reserva["salida"] and salida > reserva["entrada"]:
            return reserva
    return None


def pedir_rango_disponible(ignorar=None):
    while True:
        entrada, salida = pedir_rango_fechas()
        choque = hay_cruce(entrada, salida, ignorar)

        if choque is None:
            return entrada, salida

        print("Esas fechas se cruzan con la reserva de", choque["nombre"],
              "(" + choque["entrada"].strftime("%d/%m/%Y"), "al",
              choque["salida"].strftime("%d/%m/%Y") + ").")
        print("Elige otras fechas.\n")


def registrar_reserva():
    nombre = ""
    while nombre == "" :
        nombre = input("Nombre del huesped: ").strip()
        if nombre =="":
            print("El nombre no puede estar vacio.")
    entrada, salida = pedir_rango_disponible()
    noches = (salida - entrada).days

    reserva = {
        "nombre": nombre,
        "entrada": entrada,
        "salida": salida,
        "noches": noches
    }

    reservas.append(reserva)
    print("Reserva registrada.\n")


def ver_reservas():
    if len(reservas) == 0:
        print("Aun no hay reservas registradas.\n")
        return

    for numero, reserva in enumerate(reservas, start=1):
        print("Reserva", numero)
        print("Huesped:", reserva["nombre"])
        print("Entrada:", reserva["entrada"].strftime("%d/%m/%Y"))
        print("Salida:", reserva["salida"].strftime("%d/%m/%Y"))
        print("Noches:", reserva["noches"])
        print()


def elegir_reserva():
    if len(reservas) == 0:
        print("Aun no hay reservas registradas.\n")
        return None

    ver_reservas()

    try:
        numero = int(input("Numero de reserva: "))
    except ValueError:
        print("Debes escribir un numero.\n")
        return None

    if numero < 1 or numero > len(reservas):
        print("Esa reserva no existe.\n")
        return None

    return numero - 1


def modificar_fechas():
    indice = elegir_reserva()
    if indice is None:
        return

    reserva = reservas[indice]
    print("Fechas actuales:",
          reserva["entrada"].strftime("%d/%m/%Y"), "al",
          reserva["salida"].strftime("%d/%m/%Y"))

    entrada, salida = pedir_rango_disponible(ignorar=indice)

    reserva["entrada"] = entrada
    reserva["salida"] = salida
    reserva["noches"] = (salida - entrada).days
    print("Fechas actualizadas.\n")


def eliminar_reserva():
    indice = elegir_reserva()
    if indice is None:
        return

    reserva = reservas[indice]
    confirmar = input("¿Eliminar la reserva de " + reserva["nombre"] + "? (s/n): ")

    if confirmar.lower() == "s":
        reservas.pop(indice)
        print("Reserva eliminada.\n")
    else:
        print("No se eliminó nada.\n")


def gestionar_reservas():
    print("--- GESTIONAR RESERVAS ---")
    print("1. Modificar fechas")
    print("2. Eliminar reserva")
    print("3. Volver")
    print("")

    opcion = input("Elige una opcion: ")
    print("------------------")

    if opcion == "1":
        modificar_fechas()
        print("------------------")
    elif opcion == "2":
        eliminar_reserva()
        print("------------------")
    elif opcion == "3":
        print()
        print("------------------")
    else:
        print("Opcion no valida.\n")


# MENU PRINCIPAL
while True:
    print("--- SISTEMA DE RESERVAS ---")
    print("1. Registrar reserva")
    print("2. Ver reservas")
    print("3. Gestionar reservas")
    print("4. Salir")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        print("------------------")
        registrar_reserva()
    elif opcion == "2":
        print("------------------")
        ver_reservas()
    elif opcion == "3":
        print("------------------")
        gestionar_reservas()
    elif opcion == "4":
        print("------------------")
        print("Hasta luego.")
        break
    else:
        print("Opcion no valida.\n")
        