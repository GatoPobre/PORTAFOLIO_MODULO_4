class ErrorTienda(Exception):
    """Clase base para excepciones de la tienda."""
    pass

class ProductoNoEncontradoError(ErrorTienda):
    """Se lanza cuando no se encuentra un producto con el ID especificado."""
    pass

class CantidadInvalidaError(ErrorTienda):
    """Se lanza cuando la cantidad solicitada no es válida (<= 0)."""
    pass