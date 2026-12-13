# Archivo controlador de usuarios

# Importaciones
from model.usuarioModel import Usuario


class UsuarioController:

    ROLES = ("Administrador", "Vendedor","Repositor")
    MIN_LARGO_CONTRASENIA = 6

    def validar(self, usuario, contrasenia, rol):
        """ Funcion que valida que los datos del usuario sean obligatorios y cumplan los requisitos. Lanza ValueError si los datos no son válidos."""
        if not usuario:
            raise ValueError("El nombre es obligatorio")
        
        
        if len(contrasenia) < self.MIN_LARGO_CONTRASENIA:
            raise ValueError(f"La contraseña debe tener al menos {self.MIN_LARGO_CONTRASENIA} caracteres")
        
        if rol not in self.ROLES:
            raise ValueError("Rol inválido")

    def crear_usuario(self, usuario, contrasenia, rol):
        """Funcion que crea un usuario en la base de datos después de validar sus datos."""
        
        self.validar(usuario, contrasenia, rol)
        nuevo_usuario = Usuario(usuario, contrasenia, rol)
        
        return nuevo_usuario.crear_usuario()

    def traer_usuarios(self):
        """Funcion que pasa todos los usuarios en la base de datos a la vista."""
        return Usuario.listar_usuario()

    def traer_usuario(self, id):
        """Funcion que pasa a un usuario a la vista."""
        return Usuario.obtener_usuario(id)

    def editar_usuario(self, id, usuario, contrasenia, rol):
        """Funcion que modifica un usuario de la base de datos después de validar sus datos."""
        
        self.validar(usuario, contrasenia, rol)
        usuario_editado = Usuario(usuario, contrasenia, rol)
        return usuario_editado.editar_usuario(id)

    def eliminar_usuario(self, id):
        """Funcion que elimina el usuario de la base de datos"""
        return Usuario.eliminar_usuario(id)
