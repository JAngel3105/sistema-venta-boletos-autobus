import re
from datetime import date, datetime


def validar_venta(datos, ocupados):
    nombre = datos.get("nombre", "").strip()
    fecha_viaje = datos.get("fecha_viaje", "").strip()
    asiento = datos.get("asiento", "").strip()

    if not nombre:
        return "Escribe el nombre completo."
    if len(nombre) < 3:
        return "El nombre debe tener al menos 3 caracteres."
    if not re.fullmatch(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+(?:[ '-][A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+)*", nombre):
        return "El nombre solo puede contener letras, espacios, apóstrofes o guiones."
    if not fecha_viaje:
        return "Selecciona la fecha del viaje."
    try:
        fecha = datetime.strptime(fecha_viaje, "%Y-%m-%d").date()
    except ValueError:
        return "La fecha seleccionada no es válida."
    if fecha < date.today():
        return "No puedes registrar un viaje con una fecha anterior a hoy."
    if not asiento.isdigit():
        return "Selecciona un asiento."
    asiento_num = int(asiento)
    if not 1 <= asiento_num <= 15:
        return "El asiento debe estar entre el 1 y el 15."
    if asiento_num in ocupados:
        return "Ese asiento ya está vendido para la fecha seleccionada."
    return None
