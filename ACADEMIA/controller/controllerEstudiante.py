from models.estudiante import Estudiante

class ControllerEstudiante:
    def __init__(self):
        self.estudiantes = []
        
    def agregar_estudiante(self, estudiante:Estudiante):
        for estudiantes in self.estudiantes:
            if (estudiantes.documento == estudiante.documento) or (estudiantes.email == estudiante.email):
                return False
            
        self.estudiantes.append(estudiante)
        return True
        
    def mostrar_estudiantes(self):
        return self.estudiantes
            
            
    def mostrar_estudiante_por_documento(self, documento):
        for estudiantes in self.estudiantes:
            if estudiantes.documento == documento:
                return estudiantes
        else:
            return None
        
    def mostrar_estudiante_por_email(self, email):
        for estudiante in self.estudiantes:
            if estudiante.email == email:
                return estudiante
        else:
            return None
        
    def actualizar_estudiante(self, documento, nombre, apellido):
        for estudiantes in self.estudiantes: #forma de verificar si un elemento esta en una coleccion
            if estudiantes.documento == documento:
                estudiantes.nombre = nombre
                estudiantes.apellido = apellido
                return True
        return False

    def eliminar_estudiante(self, documento):
        for estudiante in self.estudiantes:
            if estudiante.documento == documento:
                self.estudiantes.remove(estudiante)#borrar estudiante
                return True
        return False

