class Producto:
    def __init__(self, id_producto: int, nombre: str, precio: float, categoria: str) -> None:
        self._id_producto = id_producto
        self._nombre = nombre
        self._precio = precio
        self._categoria = categoria
        self._disponible = True

    @property
    def id_producto(self) -> int:
        return self._id_producto

    @id_producto.setter
    def producto(self, valor: int) -> None:
        if valor <= 0:
            raise ValueError("El ID del producto debe ser un número positivo.")
        self._producto = valor

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El nombre no puede estar vacio.")
        self._nombre = valor.strip()

    @property
    def precio(self) -> float:
        return self._precio

    @precio.setter
    def precio(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("El precio no puede ser negativo.")
        self._precio = valor

    @property
    def categoria(self) -> str:
        return self._categoria

    @categoria.setter
    def categoria(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("La categoria no puede estar vacia.")
        self._categoria = valor.strip()

    @property
    def disponible(self) -> bool:
        return self._disponible

    @property
    def estado(self) -> str:
        if self._disponible:
            return "Disponible"
        return "Prestado"

    def prestar(self) -> bool:
        if not self._disponible:
            return False
        self._disponible = False
        return True

    def devolver(self) -> bool:
        if self._disponible:
            return False
        self._disponible = True
        return True

    def convertir_a_diccionario(self) -> dict:
        return {
            "id_producto": self.id_producto,
            "nombre": self.nombre,
            "precio": self.precio,
            "categoria": self.categoria,
        }

    def __str__(self) -> str:
        return (
            f"Producto: {self.id_producto} | Nombre: {self.nombre} | "
            f"Precio: {self.precio} | Categoria: {self.categoria} | Estado: {self.estado}"
        )
