import logging

logging.basicConfig(
    filename="errores_notas.log",
    level=logging.WARNING,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

notas = []
while len(notas) < 3:

    entrada = input(f"Ingrese una nota {len(notas)+1} (0 a 10): ").strip()
    try:
        nota = float(entrada)

        while nota < 0 or nota > 10:
            print("Error: La nota debe estar entre 0 y 10.")
            logging.warning(
                "La nota ingresada no está en el rango permitido: %r", nota)
            entrada = input(f"Ingrese una nota (0 a 10): ").strip()
            nota = float(entrada)

        """
        if nota < 0 or nota > 10:
            raise ValueError("La nota debe estar entre 0 y 10.")
        """
    except ValueError:
        print("Error: Ingrese un número válido entre 0 y 10.")

        logging.exception(
            "No se  pude convetir la entrada a numero: %r", entrada
        )
        continue
    notas.append(nota)
    print("Notas ingresadas:", notas)

promedio = sum(notas) / len(notas)

print(f"Promedio de notas: {notas}")
print(f"Promedio de notas: {promedio}")
