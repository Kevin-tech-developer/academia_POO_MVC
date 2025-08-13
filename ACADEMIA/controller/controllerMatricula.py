from models.matricula import Matricula
from models.estudiante import Estudiante
from models.programa import Programa

class MontrollerMatricula:
    def __init__(self):
        self.matriculas = []
        
    def agregar_matricula(self,matricula:Matricula ):
        for matriculas in self.matriculas:
            if matriculas.id == matricula.id:
                return False
        self.matriculas.append(matricula)
        return True
    
    def mostrar_matriculas(self):
        return self.matriculas
    
    def mostrar_matricula_id(self, id):
        for matricula in self.matriculas:
            if matricula.id == id:
                return matricula
        return None
    
    def eliminar_matricula(self, id):
        for matricula in self.matriculas:
            if matricula.id == id:
                self.matriculas.remove(matricula)
                return True
        return None