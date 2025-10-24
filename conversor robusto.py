"""
Programa que recibe una temperatura en °C  y muestra su equivalente en °F con 2 decimales.
Entrada esperada: Un número (entero o decimal) que representa grados Celsius.
Salida: Temperatura equivalente en grados Fahrenheit con 2 decimales.
Precondición: El valor ingresado debe ser convertible a número.
Postcondición: mostrará el resultado o un mensaje de error si la entrada es inválida.
"""
import sys  # Importamos el módulo sys para leer argumentos desde la línea de comandos

def celsius_a_fahrenheit(celsius):
    """Convierte grados Celsius a Fahrenheit."""
    fahrenheit = celsius * 9 / 5 + 32
    return fahrenheit
def validar_entrada(valor):
    """Verifica si el valor ingresado es un número."""
    try:
        numero = float(valor)  # intenta convertirlo a número decimal
        return numero
    except ValueError:
        # si ocurre un error, significa que no era un número
        print("Error: Debes ingresar un número válido (por ejemplo: 0, -40 o 25).")
        return None
def main():
    """
    Si el usuario pasa un argumento, lo usamos.
    Si no pasa nada, pedimos el valor con input().
    """
    if len(sys.argv) > 1:
        valor = sys.argv[1]
    else:
        valor = input("Ingrese la temperatura en °C: ")

    # Validamos si es número
    numero = validar_entrada(valor)

    if numero is not None:
        # Si la validación fue exitosa, hacemos la conversión
        fahrenheit = celsius_a_fahrenheit(numero)
        # Mostramos el resultado con 2 decimales
        print(f"{numero:.2f} °C equivalen a {fahrenheit:.2f} °F")

if __name__ == "__main__":
    main()
"""
Es útil separar validación de cálculo en módulos distintos porque esto nos puede brindar algunas facilidades como:
podemos usar la función de validación en otros programas sin necesidad de copiar todo el código.
mejora la organización del código
facilita su mantenimiento, es más fácil detectar errores, probar cada parte por separado y reutilizar funciones
"""
