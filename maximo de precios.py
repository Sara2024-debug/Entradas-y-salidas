"""
máximo de precios desde una cadena

Entrada:
     Una sola cadena con precios separados por comas. Ejemplo: "10, 20, 30.5, -5"
     Puede ingresarse por argumento o por input 
Salida:
     El precio máximo.
     Si el máximo es entero, se muestra sin decimales.
Errores:
    "Error: lista vacía." si no hay números válidos.
    "Error: use solo números." si aparece un valor no numérico.
Casos límite:
    Cadena vacía o solo comas -> "Error: lista vacía."
    Un solo número -> imprime ese número.
    Números negativos permitidos.
"""

import sys

def main():
    # Paso 1: entrada por argumento o por input
    if len(sys.argv) > 1:
        entrada = sys.argv[1]
    else:
        entrada = input("Introduce precios separados por comas: ")

    # Paso 2: separar por comas, limpiar espacios y eliminar campos vacíos
    partes = [p.strip() for p in entrada.split(',') if p.strip() != '']

    if not partes:
        print("Error: lista vacía.")
        return

    # Paso 3: convertir a números y validar
    numeros = []
    for p in partes:
        try:
            numeros.append(float(p))
        except ValueError:
            print("Error: use solo números.")
            return

    # Paso 4: calcular máximo 
    maximo = max(numeros)

    # 5 Mostrar el resultado
    print(int(maximo) if maximo.is_integer() else maximo)

if __name__ == "__main__":
    main()
""" 
Las funciones nativas como  max son herramientas ya hechas por python mientras que para comprender el flujo de cálculo se requiere entender como funciona el proceso paso a paso por lo que si se necesita entender el flujo de calculo las funciones nativas no nos sirven porque la idea es practicar cómo funciona la comparación y el recorrido de datos, no solo obtener el resultado.
"""














