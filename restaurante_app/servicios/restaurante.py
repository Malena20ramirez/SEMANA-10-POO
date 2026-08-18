from modelos.producto import Producto
from modelos.usuario import Usuario


class RestauranteServicio:
    def __init__(self, productos_iniciales: list[Producto] | None = None) -> None:
        self._productos: list[Producto] = productos_iniciales.copy() if productos_iniciales else []
        self._usuarios: list[Usuario] = []
        self._pedidos: dict[str, str] = {}

    def cargar_productos(self, productos: list[Producto]) -> None:
        self._productos = productos.copy()
        self._pedidos.clear()

    def registrar_producto(self, producto: Producto) -> bool:
        if self.buscar_producto(producto.id_producto) is not None:
            return False

        self._productos.append(producto)
        return True

    def buscar_producto(self, id_producto: str) -> Producto | None:
        id_producto = id_producto.strip()
        for producto in self._productos:
            if producto.id_producto == id_producto:
                return producto
        return None

    def actualizar_producto(
        self,
        id_producto: str,
        nuevo_nombre: str,
        nuevo_precio: float,
        nueva_categoria: str,
    ) -> bool:
        producto = self.buscar_producto(id_producto)
        if producto is None:
            return False

        producto.nombre = nuevo_nombre
        producto.precio = nuevo_precio
        producto.categoria = nueva_categoria
        return True

    def eliminar_producto(self, id_producto: str) -> bool:
        producto = self.buscar_producto(id_producto)
        if producto is None:
            return False
        if id_producto.strip() in self._pedidos:
            return False

        self._productos.remove(producto)
        return True

    def listar_productos(self) -> list[Producto]:
        return self._productos.copy()

    def contar_productos(self) -> int:
        return len(self._productos)

    def registrar_usuario(self, usuario: Usuario) -> bool:
        if self.buscar_usuario(usuario.identificacion) is not None:
            return False

        self._usuarios.append(usuario)
        return True

    def buscar_usuario(self, identificacion: str) -> Usuario | None:
        identificacion = identificacion.strip()
        for usuario in self._usuarios:
            if usuario.identificacion == identificacion:
                return usuario
        return None

    def actualizar_usuario(self, identificacion: str, nuevo_nombre: str) -> bool:
        usuario = self.buscar_usuario(identificacion)
        if usuario is None:
            return False

        usuario.nombre = nuevo_nombre
        return True

    def eliminar_usuario(self, identificacion: str) -> bool:
        usuario = self.buscar_usuario(identificacion)
        if usuario is None:
            return False
        if identificacion.strip() in self._prestamos.values():
            return False

        self._usuarios.remove(usuario)
        return True

    def listar_usuarios(self) -> list[Usuario]:
        return self._usuarios.copy()

    def prestar_producto(self, id_producto: str, identificacion_usuario: str) -> bool:
        producto = self.buscar_producto(id_producto)
        usuario = self.buscar_usuario(identificacion_usuario)

        if producto is None or usuario is None:
            return False
        if not producto.disponible:
            return False

        producto.prestar()
        self._prestamos[producto.id_producto] = usuario.identificacion
        return True

    def obtener_identificacion_prestamo(self, id_producto: str) -> str | None:
        return self._prestamos.get(id_producto.strip())

    def obtener_categorias_unicas(self) -> set[str]:
        categorias: set[str] = set()
        for producto in self._productos:
            categorias.add(producto.categoria)
        return categorias

    def existe_categoria(self, categoria: str) -> bool:
        return categoria.strip() in self.obtener_categorias_unicas()
