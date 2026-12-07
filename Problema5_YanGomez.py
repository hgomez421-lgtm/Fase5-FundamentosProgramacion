# Nombre: Yan Harrison Gomez Carvajal
# Grupo: 213022_844
# Programa: Ingenieria Multimedia
# Codigo fuente: Autoria propia

def clasificar_jornada(total_horas):
    """
    Clasifica la jornada laboral
    según las horas trabajadas.
    """
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estandar"


# Matriz donde se almacenaran los recursos
recursos = []

dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]

print("=" * 50)
print("CONTROL DE HORAS TRABAJADAS")
print("=" * 50)

# Registro de 4 recursos
for i in range(4):

    nombre = input(f"\nIngrese el nombre del recurso {i + 1}: ")

    fila = [nombre]

    for dia in dias:

        while True:

            try:

                horas = float(
                    input(
                        f"Ingrese las horas trabajadas por "
                        f"{nombre} el {dia}: "
                    )
                )

                # Validaciones
                if horas < 0:
                    print(
                        "Error: las horas no pueden ser negativas."
                    )

                elif horas > 24:
                    print(
                        "Error: un dia no puede tener mas de 24 horas."
                    )

                else:

                    if horas > 8:
                        print(
                            "Aviso: se registran horas extras."
                        )

                    fila.append(horas)
                    break

            except ValueError:

                print(
                    "Error: debe ingresar un valor numerico."
                )

    recursos.append(fila)

# Informe final
print("\n")
print("=" * 50)
print("INFORME FINAL")
print("=" * 50)

for recurso in recursos:

    nombre = recurso[0]

    horas_semana = recurso[1:]

    total_horas = sum(horas_semana)

    clasificacion = clasificar_jornada(total_horas)

    print("\nNombre:", nombre)
    print("Total de horas:", total_horas)
    print("Clasificacion:", clasificacion)
    print("-" * 40)
