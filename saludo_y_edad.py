# saludo_y_edad.py

# Pedimos el nombre del usuario
nombre = input("¿Cómo te llamas? ")

# Pedimos su año de nacimiento
anio_nacimiento = int(input("¿En qué año naciste? "))

# Calculamos la edad (usamos el año actual 2025)
edad = 2025 - anio_nacimiento

# Mostramos el resultado
print("Hola", nombre + "!")
print("Tienes", edad, "años.")
