print("Diferencia entre los diferentes cursos: ")
# en minutos y luego lo convertimos a horas
curso_actual = 90
curso_minimo = 150
curso_crudo1 = 210
curso_promedio = 240
curso_crudo2 = 300
curso_maximo = 420
print(f"Curso Actual: {curso_actual/60:.2f} horas")
print(f"Curso Mínimo: {curso_minimo/60:.2f} horas")
print(f"Curso Crudo 1: {curso_crudo1/60:.2f} horas")
print(f"Curso Promedio: {curso_promedio/60:.2f} horas")
print(f"Curso Crudo 2: {curso_crudo2/60:.2f} horas")
print(f"Curso Máximo: {curso_maximo/60:.2f} horas")

# Ejercicio A
diferencia_minimo = curso_minimo - curso_actual
promedio_suma = curso_minimo + curso_crudo1 + curso_crudo2 + curso_maximo
print("Diferencia en horas entre el curso actual y:")
print(f"el curso mínimo: {diferencia_minimo/60:.2f} horas")
print(f"Diferencia en %: {abs(((curso_actual*100)/curso_minimo)-100):.2f}%")
print(f"el curso máximo: {((curso_maximo - curso_actual)/60):.2f} horas")
print(f"Diferencia en %: {abs(((curso_actual*100)/curso_maximo)-100):.2f}% del curso maximo")
print(f"El promedio entre todos los cursos es: {curso_promedio/60:.2f} horas")
print(f"Diferencia en %: {abs(((curso_actual*100)/curso_promedio)-100):.2f}% del curso promedio")


# Ejercicio B
print("\n\nPorcentaje de material inservible que se reduce en: ")
print(f"Curso promedio: {(curso_crudo2 - curso_promedio) / curso_crudo2 * 100:.2f}% de material inservible")
print(f"Curso actual: {(curso_crudo1 - curso_actual) / curso_crudo1 * 100:.2f}% de material inservible")

# Ejercicio C
print("\n\nVer 10 horas de este curso es equivalente a ver: ")
print(f"El curso mínimo: {10*curso_minimo/curso_actual:.2f} horas del curso mínimo")
print(f"El curso máximo: {10*curso_maximo/curso_actual:.2f} horas del curso máximo")
print(f"El curso promedio: {10*curso_promedio/curso_actual:.2f} horas del curso promedio")
print("\n\nVer 10 horas de otro curso equivale a: ")
print(f"El curso mínimo: {10*curso_actual/curso_minimo:.2f} horas de este curso")
print(f"El curso máximo: {10*curso_actual/curso_maximo:.2f} horas de este curso")
print(f"El curso promedio: {10*curso_actual/curso_promedio:.2f} horas de este curso")


