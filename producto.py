"""
Clase Producto: Representa un producto en el inventario de la tienda.
Atributos: ID (único), nombre, cantidad y precio.
"""

class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        """
        Constructor de la clase Producto.

        Args:
            id_producto (str/int): ID único del producto
            nombre (str): Nombre del producto
            cantidad (int): Cantidad disponible en inventario
            precio (float): Precio del producto
        """
        self.id_producto = id_producto
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    # Getters
    def get_id(self):
        """Retorna el ID del producto."""
        return self.id_producto

    def get_nombre(self):
        """Retorna el nombre del producto."""
        return self.nombre

    def get_cantidad(self):
        """Retorna la cantidad del producto."""
        return self.cantidad

    def get_precio(self):
        """Retorna el precio del producto."""
        return self.precio

    # Setters
    def set_nombre(self, nombre):
        """Establece el nombre del producto."""
        self.nombre = nombre

    def set_cantidad(self, cantidad):
        """Establece la cantidad del producto."""
        if cantidad >= 0:
            self.cantidad = cantidad
        else:
            raise ValueError("La cantidad no puede ser negativa")

    def set_precio(self, precio):
        """Establece el precio del producto."""
        if precio >= 0:
            self.precio = precio
        else:
            raise ValueError("El precio no puede ser negativo")

    def __str__(self):
        """Representación en cadena del producto."""
        return f"ID: {self.id_producto} | Nombre: {self.nombre} | Cantidad: {self.cantidad} | Precio: ${self.precio:.2f}"

    def __repr__(self):
        """Representación oficial del producto."""
        return f"Producto({self.id_producto}, '{self.nombre}', {self.cantidad}, {self.precio})"

    def to_file_string(self):
        """Convierte el producto a formato de string para guardar en archivo (CSV)."""
        return f"{self.id_producto},{self.nombre},{self.precio},{self.cantidad}"

    @classmethod
    def from_file_string(cls, file_string):
        """
        Crea un producto desde un string de archivo.

        Args:
            file_string (str): String en formato CSV con los datos del producto

        Returns:
            Producto: Objeto Producto creado desde el string

        Raises:
            ValueError: Si el formato del string es inválido
        """
        try:
            parts = file_string.strip().split(',')
            if len(parts) != 4:
                raise ValueError("Formato de línea inválido: se esperan 4 campos")

            return cls(
                id_producto=parts[0],
                nombre=parts[1],
                precio=float(parts[2]),
                cantidad=int(parts[3])
            )
        except (ValueError, IndexError) as e:
            raise ValueError(f"Error al procesar línea del archivo: {e}")
