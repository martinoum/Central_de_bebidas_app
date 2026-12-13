# Archivo controlador del login

# Importaciones
from model.usuarioModel import Usuario
from view.login import Login

class LoginController():

    def __init__(self):
        self.ventana = Login()
        self.rol = None 
        self.ventana.set_comando(self.intentar_login)

    def intentar_login(self):
        """Funcion que valida el login"""
        
        usuario = self.ventana.obtener_usuario()
        contrasenia = self.ventana.obtener_contrasenia()
        
        if not usuario or not contrasenia:
            self.ventana.mostrar_error("Usuario o contraseña vacio.")
            return
        
        rol = Usuario.obtener_rol(usuario,contrasenia)
        
        if rol:
            self.rol = rol 
            self.ventana.mostrar_exito(f"{usuario} verificado con éxito!")
            self.ventana.cerrar_ventana()
        else:
            self.ventana.mostrar_error("Usuario o contraseña incorrectos.")
    
    def crear_admin(self):
        """Funcion que pre crea el administrador siempre que se inicia la app""" 
        try:
            administrador = Usuario("admin","1234","Administrador")
            administrador.crear_usuario()
        except:
            print(f"No se pudo crear el administrador o ya existe.")
