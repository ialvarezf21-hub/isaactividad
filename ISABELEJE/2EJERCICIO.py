import math 

class Estudiante:
    def __init__(self, nombre: str = "Estudiante"):
        self.nombre = nombre
        self.notas = []

    def agregar_nota(self, nota: float):
        if 0 <= nota <= 100:
            self.notas.append(nota)
        else:
            print(f" error: La nota {nota} no es válida. Debe estar entre 0 y 100.")

    def calcular_promedio(self) -> int: 
        if not self.notas:
            return 0
        promedio_exacto = sum(self.notas) / len(self.notas)
        return math.ceil(promedio_exacto) 

    def estado(self, nota_minima_aprobatoria: int = 60) -> str:
        promedio = self.calcular_promedio()
        if promedio >= nota_minima_aprobatoria:
            return "Aprobado"
        else:
            return "Reprobado"

    def mostrar_informacion(self):
        promedio = self.calcular_promedio()
        resultado = self.estado()
        print("\n" + "="*30)
        print(f"Nombre: {self.nombre}")
        print(f"Notas: {self.notas}")
        print(f"Promedio: {promedio}")
        print(f"Estado: {resultado}")
        print("="*30)

alumno = Estudiante(input("Ingrese el nombre del estudiante: "))
nota1 = float(input("Ingrese la primera nota (0-100): "))
nota2 = float(input("Ingrese la segunda nota (0-100): "))
nota3 = float(input("Ingrese la tercera nota (0-100): "))

alumno.agregar_nota(nota1)
alumno.agregar_nota(nota2)
alumno.agregar_nota(nota3)

alumno.mostrar_informacion()
