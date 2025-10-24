"""
El programa acepta números por argumentos de la línea de comandos o si no hay argumentos pedirá una entrada por input() como una cadena de números separados por comas.

Convierte la entrada en una lista de números (float), validando y detectando entradas vacías o no numéricas.

Si recibe exactamente 3 números imprime la mediana de esos tres (el del medio ordenando esos 3).

Si recibe N números (N≥1) imprime la mediana general: si N es impar el central; si N es par el promedio de los dos centrales.

Mensajes de error claros en caso de entrada vacía o no numérica.
"""

import sys

def obtener_numeros():
    """Lee los números desde argumentos o input y los convierte a float."""
    # Si el usuario pasa argumentos: python mediana.py 1 2 3
    if len(sys.argv) > 1:
        entrada = " ".join(sys.argv[1:])
    else:
        entrada = input("Introduce números separados por comas: ").strip()

    if not entrada:
        print("Error: no ingresaste ningún número.")
        exit(1)

    # Separar por comas y espacios
    partes = [p.strip() for p in entrada.replace(",", " ").split() if p.strip()]

    numeros = []
    for p in partes:
        try:
            numeros.append(float(p))
        except ValueError:
            print(f"Error: '{p}' no es un número válido.")
            exit(1)

    if not numeros:
        print("Error: no se encontraron números válidos.")
        exit(1)

    return numeros


def calcular_mediana(numeros):
    """Calcula la mediana según sea N impar o par."""
    numeros_ordenados = sorted(numeros)
    n = len(numeros_ordenados)
    medio = n // 2

    if n % 2 == 1:
        return numeros_ordenados[medio]
    else:
        return (numeros_ordenados[medio - 1] + numeros_ordenados[medio]) / 2


def main():
    numeros = obtener_numeros()
    n = len(numeros)
    mediana = calcular_mediana(numeros)

    # Mostrar resultado
    if n == 3:
        print("Caso especial: 3 números -> mediana =", int(mediana) if mediana.is_integer() else mediana)
    elif n == 1:
        print("Solo un número -> mediana =", int(mediana) if mediana.is_integer() else mediana)
    else:
        tipo = "N impar" if n % 2 == 1 else "N par (promedio de los dos centrales)"
        print(f"{n} números  {tipo}  mediana =", int(mediana) if mediana.is_integer() else mediana)


if __name__ == "__main__":
    main()
"""
Cuando vamos a ordenar la mediana se puede hacer ordenando toda la lista y poner el número del medio muy eficiente en listas pequeñas ya que son fáciles de entender y de programar. También se puede hacer por medio estructuras más eficientes que son de gran ayuda para listas numerosas aunque es más complicado de entender y de . Además,para aprender cómo funciona la mediana y practicar el flujo de cálculo, ordenar toda la lista es mejor, porque es claro y didáctico.
"""
