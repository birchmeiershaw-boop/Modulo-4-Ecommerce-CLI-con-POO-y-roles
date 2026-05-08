"""
Excepciones personalizadas para el E-commerce
"""


class ProductoNoEncontradoError(Exception):
    """Excepción lanzada cuando un producto no existe en el catálogo"""
    
    def __init__(self, producto_id):
        self.producto_id = producto_id
        super().__init__(f"Producto con ID '{producto_id}' no encontrado en el catálogo")


class CantidadInvalidaError(Exception):
    """Excepción lanzada cuando la cantidad es menor o igual a 0"""
    
    def __init__(self, cantidad):
        self.cantidad = cantidad
        super().__init__(f"Cantidad inválida: {cantidad}. Debe ser mayor a 0")


class CarritoVacioError(Exception):
    """Excepción lanzada cuando se intenta confirmar compra con carrito vacío"""
    
    def __init__(self):
        super().__init__("El carrito está vacío. No se puede confirmar la compra")


class ArchivoError(Exception):
    """Excepción lanzada cuando hay problemas con archivos"""
    
    def __init__(self, mensaje):
        super().__init__(mensaje)