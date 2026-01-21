from pathlib import Path
from constantes import  CORRELATIVOS
import unicodedata

def obtener_correlativo_formateado(nombre_archivo : str = CORRELATIVOS, ancho : int = 6)-> str:
    """
    Obtiene el siguiente número correlativo desde un archivo, lo incrementa,
    lo guarda de nuevo y lo devuelve formateado con ceros a la izquierda.

    Args:
        nombre_archivo (str, optional): por defecto usa el archivo CORRELATIVOS o el que se pase.
        ancho (int, optional): por defecto usa 6 ceros a la izquierda o el que se pase.

    Returns:
        str: Número correlativo formateado con ceros a la izquierda.
    
    """
    numero = 0
    
    try:
        # Leemos el número actual
        with open(nombre_archivo, "r") as f:
            # Leemos el contenido del archivo y eliminamos espacios en blanco
            contenido = f.read().strip()
            # Si el contenido es un número válido, lo convertimos a entero
            if contenido.isdigit():
               numero = int(contenido)
    except FileNotFoundError:
        # Si el archivo no existe, asumimos que es el primer número
        pass
    # Incrementamos el número
    numero += 1
    
    # Guardamos el número actualizado
    with open(nombre_archivo, "w") as f:
        f.write(str(numero))
    
    # Formateamos con ceros a la izquierda según el ancho especificado ejemplo: 000001
    nuevo_numero = numero
    return f"{nuevo_numero:0{ancho}d}"


def normalizar(texto : str) -> str:
    """
    Normaliza texto para búsquedas sin distinción de acentos o mayúsculas.

    Args:
        texto (str): Texto a normalizar.

    Returns:
        str: Texto normalizado.
    """
    # Convertir a minúsculas
    texto = str(texto).lower() 
    # Descompone los caracteres acentuados, diacríticos y los separa en dos (ñ -> n + ˜)
    texto = unicodedata.normalize('NFD', texto)
    # Elimina los caracteres diacríticos (separados en el paso anterior)
    # usando su categoría Unicode 'Mn' (Mark, Nonspacing) que representa los diacríticos:
    # los acentos (´), las diéresis (¨) y la virgulilla de la ñ (~)
    return "".join(c for c in texto if unicodedata.category(c) != 'Mn')