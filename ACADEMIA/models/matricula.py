class Matricula:
    def __init__(self, id, estudiante, programa):
        self.id = id
        self.estudiante = estudiante.id
        self.programa = programa.id
        
    def __str__(self):
        return f"{self.id}, {self.estudiante}, {self.programa}"
    
    