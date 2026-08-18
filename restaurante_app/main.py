from pathlib import Path

from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.archivo_servicio import ArchivoServicio
from servicios.restaurante import RestauranteServicio

OPCIONES_MENU = (
    ("1", "Registrar producto"),
    ("2", "Buscar producto"),
    ("3", "Actualizar producto"),
    ("4", "Eliminar producto"),
    ("5", "Listar productos"),
    ("6", "Registrar usuario"),
    ("7", "Buscar usuario"),
    ("8", "Actualizar usuario"),
    ("9", "Eliminar usuario"),
    ("10", "Listar usuarios"),
    ("11", "Prestar producto a usuario"),
    ("12", "Listar categorias unicas"),
    ("0", "Salir"),
)


def pedir_texto(mensaje: str) -> str:
    return input(mensaje).strip()


def mostrar_menu() -> None:
    print("\n===== RESTAURANTE APP =====")
    for numero, descripcion in OPCIONES_MENU:
        print(f"{numero}. {descripcion}")


def guardar_productos(archivo_servicio: ArchivoServicio, restaurante: RestauranteServicio) -> None:
    guardado = archivo_servicio.guardar_productos(restaurante.listar_productos())
    if not guardado:
        print("Los cambios no pudieron guardarse en el archivo.")


def registrar_producto(restaurante: RestauranteServicio, archivo_servicio: ArchivoServicio) -> None:
    print("\n--- Registrar producto ---")
    id_producto = pedir_texto("ID del producto: ")
    nombre = pedir_texto("Nombre: ")
    precio = float(pedir_texto("Precio: "))
    categoria = pedir_texto("Categoria: ")

    try:
        producto = Producto(id_producto, nombre, precio, categoria)
        registrado = restaurante.registrar_producto(producto)

        if registrado:
            print("Producto registrado correctamente.")
            guardar_productos(archivo_servicio, restaurante)
        else:
            print("El ID del producto ya se encuentra registrado.")
    except ValueError as error:
        print(error)


def buscar_producto(restaurante: RestauranteServicio) -> None:
    print("\n--- Buscar producto ---")
    id_producto = pedir_texto("ID del producto: ")
    producto = restaurante.buscar_producto(id_producto)

    if producto is None:
        print("Producto no encontrado.")
    else:
        print(producto)


def actualizar_producto(restaurante: RestauranteServicio, archivo_servicio: ArchivoServicio) -> None:
    print("\n--- Actualizar producto ---")
    id_producto = pedir_texto("ID del producto: ")

    if restaurante.buscar_producto(id_producto) is None:
        print("Producto no encontrado.")
        return

    nuevo_nombre = pedir_texto("Nuevo nombre: ")
    nuevo_precio = float(pedir_texto("Nuevo precio: "))
    nueva_categoria = pedir_texto("Nueva categoria: ")

    try:
        actualizado = restaurante.actualizar_producto(
            id_producto,
            nuevo_nombre,
            nuevo_precio,
            nueva_categoria,
        )

        if actualizado:
            print("Producto actualizado correctamente.")
            guardar_productos(archivo_servicio, restaurante)
        else:
            print("Producto no encontrado.")
    except ValueError as error:
        print(error)


def eliminar_producto(restaurante: RestauranteServicio, archivo_servicio: ArchivoServicio) -> None:
    print("\n--- Eliminar producto ---")
    id_producto = pedir_texto("ID del producto: ")
    identificacion = restaurante.obtener_identificacion_prestamo(id_producto)

    if identificacion is not None:
        print(f"No se puede eliminar. El producto esta prestado al usuario {identificacion}.")
        return

    eliminado = restaurante.eliminar_producto(id_producto)

    if eliminado:
        print("Producto eliminado correctamente.")
        guardar_productos(archivo_servicio, restaurante)
    else:
        print("Producto no encontrado.")


def listar_productos(restaurante: RestauranteServicio) -> None:
    print("\n--- Lista de productos ---")
    productos = restaurante.listar_productos()

    if len(productos) == 0:
        print("No hay productos registrados.")
        return

    for indice, producto in enumerate(productos):
        print(f"{indice + 1}. {producto}")

    primer_producto = productos[0]
    print(f"\nPrimer producto registrado: {primer_producto.nombre}")
    print(f"Total de productos: {restaurante.contar_productos()}")


def registrar_usuario(restaurante: RestauranteServicio) -> None:
    print("\n--- Registrar usuario ---")
    identificacion = pedir_texto("Identificacion: ")
    nombre = pedir_texto("Nombre: ")

    try:
        usuario = Usuario(identificacion, nombre)
        registrado = restaurante.registrar_usuario(usuario)

        if registrado:
            print("Usuario registrado correctamente.")
        else:
            print("La identificacion ya se encuentra registrada.")
    except ValueError as error:
        print(error)


def buscar_usuario(restaurante: RestauranteServicio) -> None:
    print("\n--- Buscar usuario ---")
    identificacion = pedir_texto("Identificacion del usuario: ")
    usuario = restaurante.buscar_usuario(identificacion)

    if usuario is None:
        print("Usuario no encontrado.")
    else:
        print(usuario)


def actualizar_usuario(restaurante: RestauranteServicio) -> None:
    print("\n--- Actualizar usuario ---")
    identificacion = pedir_texto("Identificacion del usuario: ")

    if restaurante.buscar_usuario(identificacion) is None:
        print("Usuario no encontrado.")
        return

    nuevo_nombre = pedir_texto("Nuevo nombre: ")

    try:
        actualizado = restaurante.actualizar_usuario(identificacion, nuevo_nombre)

        if actualizado:
            print("Usuario actualizado correctamente.")
        else:
            print("Usuario no encontrado.")
    except ValueError as error:
        print(error)


def eliminar_usuario(restaurante: RestauranteServicio) -> None:
    print("\n--- Eliminar usuario ---")
    identificacion = pedir_texto("Identificacion del usuario: ")
    eliminado = restaurante.eliminar_usuario(identificacion)

    if eliminado:
        print("Usuario eliminado correctamente.")
    else:
        print("Usuario no encontrado o tiene productos prestados.")


def listar_usuarios(restaurante: RestauranteServicio) -> None:
    print("\n--- Lista de usuarios ---")
    usuarios = restaurante.listar_usuarios()

    if len(usuarios) == 0:
        print("No hay usuarios registrados.")
        return

    for indice, usuario in enumerate(usuarios):
        print(f"{indice + 1}. {usuario}")


def prestar_producto_a_usuario(restaurante: RestauranteServicio) -> None:
    print("\n--- Prestar producto a usuario ---")
    codigo_producto = pedir_texto("Codigo del producto: ")
    identificacion_usuario = pedir_texto("Identificacion del usuario: ")

    producto = restaurante.buscar_producto(codigo_producto)
    if producto is None:
        print("Producto no encontrado.")
        return

    usuario = restaurante.buscar_usuario(identificacion_usuario)
    if usuario is None:
        print("Usuario no encontrado.")
        return

    if not producto.disponible:
        print("El producto no esta disponible.")
        return

    prestado = restaurante.prestar_producto(codigo_producto, identificacion_usuario)
    if prestado:
        print(f"Producto prestado correctamente a {usuario.nombre}.")
    else:
        print("No fue posible realizar el prestamo.")


def listar_categorias_unicas(restaurante: RestauranteServicio) -> None:
    print("\n--- Categorias unicas ---")
    categorias = restaurante.obtener_categorias_unicas()

    if len(categorias) == 0:
        print("No hay categorias registradas.")
        return

    for categoria in sorted(categorias):
        print(f"- {categoria}")

    categoria_consultada = pedir_texto("\nConsultar si existe una categoria (Enter para omitir): ")
    if categoria_consultada:
        if categoria_consultada in categorias:
            print("La categoria existe en el restaurante.")
        else:
            print("La categoria no existe en el restaurante.")


def ejecutar_menu() -> None:
    ruta_productos = Path(__file__).resolve().parent / "datos" / "productos.json"
    archivo_servicio = ArchivoServicio(str(ruta_productos))
    restaurante = RestauranteServicio(archivo_servicio.cargar_productos())

    opciones = {
        "1": lambda: registrar_producto(restaurante, archivo_servicio),
        "2": lambda: buscar_producto(restaurante),
        "3": lambda: actualizar_producto(restaurante, archivo_servicio),
        "4": lambda: eliminar_producto(restaurante, archivo_servicio),
        "5": lambda: listar_productos(restaurante),
        "6": lambda: registrar_usuario(restaurante),
        "7": lambda: buscar_usuario(restaurante),
        "8": lambda: actualizar_usuario(restaurante),
        "9": lambda: eliminar_usuario(restaurante),
        "10": lambda: listar_usuarios(restaurante),
        "11": lambda: prestar_producto_a_usuario(restaurante),
        "12": lambda: listar_categorias_unicas(restaurante),
    }

    print("Opciones disponibles:", ", ".join(opciones.keys()), "y 0 para salir.")

    while True:
        mostrar_menu()
        opcion = pedir_texto("Seleccione una opcion: ")

        if opcion == "0":
            print("Gracias por usar Restaurante App.")
            break

        accion = opciones.get(opcion)
        if accion is None:
            print("Opcion invalida.")
        else:
            accion()


if __name__ == "__main__":
    ejecutar_menu()
