
from utils import normalizar, obtener_correlativo_formateado
from datetime import datetime
from excepciones import ProductoNoEncontradoError, CantidadInvalidaError
from constantes import CATALOGO, BOLETA, BOLETA_TEMP


class Producto:
    """
    Representa un producto individual en el catálogo.

    Atributos:
       id (int): Identificador único del producto.
       nombre (str): Nombre del producto.
       categoria (str): Categoría a la que pertenece el producto.
       precio (int): Precio unitario del producto.
       
   """
    #constructor
    def __init__(self, id_prod: int, nombre : str, categoria : str, precio: int)-> None:
        self.id = int(id_prod)
        self.nombre = nombre
        self.categoria = categoria
        self.precio = int(precio)

    def __str__(self):
        #uso de formateo para alinear columnas (:<3 significa alineación a la izquierda con ancho 3)
        return (f"{self.id:<3} | {self.nombre:<25} | "
                #uso de replace para cambiar comas por puntos en miles para formato local
                f"{self.categoria:<15} | ${self.precio:,}".replace(",", ".")
                )
    # Convierte el producto a formato CSV para almacenamiento
    def to_csv(self):
        return f"{self.id},{self.nombre},{self.categoria},{self.precio}\n"

class Catalogo:
    """
    Maneja el catálogo de productos, incluyendo carga, guardado y operaciones CRUD (Crear, Leer, Actualizar, Eliminar).
    Atributos:
        CATALOGO (str): Ruta del archivo CSV que almacena el catálogo de productos.
        productos (dict): Diccionario que mapea IDs de productos a objetos Producto.    
    """
    def __init__(self):
        self.productos = {} # Diccionario {id: Producto}
        self.cargar_catalogo()

    def cargar_catalogo(self):
        try:
            with open(CATALOGO, 'r', encoding='utf-8') as f:
                for linea in f:
                    # Separar línea en campos (id, nombre, categoria, precio)
                    datos = linea.strip().split(',')
                    if len(datos) == 4:
                        # Crear objeto Producto y agregarlo al diccionario desempaquetando la lista
                        prod = Producto(*datos)
                        self.productos[prod.id] = prod
        except (IOError, ValueError) as e:
            print(f"Error al leer el catálogo: {e}")

    def guardar_catalogo(self):
        """
        Guarda el catálogo actual en el archivo en formato CSV  (id,nombre,categoria,precio).
        
        """

        try:
            with open(CATALOGO, 'w', encoding='utf-8') as f:
                for prod in self.productos.values():
                    f.write(prod.to_csv())
        except IOError:
            print("Error crítico: No se pudo guardar el catálogo en disco.")

    def listar(self):
        """
        Muestra todos los productos en el catálogo de forma tabulada.
        
        """
        print("\n=== CATÁLOGO DE PRODUCTOS ===")
        # uso de formateo para alinear columnas :<3 significa alineación a la izquierda con ancho 3
        print(f"{'ID':<3} | {'NOMBRE':<25} | {'CATEGORIA':<15} | PRECIO")
        print("-" * 60)
        # Iterar y mostrar cada producto
        for prod in self.productos.values():
            print(prod)
        # impresión de línea final de separación 
        print("-" * 60)

    def buscar(self, termino : str, por_categoria : bool = False)-> list:
        """
        Busca productos por nombre o categoría.

        Args:
            termino (str): Término de búsqueda.
            por_categoria (bool, optional): Buscar por categoría. 
            Por defecto es False (buscar por nombre).

        Returns:
            list: Lista de productos que coinciden con la búsqueda.
        """
        termino = normalizar(termino)
        resultados = []
        # Iterar sobre productos y buscar coincidencias
        for prod in self.productos.values():
            # Seleccionar campo según criterio de búsqueda (nombre o categoría)
            campo = normalizar(prod.categoria) if por_categoria else normalizar(prod.nombre)
            if termino in campo:
                resultados.append(prod)
        return resultados

    def obtener_producto(self, id_prod : int)-> Producto:
        """
        Obtiene un producto por su ID.
        Args:
            id_prod (int): ID del producto a obtener.

        Raises:
            ProductoNoEncontradoError: Si no se encuentra el producto.

        Returns:
            Producto: El producto correspondiente al ID.
        """
        if id_prod not in self.productos:
            raise ProductoNoEncontradoError(f"El producto con ID {id_prod} no existe.")
        return self.productos[id_prod]

    def agregar_producto(self, id_prod : int, nombre : str, categoria : str, precio : int)-> None:
        """
        Agrega un nuevo producto al catálogo.

        Args:
            id_prod (int): ID del producto a agregar.
            nombre (str): Nombre del producto.
            categoria (str): Categoría del producto.
            precio (int): Precio del producto.
        """
        if id_prod in self.productos:
            print("Error: Ya existe un producto con ese ID.")
            return
        nuevo = Producto(id_prod, nombre, categoria, precio)
        self.productos[id_prod] = nuevo
        self.guardar_catalogo()
        print("Producto creado exitosamente.")

    def actualizar_producto(self, id_prod : int, nombre : str = None,categoria : str = None, precio : int =None)-> None:
        """
        Actualiza un producto existente en el catálogo.

        Args:
            id_prod (int): ID del producto a actualizar.
            nombre (str, optional): Nuevo nombre del producto. Por defecto es None.
            categoria (str, optional): Nueva categoría del producto. Por defecto es None.
            precio (int, optional): Nuevo precio del producto. Por defecto es None.
        """
        prod = self.obtener_producto(id_prod)
        # Actualizar solo los campos que no son None
        if nombre: prod.nombre = nombre
        if categoria: prod.categoria = categoria
        if precio: prod.precio = int(precio)
        self.guardar_catalogo()
        print("Producto actualizado.")

    def eliminar_producto(self, id_prod : int)-> None:
        """
        Elimina un producto del catálogo.

        Args:
            id_prod (int): ID del producto a eliminar.

        Raises:
            ProductoNoEncontradoError: Si no se encuentra el producto.
        """
        if id_prod not in self.productos:
            raise ProductoNoEncontradoError(f"No se puede eliminar: ID {id_prod} no existe.")
        # Eliminar el producto del diccionario
        del self.productos[id_prod]
        self.guardar_catalogo()
        print("Producto eliminado.")

class Carrito:
    """
    Representa un carrito de compras.

    Atributos:
        items (list): Lista de productos en el carrito.
        cliente_nombre (str): Nombre del cliente propietario del carrito.
    """
    def __init__(self, cliente_nombre : str = ""):
        self.items = [] # Lista de diccionarios {'producto': Producto, 'cantidad': int}
        self.cliente_nombre = cliente_nombre
    def agregar(self, producto : Producto, cantidad : int)-> None:
        """
        Agrega un producto al carrito.

        Args:
            producto (Producto): Producto a agregar.
            cantidad (int): Cantidad del producto a agregar.

        Raises:
            CantidadInvalidaError: Si la cantidad es menor o igual a cero.
        """
        if cantidad <= 0:
            raise CantidadInvalidaError("La cantidad debe ser mayor a 0.")
        self.items.append({'producto': producto, 'cantidad': cantidad})
        print(f"Agregado: {producto.nombre} x {cantidad}")

    def ver_detalle(self)-> int:
        """
        Muestra el detalle del carrito.

        Returns:
            int: Total a pagar.
        """
        # Verificar si el carrito está vacío
        if not self.items:
            print("El carrito está vacío.")
            return 0
        
        print("\n=== CARRITO DE COMPRAS ===")
        total = 0
        # Recorrer los elementos del carrito
        for item in self.items:
            p = item['producto']
            c = item['cantidad']
            # Calcular el subtotal y actualizar el total
            subtotal = p.precio * c
            total += subtotal
            # uso de formateo para alinear columnas :<25 significa alineación a la izquierda con ancho 25
            #uso de replace para cambiar comas por puntos en miles para formato local
            linea = f"- {p.nombre:<25} | Cant: {c:<3} | Unit: ${p.precio:,}".replace(",", ".")
            linea += f"  | Sub: ${subtotal:,}".replace(",", ".")
            print(linea)           
        
        print("-" * 50)
        print(f"TOTAL A PAGAR: ${total:,}".replace(",", "."))
        return total

    def vaciar(self):
        self.items.clear()

    def confirmar_compra(self):
        if not self.items:
            print("No se puede comprar: Carrito vacío.")
            return
        resp = input("Esta seguro de confirmar la compra? (s/n): ").lower()
        if resp == 'n':
            print("Compra cancelada. ")
            print("Puede agregar más productos al carrito o volver al menú principal. ")
            return
        elif resp == 's':
            total = self.ver_detalle()
        else:
            print("Opción inválida.")
            return
        
        try:
            with open(BOLETA, "a", encoding="utf-8") as f:
                f.write(f"BOLETA N°: {obtener_correlativo_formateado()} | CLIENTE: {self.cliente_nombre}\n")
                f.write(f"FECHA: {datetime.now():%d-%m-%Y %H:%M:%S} | TOTAL: ${total:,}\n".replace(",", "."))
                for item in self.items:
                    f.write(f" - {item['producto'].nombre} (x{item['cantidad']})\n")
                f.write("="*40 + "\n")
            #escribir boleta actual en un archivo temporal si se desea visualizar
            with open(BOLETA_TEMP, "w", encoding="utf-8") as f:
                f.write(f"BOLETA N°: {obtener_correlativo_formateado()} | CLIENTE: {self.cliente_nombre}\n")
                f.write(f"FECHA: {datetime.now():%d-%m-%Y %H:%M:%S} | TOTAL: ${total:,}\n".replace(",", "."))
                for item in self.items:
                    f.write(f" - {item['producto'].nombre} (x{item['cantidad']})\n")
                f.write("="*40 + "\n")    
            print("\n¡Compra confirmada! Se ha generado el registro.")
            print("\n¡El carrito se ha vaciado automáticamente!")
            self.vaciar()
            resp =input("Deseas visualizar tu boleta? (s/n): ").lower()
            if resp == 's':
                with open(BOLETA_TEMP, "r", encoding="utf-8") as f:
                    print("\n=== BOLETA DE COMPRA ===")
                    print(f.read())
            elif resp == 'n':
                print("No se visualizará la boleta.")
            else:
                print("Opción inválida.")
        except IOError:
            print("Error al guardar el registro de compra.")

class Usuario:
    def __init__(self, nombre : str):   
        """ 
        Inicializa un usuario con un nombre dado.

        Args:
            nombre (str): Nombre del usuario.
        """
        self.nombre = nombre

    def menu(self, catalogo):
        raise NotImplementedError("Este método debe ser implementado por subclases.")

class Admin(Usuario):
    """
    Representa un usuario administrador con capacidades para gestionar el catálogo de productos.

    Args:
        nombre (str): Nombre del administrador.         
    """
    def __init__(self, nombre):
        super().__init__(nombre)
    def menu(self, catalogo : Catalogo)-> None:
        """
        Muestra el menú del administrador.
        Args:
            catalogo (Catalogo): Catálogo de productos.
        """
        while True:
            print(f"\n--- PANEL DE ADMINISTRADOR ({self.nombre}) ---")
            print("1. Listar productos")
            print("2. Crear producto")
            print("3. Actualizar producto")
            print("4. Eliminar producto")
            print("0. Salir al menú principal")
            
            op = input("Seleccione opción: ")
            
            try:
                if op == '1':
                    catalogo.listar()
                elif op == '2':
                    id_p = int(input("ID: "))
                    nom = input("Nombre: ")
                    cat = input("Categoría: ")
                    pre = int(input("Precio: "))
                    catalogo.agregar_producto(id_p, nom, cat, pre)
                elif op == '3':
                    id_p = int(input("ID del producto a actualizar: "))
                    nom = input("Nuevo nombre (Enter para mantener): ")
                    cat = input("Nueva categoría (Enter para mantener): ")
                    pre_str = input("Nuevo precio (Enter para mantener): ")
                    pre = int(pre_str) if pre_str else None
                    catalogo.actualizar_producto(id_p, nom, cat, pre)
                elif op == '4':
                    id_p = int(input("ID del producto a eliminar: "))
                    catalogo.eliminar_producto(id_p)
                elif op == '0':
                    break
                else:
                    print("Opción inválida.")
            except (ValueError, ProductoNoEncontradoError) as e:
                print(f"Error: {e}")

class Cliente(Usuario):
    """
    Representa un usuario cliente con capacidades para explorar el catálogo y gestionar un carrito de compras.

    Args:
        nombre (str): Nombre del cliente.         
    """
    def __init__(self, nombre : str)-> None:
        super().__init__(nombre)
        self.carrito = Carrito(nombre)

    def menu(self, catalogo : Catalogo)-> None:
        """
        Muestra el menú del cliente.
        Args:
            catalogo (Catalogo): Catálogo de productos.
        """
        while True:
            print(f"\n--- MENÚ CLIENTE ({self.nombre}) ---")
            print("1. Ver catálogo")
            print("2. Buscar producto")
            print("3. Agregar al carrito")
            print("4. Ver carrito y total")
            print("5. Confirmar compra")
            print("0. Salir al menú principal")
            
            op = input("Seleccione opción: ")
            
            if op == '1':
                catalogo.listar()
            elif op == '2':
                criterio = input("Buscar por (1) Nombre o (2) Categoría: ")
                if criterio not in ['1', '2']:
                    print("Opción inválida.")
                    continue
                termino = input("Ingrese término de búsqueda: ")
                res = catalogo.buscar(termino, por_categoria=(criterio=='2'))
                print("\nResultados:")
                for p in res: print(p)
                if not res: print("No se encontraron productos.")
            elif op == '3':
                catalogo.listar()
                try:
                    id_p = int(input("ID del producto: "))
                    cant = int(input("Cantidad: "))
                    prod = catalogo.obtener_producto(id_p)
                    self.carrito.agregar(prod, cant)
                except (ValueError, ProductoNoEncontradoError, CantidadInvalidaError) as e:
                    print(f"Error: {e}")
            elif op == '4':
                self.carrito.ver_detalle()
            elif op == '5':
                self.carrito.confirmar_compra()
            elif op == '0':
                break
            else:
                print("Opción inválida.")