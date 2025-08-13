import sys
from views.vistaPrincipal import VistaPrincipal
from controller.controllerEstudiante import ControllerEstudiante
from views.vistaEstudiante import vistaEstudiante
from models.estudiante import Estudiante


class AcademiaApp:
    def __init__(self):
        #controlador
        self.controlador_estudiente = ControllerEstudiante()
        #vista
        self.vista_principal = VistaPrincipal()
        self.vista_estudiante = vistaEstudiante()
        #counters
        self.estudiente_id_conter = 1
        
    def gestion_estudiante(self):
        while True:
            self.vista_principal.limipar_pantalla()
            self.vista_estudiante.mostrar_menu_estudiante()
            opcion = self.vista_estudiante.obtener_entradas("selecione una opcion: ")
            
            if opcion == '1':
                self.agregar_estudiante()
                
            elif opcion == '2':
                self.mostrar_estudiantes()
            elif opcion == '3':
                pass
            elif opcion == '4':
                pass
            elif opcion == '5':
                pass
            elif opcion == '6':
                pass
            elif opcion == '0':
                self.vista_principal.mostrar_mensaje_despedida()
                break
            else:
                self.vista_estudiante.mostrar_opcion_invalida()
                
    
    def agregar_estudiante(self):
        datos = self.vista_estudiante.mostrar_formulario_registrar_estudiente()
        if datos:
            estudiante = Estudiante(self.estudiente_id_conter, datos['documento'], datos['nombre'], datos['apellido'], datos['email'])
        
        if self.controlador_estudiente.agregar_estudiante(estudiante):
            self.estudiente_id_conter +=1
            self.vista_estudiante.mostrar_mensaje_exito("estudiante agregado exitosamente") 
        else:
            self.vista_estudiante.mostrar_mensaje_error("ya existe un estudiante con ese documento o email")
            
    def mostrar_estudiantes(self):
        estudiantes = self.controlador_estudiente.mostrar_estudiantes()
        self.vista_estudiante.mostrar_estudiantes(estudiantes)
        
    def ejecutar(self):
        while True:
            self.vista_principal.limipar_pantalla()
            self.vista_principal.mostrar_menu_principal()
            opcion = self.vista_principal.obtener_entradas("selecione una opcion: ")
            
            if opcion == '1':
                self.gestion_estudiante()
            elif opcion == '2':
                pass
            elif opcion == '3':
                pass
            elif opcion == '0':
                self.vista_principal.mostrar_mensaje_despedida()
                sys.exit(0)
            else:
                self.vista_principal.mostrar_opcion_invalida()
                
if __name__ == "__main__": #ejecutar la app si la funcio esta en este archivo
    app = AcademiaApp()
    try:
        app.ejecutar()
    except KeyboardInterrupt:
        print("gracias por usar el sistema de academia")
        sys.exit(0)