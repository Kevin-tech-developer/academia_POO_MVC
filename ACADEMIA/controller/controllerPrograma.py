from models.programa import Programa

class ControllerPrograma:
    def __init__(self):
        self.programas = []#lista
        
    def agregar_programa(self, programa:Programa):
        for programas in self.programas:
            if programas.id == programa.id:
                return False
            
        self.programas.append(programa)#agregar programa
        return True 
    
    def mostrar_programs(self):
        return self.programas
        
    def mostrar_programa_por_nombre(self, nombre):
        for programa in self.programas:
            if programa.nombre == nombre:
                return programa
        return None
    
    def eliminar_programa(self, id):
        for programa in self.programas:
            if programa.id == id:
                self.programas.remove(programa)
                return True
        return None
            
    def actualizar_programa(self, id, nombre, cohorte):
        for programa in self.programas:
            if programa.id == id:
                programa.nombre = nombre
                programa.cohorte = cohorte
                return True  
        return None  