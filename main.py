"""
Interfaz de Usuario en Consola para el Sistema de Gestión de Inventarios.
Proporciona un menú interactivo para gestionar productos del inventario.
"""

from producto import Producto
from inventario import Inventario
import os

def limpiar_pantalla():
    """Limpia la pantalla de la consola."""
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_menu():
    """Muestra el menú principal de opciones."""
    print("\n" + "="*60)
    print("    SISTEMA DE GESTIÓN DE INVENTARIOS MEJORADO")
    print("="*60)
    print("1. Añadir nuevo producto")
    print("2. Eliminar producto por ID")
    print("3. Actualizar cantidad de producto")
    print("4. Actualizar precio de producto")
    print("5. Buscar producto(s) por nombre")
    print("6. Mostrar todos los productos")
    print("7. Crear backup del inventario")
    print("8. Forzar guardado manual")
    print("9. Salir")
    print("="*60)

def obtener_input(mensaje, tipo=str):
    """
    Obtiene input del usuario con validación de tipo.

    Args:
        mensaje (str): Mensaje a mostrar al usuario
        tipo (type): Tipo de dato esperado (str, int, float)

    Returns:
        Valor del tipo especificado o None si hay error
    """
    while True:
        try:
            valor = input(mensaje)
            if tipo == int:
                return int(valor)
            elif tipo == float:
                return float(valor)
            else:
                return valor
        except ValueError:
            print(f"Error: Por favor ingrese un valor válido de tipo {tipo.__name__}")

def añadir_producto(inventario):
    """Función para añadir un nuevo producto al inventario."""
    print("\n--- AÑADIR NUEVO PRODUCTO ---")

    # Obtener datos del producto
    id_producto = obtener_input("ID del producto: ")

    # Verificar si el ID ya existe
    if inventario.obtener_producto_por_id(id_producto):
        print(f"Error: Ya existe un producto con ID {id_producto}")
        return

    nombre = obtener_input("Nombre del producto: ")
    cantidad = obtener_input("Cantidad: ", int)
    precio = obtener_input("Precio: $", float)

    # Crear y añadir el producto
    try:
        producto = Producto(id_producto, nombre, cantidad, precio)
        inventario.añadir_producto(producto)
    except ValueError as e:
        print(f"Error al crear el producto: {e}")

def eliminar_producto(inventario):
    """Función para eliminar un producto por ID."""
    print("\n--- ELIMINAR PRODUCTO ---")

    if inventario.esta_vacio():
        print("El inventario está vacío. No hay productos para eliminar.")
        return

    id_producto = obtener_input("ID del producto a eliminar: ")
    inventario.eliminar_producto(id_producto)

def actualizar_cantidad(inventario):
    """Función para actualizar la cantidad de un producto."""
    print("\n--- ACTUALIZAR CANTIDAD ---")

    if inventario.esta_vacio():
        print("El inventario está vacío. No hay productos para actualizar.")
        return

    id_producto = obtener_input("ID del producto: ")
    nueva_cantidad = obtener_input("Nueva cantidad: ", int)
    inventario.actualizar_cantidad(id_producto, nueva_cantidad)

def actualizar_precio(inventario):
    """Función para actualizar el precio de un producto."""
    print("\n--- ACTUALIZAR PRECIO ---")

    if inventario.esta_vacio():
        print("El inventario está vacío. No hay productos para actualizar.")
        return

    id_producto = obtener_input("ID del producto: ")
    nuevo_precio = obtener_input("Nuevo precio: $", float)
    inventario.actualizar_precio(id_producto, nuevo_precio)

def buscar_productos(inventario):
    """Función para buscar productos por nombre."""
    print("\n--- BUSCAR PRODUCTOS ---")

    if inventario.esta_vacio():
        print("El inventario está vacío. No hay productos para buscar.")
        return

    nombre_busqueda = obtener_input("Ingrese el nombre o parte del nombre a buscar: ")
    productos_encontrados = inventario.buscar_productos_por_nombre(nombre_busqueda)

    if productos_encontrados:
        print(f"\nSe encontraron {len(productos_encontrados)} producto(s):")
        print("-" * 60)
        for i, p in enumerate(productos_encontrados, 1):
            print(f"{i}. {p}")
        print("-" * 60)
    else:
        print(f"No se encontraron productos con el nombre '{nombre_busqueda}'")

def mostrar_todos_los_productos(inventario):
    """Función para mostrar todos los productos del inventario."""
    inventario.mostrar_todos_los_productos()

def crear_backup(inventario):
    """Función para crear un backup del inventario."""
    print("\n--- CREAR BACKUP DEL INVENTARIO ---")
    inventario.crear_backup()

def forzar_guardado(inventario):
    """Función para forzar el guardado manual del inventario."""
    print("\n--- FORZAR GUARDADO MANUAL ---")
    inventario.guardar_inventario_en_archivo()

def main():
    """Función principal del programa."""
    # Crear instancia del inventario
    inventario = Inventario()

    print("¡Bienvenido al Sistema de Gestión de Inventarios!")

    # Bucle principal del programa
    while True:
        mostrar_menu()

        opcion = obtener_input("Seleccione una opción (1-9): ", int)

        if opcion == 1:
            añadir_producto(inventario)
        elif opcion == 2:
            eliminar_producto(inventario)
        elif opcion == 3:
            actualizar_cantidad(inventario)
        elif opcion == 4:
            actualizar_precio(inventario)
        elif opcion == 5:
            buscar_productos(inventario)
        elif opcion == 6:
            mostrar_todos_los_productos(inventario)
        elif opcion == 7:
            crear_backup(inventario)
        elif opcion == 8:
            forzar_guardado(inventario)
        elif opcion == 9:
            print("\n¡Gracias por usar el Sistema de Gestión de Inventarios Mejorado!")
            print("¡Hasta pronto!")
            break
        else:
            print("\nError: Opción no válida. Por favor seleccione una opción entre 1 y 9.")

        # Pausar para que el usuario pueda leer los resultados
        input("\nPresione Enter para continuar...")
        limpiar_pantalla()

if __name__ == "__main__":
    main()
