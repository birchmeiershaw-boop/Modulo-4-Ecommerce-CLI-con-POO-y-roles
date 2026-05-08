"""
Modelos del E-commerce: Producto, Catalogo, Carrito, Usuario, Admin, Cliente
"""

from datetime import datetime
from excepciones import (
    ProductoNoEncontradoError,
    CantidadInvalidaError,
    CarritoVacioError,
    ArchivoError
)


# =====================================
# CLASE PRODUCTO
# =====================================
class Producto:
    """Representa un producto del catálogo"""
    
    def __init__(self, producto_id, nombre, categoria, precio):
        self.id = producto_id
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
    
    def __str__(self):
        return f"ID: {self.id} | {self.nombre} | {self.categoria} | ${self.precio:,.0f}"
    
    def __repr__(self):
        return f"Producto({self.id}, '{self.nombre}', '{self.categoria}', {self.precio})"
    
    def to_dict(self):
        """Convierte el producto a diccionario para guardar"""
        return {
            'id': self.id,
            'nombre': self.nombre,
            'categoria': self.categoria,
            'precio': self.precio
        }
    
    @staticmethod
    def from_dict(data):
        """Crea un Producto desde un diccionario"""
        return Producto(data['id'], data['nombre'], data['categoria'], data['precio'])


# =====================================
# CLASE CATALOGO (Composición)
# =====================================
class Catalogo:
    """Gestiona la colección de productos"""
    
    def __init__(self):
        self.productos = []  # Composición: Catalogo contiene Productos
    
    def agregar_producto(self, producto):
        """Agrega un producto al catálogo"""
        # Verificar que no exista otro con el mismo ID
        if self.buscar_por_id(producto.id):
            raise ValueError(f"Ya existe un producto con ID '{producto.id}'")
        
        self.productos.append(producto)
        print(f"✅ Producto '{producto.nombre}' agregado correctamente")
    
    def listar_productos(self):
        """Muestra todos los productos del catálogo"""
        if not self.productos:
            print("⚠️  El catálogo está vacío")
            return
        
        print("\n" + "═" * 90)
        print(f"{'ID':<10} {'NOMBRE':<30} {'CATEGORÍA':<20} {'PRECIO':<15}")
        print("═" * 90)
        
        for producto in self.productos:
            print(f"{producto.id:<10} {producto.nombre:<30} {producto.categoria:<20} ${producto.precio:>12,.0f}")
        
        print("═" * 90)
        print(f"Total de productos: {len(self.productos)}\n")
    
    def buscar_por_id(self, producto_id):
        """Busca un producto por su ID"""
        for producto in self.productos:
            if producto.id == producto_id:
                return producto
        return None
    
    def buscar_por_nombre(self, termino):
        """Busca productos que contengan el término en su nombre"""
        termino = termino.lower()
        resultados = [p for p in self.productos if termino in p.nombre.lower()]
        return resultados
    
    def buscar_por_categoria(self, categoria):
        """Busca productos por categoría"""
        categoria = categoria.lower()
        resultados = [p for p in self.productos if categoria in p.categoria.lower()]
        return resultados
    
    def actualizar_producto(self, producto_id, nombre=None, categoria=None, precio=None):
        """Actualiza los datos de un producto"""
        producto = self.buscar_por_id(producto_id)
        
        if not producto:
            raise ProductoNoEncontradoError(producto_id)
        
        if nombre:
            producto.nombre = nombre
        if categoria:
            producto.categoria = categoria
        if precio:
            producto.precio = precio
        
        print(f"✅ Producto '{producto_id}' actualizado correctamente")
    
    def eliminar_producto(self, producto_id):
        """Elimina un producto del catálogo"""
        producto = self.buscar_por_id(producto_id)
        
        if not producto:
            raise ProductoNoEncontradoError(producto_id)
        
        self.productos.remove(producto)
        print(f"✅ Producto '{producto.nombre}' eliminado correctamente")
    
    def guardar_en_archivo(self, nombre_archivo="catalogo.txt"):
        """Guarda el catálogo en un archivo de texto"""
        try:
            with open(nombre_archivo, "w", encoding="utf-8") as archivo:
                archivo.write("ID|NOMBRE|CATEGORIA|PRECIO\n")
                archivo.write("-" * 80 + "\n")
                
                for producto in self.productos:
                    archivo.write(f"{producto.id}|{producto.nombre}|{producto.categoria}|{producto.precio}\n")
            
            print(f"✅ Catálogo guardado en '{nombre_archivo}'")
        
        except Exception as e:
            raise ArchivoError(f"Error al guardar catálogo: {e}")
    
    def cargar_desde_archivo(self, nombre_archivo="catalogo.txt"):
        """Carga el catálogo desde un archivo de texto"""
        try:
            with open(nombre_archivo, "r", encoding="utf-8") as archivo:
                lineas = archivo.readlines()[2:]  # Saltar encabezado
                
                for linea in lineas:
                    partes = linea.strip().split("|")
                    if len(partes) == 4:
                        producto = Producto(partes[0], partes[1], partes[2], float(partes[3]))
                        self.productos.append(producto)
            
            print(f"✅ Catálogo cargado desde '{nombre_archivo}' ({len(self.productos)} productos)")
        
        except FileNotFoundError:
            print(f"⚠️  Archivo '{nombre_archivo}' no encontrado. Se creará uno nuevo al guardar.")
        
        except Exception as e:
            raise ArchivoError(f"Error al cargar catálogo: {e}")


# =====================================
# CLASE ITEM CARRITO
# =====================================
class ItemCarrito:
    """Representa un item dentro del carrito (producto + cantidad)"""
    
    def __init__(self, producto, cantidad):
        if cantidad <= 0:
            raise CantidadInvalidaError(cantidad)
        
        self.producto = producto
        self.cantidad = cantidad
    
    def calcular_subtotal(self):
        """Calcula el subtotal del item"""
        return self.producto.precio * self.cantidad
    
    def __str__(self):
        subtotal = self.calcular_subtotal()
        return f"{self.producto.nombre} x{self.cantidad} - ${self.producto.precio:,.0f} c/u = ${subtotal:,.0f}"


# =====================================
# CLASE CARRITO (Composición)
# =====================================
class Carrito:
    """Gestiona los items del carrito de compras"""
    
    def __init__(self):
        self.items = []  # Composición: Carrito contiene ItemCarrito
    
    def agregar_producto(self, producto, cantidad):
        """Agrega un producto al carrito"""
        if cantidad <= 0:
            raise CantidadInvalidaError(cantidad)
        
        # Verificar si el producto ya está en el carrito
        for item in self.items:
            if item.producto.id == producto.id:
                item.cantidad += cantidad
                print(f"✅ Cantidad actualizada: {item.producto.nombre} ({item.cantidad} unidades)")
                return
        
        # Si no está, crear nuevo item
        item = ItemCarrito(producto, cantidad)
        self.items.append(item)
        print(f"✅ {producto.nombre} agregado al carrito ({cantidad} unidades)")
    
    def ver_carrito(self):
        """Muestra el contenido del carrito"""
        if not self.items:
            print("\n🛒 Tu carrito está vacío\n")
            return
        
        print("\n" + "═" * 90)
        print("🛒 TU CARRITO DE COMPRAS")
        print("═" * 90)
        print(f"{'PRODUCTO':<40} {'CANT.':<8} {'PRECIO UNIT.':<15} {'SUBTOTAL':<15}")
        print("─" * 90)
        
        for item in self.items:
            print(f"{item.producto.nombre:<40} {item.cantidad:<8} ${item.producto.precio:>12,.0f} ${item.calcular_subtotal():>12,.0f}")
        
        print("═" * 90)
        print(f"{'TOTAL A PAGAR:':<64} ${self.calcular_total():>12,.0f}")
        print("═" * 90)
        print()
    
    def calcular_total(self):
        """Calcula el total del carrito"""
        return sum(item.calcular_subtotal() for item in self.items)
    
    def vaciar(self):
        """Vacía el carrito"""
        self.items = []
    
    def esta_vacio(self):
        """Verifica si el carrito está vacío"""
        return len(self.items) == 0


# =====================================
# CLASE USUARIO (Clase base)
# =====================================
class Usuario:
    """Clase base para usuarios del sistema"""
    
    def __init__(self, nombre):
        self.nombre = nombre
    
    def mostrar_menu(self):
        """Método abstracto que será sobrescrito por las clases hijas"""
        raise NotImplementedError("Este método debe ser implementado por las subclases")


# =====================================
# CLASE ADMIN (Herencia)
# =====================================
class Admin(Usuario):
    """Usuario administrador con permisos de gestión del catálogo"""
    
    def __init__(self, nombre):
        super().__init__(nombre)
    
    def mostrar_menu(self):
        """Muestra el menú del administrador"""
        print("\n" + "═" * 60)
        print(f"  MENÚ ADMINISTRADOR - {self.nombre}")
        print("═" * 60)
        print("""
[1] Listar productos
[2] Crear producto nuevo
[3] Actualizar producto
[4] Eliminar producto
[5] Guardar catálogo en archivo
[0] Salir

""")


# =====================================
# CLASE CLIENTE (Herencia)
# =====================================
class Cliente(Usuario):
    """Usuario cliente con permisos de compra"""
    
    def __init__(self, nombre):
        super().__init__(nombre)
        self.carrito = Carrito()  # Composición: Cliente tiene un Carrito
    
    def mostrar_menu(self):
        """Muestra el menú del cliente"""
        print("\n" + "═" * 60)
        print(f"  MENÚ CLIENTE - {self.nombre}")
        print("═" * 60)
        print("""
[1] Ver catálogo de productos
[2] Buscar productos
[3] Agregar producto al carrito
[4] Ver carrito y total
[5] Confirmar compra
[0] Salir

""")
    
    def confirmar_compra(self):
        """Confirma y registra la compra"""
        if self.carrito.esta_vacio():
            raise CarritoVacioError()
        
        # Registrar la orden
        try:
            with open("ordenes.txt", "a", encoding="utf-8") as archivo:
                fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                archivo.write("\n" + "=" * 80 + "\n")
                archivo.write(f"ORDEN - {fecha_hora}\n")
                archivo.write(f"Cliente: {self.nombre}\n")
                archivo.write("-" * 80 + "\n")
                
                for item in self.carrito.items:
                    archivo.write(f"{item.producto.nombre} x{item.cantidad} - ${item.calcular_subtotal():,.0f}\n")
                
                archivo.write("-" * 80 + "\n")
                archivo.write(f"TOTAL: ${self.carrito.calcular_total():,.0f}\n")
                archivo.write("=" * 80 + "\n")
            
            print("\n" + "═" * 60)
            print("  ✅ ¡COMPRA CONFIRMADA EXITOSAMENTE!")
            print("═" * 60)
            print(f"  Total pagado: ${self.carrito.calcular_total():,.0f}")
            print(f"  Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print("  La orden ha sido registrada en 'ordenes.txt'")
            print("═" * 60)
            print()
            
            # Vaciar el carrito
            self.carrito.vaciar()
        
        except Exception as e:
            raise ArchivoError(f"Error al registrar la orden: {e}")