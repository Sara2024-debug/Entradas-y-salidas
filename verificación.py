"""
Verificación simple de registro:
    1. Ingresar email.
    2. Validar formato básico de email.
    3. Generar un código aleatorio de 6 dígitos.
    4. Pedir al usuario que ingrese el código.
    5. Verificar si el código ingresado coincide con el generado.

Entradas:
email ingresado por el usuario.
código ingresado por el usuario.

Salidas:
mensajes de error o éxito según validaciones.

Precondiciones:
El email debe contener al menos un '@' y un '.' después del '@'.
El código generado es numérico de 6 dígitos.

Postcondiciones:
El usuario recibe mensaje de éxito si el código coincide, o mensaje de error en caso contrario.

Casos de error:
Email sin formato válido (p.ej. "usuarioexample.com").
Código ingresado incorrecto.
"""

import random

def validar_email(email):
    """
    Valida un email básico: contiene '@' y '.' después del '@'.
    Retorna True si es válido, False si no.
    """
    if "@" not in email:
        return False
    usuario, dominio = email.split("@", 1)
    if "." not in dominio:
        return False
    return True

def generar_codigo():
    """Genera un código aleatorio de 6 dígitos como string"""
    return f"{random.randint(0, 999999):06}"

def verificar_codigo(codigo_correcto, codigo_ingresado):
    """
    Compara el código ingresado con el correcto.
    Retorna True si coinciden, False si no.
    """
    return codigo_correcto == codigo_ingresado

def main():
    email = input("Ingresa tu email: ")

    if not validar_email(email):
        print("Error: email inválido.")
        return  # Termina el programa si email es inválido

    codigo = generar_codigo()
    print(f"Se ha generado un código de 6 dígitos para ti: {codigo}")  # Simula envío de código

    codigo_ingresado = input("Ingresa el código recibido: ")

    if verificar_codigo(codigo, codigo_ingresado):
        print("Éxito: código verificado correctamente.")
    else:
        print("Error: código incorrecto.")

if __name__ == "__main__":
    main()
"""
Separar en módulos dentro del mismo archivo tiene muchos beneficios como por ejemplo:
Mejorar la legibilidad del código.
Facilitar la depuración si algo falla.
Permitir reutilizar funciones en otros proyectos.
Ayudar a comprender el flujo completo paso a paso sin mezclar procesos.
"""
