import random

matriz_materia_alumno = [[random.randint(0, 100) for _ in range(500)] for _ in range(6)]
matriz_alumno_materia = [[random.randint(0, 100) for _ in range(6)] for _ in range(500)]

class Busqueda:
    def __init__(self, tipo, matriz):
        self.tipo = tipo
        self.matriz = matriz

    def buscar(self, alumno, materia):
        if self.tipo == "alumno_materia":
            return self.matriz[alumno][materia]
        elif self.tipo == "materia_alumno":
            return self.matriz[materia][alumno]
        else:
            raise ValueError("Tipo de búsqueda no válido")

alumno = 320
materia = 4

busqueda1 = Busqueda("materia_alumno", matriz_materia_alumno)
busqueda2 = Busqueda("alumno_materia", matriz_alumno_materia)

print("=== RESULTADOS DE LA BÚSQUEDA ===")
print("Opción 1 (Materia x Alumno):", busqueda1.buscar(alumno, materia))
print("Opción 2 (Alumno x Materia):", busqueda2.buscar(alumno, materia))
print()

print("=== TABLA DE ALUMNOS ===")
print("Alumno\tM1\tM2\tM3\tM4\tM5\tM6")
for i in range(500):
    print(f"{i+1}\t" + "\t".join(str(m) for m in matriz_alumno_materia[i]))

print()
print("=== TABLA DE MATERIAS ===")
encabezado = "Materia\t" + "\t".join([f"A{i+1}" for i in range(500)])
print(encabezado)
for j in range(6):
    fila = f"M{j+1}\t" + "\t".join(str(matriz_materia_alumno[j][i]) for i in range(500))
    print(fila)

