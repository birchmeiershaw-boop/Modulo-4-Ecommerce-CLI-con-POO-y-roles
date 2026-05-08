"""
E-COMMERCE CLI CON POO Y ROLES
Módulo 4 - Programación Avanzada en Python

Sistema de e-commerce con dos roles:
- ADMIN: Gestiona el catálogo de productos
- CLIENTE: Navega, compra y confirma órdenes
"""

from modelos import Producto, Catalogo, Admin, Cliente
from excepciones import (
    ProductoNoEncontradoError,
    CantidadInvalidaError,
    CarritoVacioError,
    ArchivoError
)
from utilidades import limpiar_pantalla, pausar, validar_opcion, validar_numero, confirmar_accion


# =====================================
# CLASE APLICACION (Coordinador)
# =====================================
class Aplicacion:
    """Coordina la ejecución del e-commerce"""
    
    def __init__(self):
        self.catalogo = Catalogo()
        self.inicializar_catalogo()
    
    def inicializar_catalogo(self):
        """Carga o crea el catálogo inicial"""
        try:
            # Intentar cargar desde archivo
            self.catalogo.cargar_desde_archivo()
        except:
            # Si no existe, crear catálogo inicial
            print("⚠️  Creando catálogo inicial...")
            productos_iniciales = [
                Producto("P001", "Laptop Gaming Pro", "Computación", 1299990),
                Producto("P002", "iPhone 14 Pro", "Smartphones", 899990),
                Producto("P003", "Monitor 4K UltraWide", "Monitores", 499990),
                Producto("P004", "Teclado Mecánico RGB", "Accesorios", 89990),
                Producto("P005", "Mouse Gamer Wireless", "Accesorios", 59990),
                Producto("P006", "Audífonos Bluetooth Pro", "Audio", 149990),
            ]
            
            for producto in productos_iniciales:
                try:
                    self.catalogo.agregar_producto(producto)
                except ValueError:
                    pass  # Producto ya existe
    
    def mostrar_bienvenida(self):
        """Muestra pantalla de bienvenida"""
        limpiar_pantalla()
        print("""
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║            🛒 E-COMMERCE CLI - MÓDULO 4 🛒                ║
║                                                            ║
║          Sistema de Compras con POO y Roles               ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
""")
    
    def seleccionar_rol(self):
        """Permite al usuario seleccionar su rol"""
        print("\n¿Cómo deseas ingresar al sistema?\n")
        print("[1] ADMIN - Gestionar catálogo de productos")
        print("[2] CLIENTE - Navegar y comprar productos")
        print("[0] Salir\n")
        
        opcion = validar_opcion("👉 Selecciona tu rol: ", ["1", "2", "0"])
        return opcion
    
    # =====================================
    # FLUJO ADMINISTRADOR
    # =====================================
    def ejecutar_admin(self):
        """Ejecuta el flujo del administrador"""
        nombre = input("\n👤 Ingresa tu nombre (Admin): ").strip() or "Admin"
        admin = Admin(nombre)
        
        while True:
            limpiar_pantalla()
            admin.mostrar_menu()
            
            opcion = input("👉 Selecciona una opción: ").strip()
            
            if opcion == "1":
                self.admin_listar_productos()
            elif opcion == "2":
                self.admin_crear_producto()
            elif opcion == "3":
                self.admin_actualizar_producto()
            elif opcion == "4":
                self.admin_eliminar_producto()
            elif opcion == "5":
                self.admin_guardar_catalogo()
            elif opcion == "0":
                print("\n👋 Saliendo del panel de administrador...\n")
                pausar()
                break
            else:
                print("❌ Opción inválida")
                pausar()
    
    def admin_listar_productos(self):
        """Admin: Lista todos los productos"""
        limpiar_pantalla()
        print("\n📦 LISTADO DE PRODUCTOS\n")
        self.catalogo.listar_productos()
        pausar()
    
    def admin_crear_producto(self):
        """Admin: Crea un nuevo producto"""
        limpiar_pantalla()
        print("\n➕ CREAR NUEVO PRODUCTO\n")
        
        try:
            producto_id = input("ID del producto: ").strip()
            nombre = input("Nombre: ").strip()
            categoria = input("Categoría: ").strip()
            precio = validar_numero("Precio: ", minimo=0, tipo=float)
            
            producto = Producto(producto_id, nombre, categoria, precio)
            self.catalogo.agregar_producto(producto)
        
        except ValueError as e:
            print(f"❌ Error: {e}")
        except Exception as e:
            print(f"❌ Error inesperado: {e}")
        
        pausar()
    
    def admin_actualizar_producto(self):
        """Admin: Actualiza un producto existente"""
        limpiar_pantalla()
        print("\n✏️  ACTUALIZAR PRODUCTO\n")
        
        self.catalogo.listar_productos()
        
        try:
            producto_id = input("ID del producto a actualizar: ").strip()
            
            print("\n(Deja en blanco para no modificar)")
            nombre = input("Nuevo nombre: ").strip() or None
            categoria = input("Nueva categoría: ").strip() or None
            precio_str = input("Nuevo precio: ").strip()
            precio = float(precio_str) if precio_str else None
            
            self.catalogo.actualizar_producto(producto_id, nombre, categoria, precio)
        
        except ProductoNoEncontradoError as e:
            print(f"❌ {e}")
        except ValueError:
            print("❌ Precio inválido")
        except Exception as e:
            print(f"❌ Error: {e}")
        
        pausar()
    
    def admin_eliminar_producto(self):
        """Admin: Elimina un producto"""
        limpiar_pantalla()
        print("\n🗑️  ELIMINAR PRODUCTO\n")
        
        self.catalogo.listar_productos()
        
        try:
            producto_id = input("ID del producto a eliminar: ").strip()
            
            if confirmar_accion(f"¿Eliminar producto '{producto_id}'? (s/n): "):
                self.catalogo.eliminar_producto(producto_id)
            else:
                print("❌ Operación cancelada")
        
        except ProductoNoEncontradoError as e:
            print(f"❌ {e}")
        except Exception as e:
            print(f"❌ Error: {e}")
        
        pausar()
    
    def admin_guardar_catalogo(self):
        """Admin: Guarda el catálogo en archivo"""
        limpiar_pantalla()
        print("\n💾 GUARDAR CATÁLOGO\n")
        
        try:
            self.catalogo.guardar_en_archivo()
        except ArchivoError as e:
            print(f"❌ {e}")
        except Exception as e:
            print(f"❌ Error inesperado: {e}")
        
        pausar()
    
    # =====================================
    # FLUJO CLIENTE
    # =====================================
    def ejecutar_cliente(self):
        """Ejecuta el flujo del cliente"""
        nombre = input("\n👤 Ingresa tu nombre (Cliente): ").strip() or "Cliente"
        cliente = Cliente(nombre)
        
        while True:
            limpiar_pantalla()
            cliente.mostrar_menu()
            
            opcion = input("👉 Selecciona una opción: ").strip()
            
            if opcion == "1":
                self.cliente_ver_catalogo()
            elif opcion == "2":
                self.cliente_buscar_productos()
            elif opcion == "3":
                self.cliente_agregar_al_carrito(cliente)
            elif opcion == "4":
                self.cliente_ver_carrito(cliente)
            elif opcion == "5":
                self.cliente_confirmar_compra(cliente)
            elif opcion == "0":
                print("\n👋 Gracias por tu visita. ¡Hasta luego!\n")
                pausar()
                break
            else:
                print("❌ Opción inválida")
                pausar()
    
    def cliente_ver_catalogo(self):
        """Cliente: Ve el catálogo completo"""
        limpiar_pantalla()
        print("\n📦 CATÁLOGO DE PRODUCTOS\n")
        self.catalogo.listar_productos()
        pausar()
    
    def cliente_buscar_productos(self):
        """Cliente: Busca productos"""
        limpiar_pantalla()
        print("\n🔍 BUSCAR PRODUCTOS\n")
        print("[1] Buscar por nombre")
        print("[2] Buscar por categoría\n")
        
        opcion = validar_opcion("Tipo de búsqueda: ", ["1", "2"])
        termino = input("Término de búsqueda: ").strip()
        
        if opcion == "1":
            resultados = self.catalogo.buscar_por_nombre(termino)
        else:
            resultados = self.catalogo.buscar_por_categoria(termino)
        
        if resultados:
            print(f"\n✅ Se encontraron {len(resultados)} producto(s):\n")
            print("═" * 90)
            for producto in resultados:
                print(producto)
            print("═" * 90)
        else:
            print(f"\n⚠️  No se encontraron productos con '{termino}'")
        
        pausar()
    
    def cliente_agregar_al_carrito(self, cliente):
        """Cliente: Agrega productos al carrito"""
        limpiar_pantalla()
        print("\n➕ AGREGAR AL CARRITO\n")
        
        self.catalogo.listar_productos()
        
        try:
            producto_id = input("ID del producto: ").strip()
            cantidad = validar_numero("Cantidad: ", minimo=1)
            
            producto = self.catalogo.buscar_por_id(producto_id)
            
            if not producto:
                raise ProductoNoEncontradoError(producto_id)
            
            cliente.carrito.agregar_producto(producto, cantidad)
        
        except ProductoNoEncontradoError as e:
            print(f"❌ {e}")
        except CantidadInvalidaError as e:
            print(f"❌ {e}")
        except Exception as e:
            print(f"❌ Error: {e}")
        
        pausar()
    
    def cliente_ver_carrito(self, cliente):
        """Cliente: Ve su carrito"""
        limpiar_pantalla()
        cliente.carrito.ver_carrito()
        pausar()
    
    def cliente_confirmar_compra(self, cliente):
        """Cliente: Confirma la compra"""
        limpiar_pantalla()
        print("\n💳 CONFIRMAR COMPRA\n")
        
        try:
            cliente.carrito.ver_carrito()
            
            if confirmar_accion("¿Confirmar compra? (s/n): "):
                cliente.confirmar_compra()
            else:
                print("❌ Compra cancelada")
        
        except CarritoVacioError as e:
            print(f"❌ {e}")
        except ArchivoError as e:
            print(f"❌ {e}")
        except Exception as e:
            print(f"❌ Error inesperado: {e}")
        
        pausar()
    
    # =====================================
    # MÉTODO PRINCIPAL
    # =====================================
    def ejecutar(self):
        """Método principal que ejecuta la aplicación"""
        while True:
            self.mostrar_bienvenida()
            opcion = self.seleccionar_rol()
            
            if opcion == "1":
                self.ejecutar_admin()
            elif opcion == "2":
                self.ejecutar_cliente()
            elif opcion == "0":
                limpiar_pantalla()
                print("\n" + "═" * 60)
                print("  ¡Gracias por usar nuestro E-commerce! 👋")
                print("═" * 60)
                print()
                break


# =====================================
# PUNTO DE ENTRADA
# =====================================
if __name__ == "__main__":
    app = Aplicacion()
    app.ejecutar()