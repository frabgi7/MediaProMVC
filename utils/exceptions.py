
class ErrorAplicacion(Exception):
    """Excepción base del sistema."""
    pass


class ErrorValidacion(ErrorAplicacion):
    """Error cuando los datos no cumplen las validaciones."""
    pass


class RegistroNoEncontrado(ErrorAplicacion):
    """Error cuando no se encuentra un registro."""
    pass


class ErrorBaseDatos(ErrorAplicacion):
    """Error relacionado con las operaciones de base de datos."""
    pass


class ErrorOperacion(ErrorAplicacion):
    """Error al realizar una operación del sistema."""
    pass
