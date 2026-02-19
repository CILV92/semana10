"""
Clase Inventario: Gestiona la lista de productos de la tienda.
Proporciona métodos para añadir, eliminar, actualizar, buscar y mostrar productos.
Incluye persistencia de datos en archivos y manejo de excepciones.
"""

from producto import Producto
import os

class Inventario:
    def __init__(self, archivo_inventario="inventario.txt"):
        """
        Constructor de la clase Inventario. Inicializa la lista de productos
        y carga los datos desde el archivo si existe.

        Args:
            archivo_inventario (str): Nombre del archivo para persistencia
        """
        self.archivo_inventario = archivo_inventario
        self.productos = []
        self.cargar_inventario_desde_archivo()

    def añadir_producto(self, producto):
        """
        Añade un nuevo producto al inventario.
        Verifica que el ID sea único antes de añadir.

        Args:
            producto (Producto): Producto a añadir

        Returns:
            bool: True si se añadió correctamente, False si el ID ya existe
        """
        # Verificar si el ID ya existe
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print(f"Error: Ya existe un producto con ID {producto.get_id()}")
                return False

        self.productos.append(producto)
        print(f"Producto '{producto.get_nombre()}' añadido correctamente.")
        # Guardar cambios en el archivo
        self.guardar_inventario_en_archivo()
        return True

    def eliminar_producto(self, id_producto):
        """
        Elimina un producto del inventario por su ID.

        Args:
            id_producto (str/int): ID del producto a eliminar

        Returns:
            bool: True si se eliminó correctamente, False si no se encontró
        """
        for i, p in enumerate(self.productos):
            if p.get_id() == id_producto:
                producto_eliminado = self.productos.pop(i)
                print(f"Producto '{producto_eliminado.get_nombre()}' eliminado correctamente.")
                # Guardar cambios en el archivo
                self.guardar_inventario_en_archivo()
                return True

        print(f"Error: No se encontró ningún producto con ID {id_producto}")
        return False

    def actualizar_cantidad(self, id_producto, nueva_cantidad):
        """
        Actualiza la cantidad de un producto por su ID.

        Args:
            id_producto (str/int): ID del producto a actualizar
            nueva_cantidad (int): Nueva cantidad del producto

        Returns:
            bool: True si se actualizó correctamente, False si no se encontró
        """
        for p in self.productos:
            if p.get_id() == id_producto:
                try:
                    p.set_cantidad(nueva_cantidad)
                    print(f"Cantidad del producto '{p.get_nombre()}' actualizada a {nueva_cantidad}.")
                    # Guardar cambios en el archivo
                    self.guardar_inventario_en_archivo()
                    return True
                except ValueError as e:
                    print(f"Error: {e}")
                    return False

        print(f"Error: No se encontró ningún producto con ID {id_producto}")
        return False

    def actualizar_precio(self, id_producto, nuevo_precio):
        """
        Actualiza el precio de un producto por su ID.

        Args:
            id_producto (str/int): ID del producto a actualizar
            nuevo_precio (float): Nuevo precio del producto

        Returns:
            bool: True si se actualizó correctamente, False si no se encontró
        """
        for p in self.productos:
            if p.get_id() == id_producto:
                try:
                    p.set_precio(nuevo_precio)
                    print(f"Precio del producto '{p.get_nombre()}' actualizado a ${nuevo_precio:.2f}.")
                    # Guardar cambios en el archivo
                    self.guardar_inventario_en_archivo()
                    return True
                except ValueError as e:
                    print(f"Error: {e}")
                    return False

        print(f"Error: No se encontró ningún producto con ID {id_producto}")
        return False

    def buscar_productos_por_nombre(self, nombre_busqueda):
        """
        Busca productos por nombre (búsqueda parcial, case-insensitive).

        Args:
            nombre_busqueda (str): Nombre o parte del nombre a buscar

        Returns:
            list: Lista de productos que coinciden con la búsqueda
        """
        productos_encontrados = []
        nombre_busqueda_lower = nombre_busqueda.lower()

        for p in self.productos:
            if nombre_busqueda_lower in p.get_nombre().lower():
                productos_encontrados.append(p)

        return productos_encontrados

    def mostrar_todos_los_productos(self):
        """
        Muestra todos los productos en el inventario.

        Returns:
            list: Lista de todos los productos
        """
        if not self.productos:
            print("El inventario está vacío.")
            return []

        print("\n=== INVENTARIO COMPLETO ===")
        print(f"Total de productos: {len(self.productos)}")
        print("-" * 60)

        for i, p in enumerate(self.productos, 1):
            print(f"{i}. {p}")

        print("-" * 60)
        return self.productos

    def obtener_producto_por_id(self, id_producto):
        """
        Obtiene un producto por su ID.

        Args:
            id_producto (str/int): ID del producto a buscar

        Returns:
            Producto: El producto encontrado o None si no existe
        """
        for p in self.productos:
            if p.get_id() == id_producto:
                return p
        return None

    def esta_vacio(self):
        """
        Verifica si el inventario está vacío.

        Returns:
            bool: True si está vacío, False si tiene productos
        """
        return len(self.productos) == 0

    def guardar_inventario_en_archivo(self):
        """
        Guarda el inventario actual en el archivo especificado.
        Maneja excepciones de archivo y notifica al usuario.
        """
        try:
            with open(self.archivo_inventario, 'w', encoding='utf-8') as archivo:
                for producto in self.productos:
                    archivo.write(producto.to_file_string() + '\n')
            print(f"[OK] Inventario guardado exitosamente en '{self.archivo_inventario}'")
        except PermissionError:
            print(f"[ERROR] Error: No se tienen permisos para escribir en el archivo '{self.archivo_inventario}'")
        except IOError as e:
            print(f"[ERROR] Error de E/S al guardar el inventario: {e}")
        except Exception as e:
            print(f"[ERROR] Error inesperado al guardar el inventario: {e}")

    def cargar_inventario_desde_archivo(self):
        """
        Carga el inventario desde el archivo especificado.
        Maneja excepciones y notifica al usuario sobre el estado.
        """
        if not os.path.exists(self.archivo_inventario):
            print(f"[INFO] El archivo '{self.archivo_inventario}' no existe. Se creará un nuevo inventario.")
            return

        try:
            with open(self.archivo_inventario, 'r', encoding='utf-8') as archivo:
                lineas = archivo.readlines()

                if not lineas:
                    print(f"[INFO] El archivo '{self.archivo_inventario}' está vacío.")
                    return

                productos_cargados = 0
                for numero_linea, linea in enumerate(lineas, 1):
                    linea = linea.strip()
                    if not linea:  # Ignorar líneas vacías
                        continue

                    try:
                        producto = Producto.from_file_string(linea)
                        # Verificar si el ID ya existe en el inventario actual
                        if not any(p.get_id() == producto.get_id() for p in self.productos):
                            self.productos.append(producto)
                            productos_cargados += 1
                        else:
                            print(f"[ADVERTENCIA] Advertencia: ID duplicado '{producto.get_id()}' encontrado en línea {numero_linea}. Producto omitido.")
                    except ValueError as e:
                        print(f"[ADVERTENCIA] Advertencia: Error en línea {numero_linea}: {e}. Línea omitida.")

                if productos_cargados > 0:
                    print(f"[OK] Se cargaron exitosamente {productos_cargados} productos desde '{self.archivo_inventario}'")
                else:
                    print(f"[INFO] No se pudieron cargar productos válidos desde '{self.archivo_inventario}'")

        except PermissionError:
            print(f"[ERROR] Error: No se tienen permisos para leer el archivo '{self.archivo_inventario}'")
        except IOError as e:
            print(f"[ERROR] Error de E/S al cargar el inventario: {e}")
        except Exception as e:
            print(f"[ERROR] Error inesperado al cargar el inventario: {e}")

    def crear_backup(self):
        """
        Crea una copia de seguridad del archivo de inventario actual.

        Returns:
            bool: True si el backup fue exitoso, False en caso contrario
        """
        if not os.path.exists(self.archivo_inventario):
            print("[INFO] No existe archivo de inventario para crear backup.")
            return False

        try:
            import shutil
            from datetime import datetime

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_filename = f"backup_inventario_{timestamp}.txt"

            shutil.copy2(self.archivo_inventario, backup_filename)
            print(f"[OK] Backup creado exitosamente: '{backup_filename}'")
            return True

        except ImportError:
            print("[ERROR] Error: No se puede importar el módulo shutil")
            return False
        except PermissionError:
            print(f"[ERROR] Error: No se tienen permisos para crear el backup")
            return False
        except Exception as e:
            print(f"[ERROR] Error inesperado al crear backup: {e}")
            return False
