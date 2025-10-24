"""
Contador de cadenas por letra inicial (Unicode-aware)

Entrada:
     Una cadena de texto con varias subcadenas separadas por comas.
     Una letra opcional que será la letra por defecto 'A'

Salida:
     Número de cadenas que comienzan con la letra objetivo, ignorando mayúsculas/minúsculas y acentos.
    
Supuestos:
     Las cadenas están separadas por comas.
     Se ignoran espacios iniciales en cada cadena.
     Se manejan caracteres con acentos.
"""

import unicodedata

def quitar_tonos(s):
    """Convierte una cadena Unicode a su forma sin acentos."""
    return ''.join(
        c for c in unicodedata.normalize('NFD', s)
        if unicodedata.category(c) != 'Mn'
    )

def contar_cadenas_por_letra(cadenas, letra='A'):
    """Cuenta cuántas cadenas empiezan con la letra objetivo."""
    if not cadenas:
        raise ValueError("No se ingresaron cadenas válidas.")

    letra = quitar_tonos(letra).upper()
    contador = 0

    for item in cadenas.split(','):
        item_limpio = quitar_tonos(item.strip()).upper()
        if item_limpio.startswith(letra):
            contador += 1

    if contador == 0:
        print("No se encontraron cadenas que comiencen con la letra indicada.")
    return contador

if __name__ == "__main__":
    try:
        entrada = input("Ingrese cadenas separadas por comas: ")
        letra_objetivo = input("Ingrese letra objetivo (Enter para 'A'): ") or 'A'
        resultado = contar_cadenas_por_letra(entrada, letra_objetivo)
        print(f"Número de cadenas que comienzan con '{letra_objetivo.upper()}': {resultado}")
    except ValueError as e:
        print(f"Error: {e}")
    """ 
    La normalización unicode es un proceso qu e convierte a forma estandar caracteres con acentos u otros signos diacríticos a su forma base. NFC (Normalization Form Composed) y NFD (Normalization Form Decomposed) NFC combina los caracteres, mientras que NFD los separa. Esto afecta las comparaciones de texto porque dos cadenas visualmente iguales pueden tener códigos diferentes si no están normalizadas y que no es lo mismo "A" que "Á" así que esto facilita las comparaciones y busqueda de carácteres al pasarlo a una forma estandarizada.

    """
