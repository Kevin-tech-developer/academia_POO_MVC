import os #esta libreria se usa para interactuar con el sistema operativo 
import sys #libreria para acceder a variables y funciones especificas del interprete de python y del sistema

def limpiar_pantalla():
    #nt: hace referencia si se esta ejecutando la app en windows
    #os.system(): ejecuta el comando que se especifica en la consola
    #os.name(): ejecuta ese comando si en ombre del sistema en nt
    os.system('cls' if os.name == 'nt' else 'clear')
    
def obtener_entrada(mensaje):
    while True:
        try:
            #strip: elimina espacios no deseados
            return input(mensaje).strip()
        except KeyboardInterrupt:
            print("operacion cancelada por el usuario")
            sys.exit(0) # salir del sistema y cerrar otras variables
            
def validar_email(email):
    return '@' in email and '.' in email

def validar_numero_entero(valor):
    try:
        int (valor)
        return True
    except ValueError:
        return False
    
def convertir_a_entero(valor, valor_por_defecto=None):
    try:
        return int(valor)
    except ValueError:
        return valor_por_defecto
    
def mostrar_mensaje_exitoso(mensaje):
    print(f"👍🏼{mensaje}")
    input("\n Precione Enter para continuar...")

def mostrar_mensaje_error(mensaje):
    print(f"❌{mensaje}")
    input("\n Precione Enter para continuar...")
    
def mostrar_mensaje_info(mensaje):
    print(f"ℹ️{mensaje}")
    input("\n preciones Enter para continuar...")
    
def mostrar_mensaje_advertencia(mensaje):
    print(f"⚠️ Advertencia: {mensaje}")
    input("Precione Enter para continuar...")
    
def mostrar_opcion_invalidad():
    print(f"🚫 Opcion no valida. intente de nuevo")
    input("\n Precione enter para Continuar....")
    
def mostrar_onfirmacion(mensaje):
    respuesta = obtener_entrada(f"{mensaje} (s/n)")
    #retorna true si la respueata contiene algun elemento de la lista
    return respuesta.lower() in ['s','si','y','yes']

def mostrar_tabla_encabezado(titulo, columnas):
    print(f"----{titulo.upper()}----")
    print(columnas)
    print("-"*len(columnas))
    
def mostrar_lista_vacia(mensaje):
    print(f"📫{mensaje}")
    
def validar_campo_requerido(valor, nombre_campo):
    if not valor or not nombre_campo:
        mostrar_mensaje_error("el campo {nombre_campo} es obligatorio")
        return False
    return True

def mostrar_contador_registros(tipo, cantidad):
    if cantidad ==0:
        print(f"📫no hay {tipo} registrados")
    elif cantidad == 1:
        print(f"📝nse encontro 1 {tipo}")
    else:
        print(f" se encontraron {cantidad} {tipo}")
        
def pause_ejecucion():
    input("precione Enter para continuar...")#idea para hacer pausas en menu
    
