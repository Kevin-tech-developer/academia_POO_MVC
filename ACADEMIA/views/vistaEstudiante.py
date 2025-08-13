from . import utils

class vistaEstudiante:
    def __init__(self):
        pass
    
    def limipar_pantalla(self):
        utils.limpiar_pantalla()
        
    def mostrar_menu_estudiante(self):
        print("="*50)
        print("     GESTION ESTUDIANTES")
        print("="*50)
        print("1. agregar estudiante")
        print("2. mostrar todos los estudiantes")
        print("3. buscar estudiante por documento")
        print("4. buscar estudiante por email")
        print("5. actualizar estudiante")
        print("6 eliminar estudiante")
        print("0. volver al menu principal")
        print("="*50)
        
    def obtener_entradas(self, mensaje):
        return utils.obtener_entrada(mensaje)
    
    def validar_email(self, email):
        return utils.validar_email(email)
    
    def mostrar_formulario_registrar_estudiente(self):
        print("--AGREGAR ESTUDIANTE--")
        
        documento = utils.obtener_entrada("documento: ")
        if not utils.validar_campo_requerido(documento, "documento"):
            return None
        
        nombre = utils.obtener_entrada("nombre: ")
        if not utils.validar_campo_requerido(nombre, "nombre"):
            return None
        
        apellido = utils.obtener_entrada("apellido: ")
        if not utils.validar_campo_requerido(apellido, "apellido"):
            return None
        
        email = utils.obtener_entrada("email: ")
        if not utils.validar_campo_requerido(email, "email") or  not utils.validar_email(email):
            return None
        
        return {
            "documento": documento,
            "nombre": nombre,
            "apellido": apellido,
            "email": email
        }
        
    def mostrar_estudiantes(self, estudiantes):
        print("---ESTUDIANTES REGISTRADOS---")
        
        if not estudiantes:
            utils.mostrar_lista_vacia("no hay estudiantes registrados")
        else:
            utils.mostrar_contador_registros("estudiantes", len(estudiantes))
            print(f"{'ID':<5} {'DOCUMENTO':<15} {'NOMBRE':<20} {'APELLIDO':<20} {'EMAIL':<30}")
            print("="*90)
            for estudiante in estudiantes:
                print(f"{estudiante.id:<5} {estudiante.documento:<15} {estudiante.nombre:<20} {estudiante.apellido:<20} {estudiante.email:<30}")
        utils.pause_ejecucion()
        
    def mostrar_mensaje_exito(self, mensaje):
        utils.mostrar_mensaje_exitoso(mensaje)
        
    def mostrar_mensaje_error(self, mensaje):
        utils.mostrar_mensaje_error(mensaje)
        
    def mostrar_opcion_invalida(self):
        utils.mostrar_opcion_invalidad()