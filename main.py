# Archivo principal del sistema

# Importaciones
from controller.loginController import LoginController
from DB.database import Conexion
from view.principal import VentanaPrincipal

def main():
    # Creamos las tablas o nos conectamos si ya existe la base de datos
    Conexion.crear_tablas()
    
    # Modulo Login
    controlador_login = LoginController()
    controlador_login.crear_admin()
    controlador_login.ventana.iniciar_ventana()
    
    # Modulo principal
    if controlador_login.rol:
        app = VentanaPrincipal(controlador_login.rol)
        app.iniciar_ventana()

if __name__ == "__main__":
    main()