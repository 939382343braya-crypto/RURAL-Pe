"""Validaciones reutilizables para los datos del centro de salud."""
from datetime import datetime


def _solo_digitos_ascii(valor):
    return bool(valor) and all("0" <= caracter <= "9" for caracter in valor)


def campo_obligatorio(valor, etiqueta):
    valor = str(valor).strip()
    if not valor:
        raise ValueError(f"El campo {etiqueta} es obligatorio.")
    return valor


def validar_dni(dni):
    dni = campo_obligatorio(dni, "DNI")
    if not _solo_digitos_ascii(dni):
        raise ValueError("El DNI solo debe contener números.")
    if len(dni) != 8:
        raise ValueError("El DNI debe tener exactamente 8 dígitos.")
    return dni


def validar_texto_persona(texto, etiqueta="nombre"):
    texto = campo_obligatorio(texto, etiqueta)
    letras = texto.replace(" ", "")
    if len(letras) < 3 or not letras.isalpha():
        raise ValueError(f"El {etiqueta} debe contener al menos 3 letras y no llevar números.")
    if len(set(letras.lower())) == 1:
        raise ValueError(f"El {etiqueta} no puede estar formado por una sola letra repetida.")
    return " ".join(palabra.capitalize() for palabra in texto.split())


def validar_edad(edad):
    edad = campo_obligatorio(edad, "edad")
    if not _solo_digitos_ascii(edad) or not 0 <= int(edad) <= 120:
        raise ValueError("La edad debe ser un número entre 0 y 120.")
    return int(edad)


def validar_comunidad(comunidad):
    return validar_texto_persona(comunidad, "comunidad o zona")


def validar_fecha(fecha):
    fecha = campo_obligatorio(fecha, "fecha")
    try:
        datetime.strptime(fecha, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Use el formato de fecha AAAA-MM-DD.")
    return fecha


def validar_hora(hora):
    hora = campo_obligatorio(hora, "hora")
    if len(hora) != 5 or hora[2] != ":":
        raise ValueError("Use el formato de hora HH:MM.")
    if not _solo_digitos_ascii(hora[:2]) or not _solo_digitos_ascii(hora[3:]):
        raise ValueError("Use el formato de hora HH:MM.")
    try:
        datetime.strptime(hora, "%H:%M")
    except ValueError:
        raise ValueError("Use el formato de hora HH:MM.")
    return hora


def validar_cantidad(cantidad):
    cantidad = campo_obligatorio(cantidad, "cantidad")
    if not _solo_digitos_ascii(cantidad) or int(cantidad) <= 0:
        raise ValueError("La cantidad debe ser un número entero mayor que cero.")
    return int(cantidad)
