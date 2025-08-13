from . import utils

class VistaPrincipal:
    def __init__(self):
        pass
    
    def limipar_pantalla(self):
        utils.limpiar_pantalla()
        
    def mostrar_menu_principal(self):
        print("="*50)
        print("     SISTEMA ACADEMIA DEV SENIOR")
        print("="*50)
        print("1. gestion estudiantes")
        print("2. gestion de  programas")
        print("3. gestion de matriculas")
        print("0. salir")
        print("="*50)
        
    def obtener_entradas(self, mensaje):
        return utils.obtener_entrada(mensaje)
        
    def mostrar_mensaje_despedida(self):
        print("gracias por usar el sistema de academia dev senior")
        
    def mostrar_opcion_invalida(self):
        utils.mostrar_opcion_invalidad()