# Sistema de Gestión de Restaurante (restaurante_app) - Semana 10

 # Estudiante:

Malena Ramirez  

---

## 1. Descripción del Sistema

`restaurante_app` es una aplicación de consola desarrollada en Python aplicando los principios de la Programación Orientada a Objetos (POO), arquitectura modular y buenas prácticas de desarrollo de software. 

En esta versión (Semana 10), el sistema incorpora la **persistencia de datos** para los productos mediante el uso de un archivo JSON (`datos/productos.json`), permitiendo conservar la información almacenada entre ejecuciones. Además, se ha implementado un control riguroso de excepciones para garantizar la robustez e integridad del programa ante situaciones imprevistas en la lectura y escritura de archivos.

---

## 2. Estructura del Proyecto

```text
restaurante_app/
│
├── datos/
│   └── productos.json    
│
├── modelos/
│   ├── __init__.py             
│   ├── producto.py             
│   └── usuario.py              
│
├── servicios/
│   ├── __init__.py             
│   ├── archivo_servicio.py   
│   └── restaurante.py         
│
├── main.py                     
└── README.md                   
```

---

## 3. Responsabilidad de los Componentes

* **`modelos/producto.py`**: Representa la entidad `Producto` con sus respectivas validaciones en los atributos (como precio mayor a cero). Proporciona el método `a_diccionario()` y el método estático `desde_diccionario()` para la conversión bidireccional entre instancias de objeto y colecciones primitivas compatibles con JSON.
* **`modelos/usuario.py`**: Entidad general de usuarios del sistema (mantenida en memoria durante la ejecución).
* **`servicios/archivo_servicio.py`**: Concentra la lógica de lectura y escritura del archivo externo `datos/productos.json` utilizando bloques contextuales (`with open()`) con codificación `UTF-8`.
* **`servicios/restaurante.py`**: Administra la colección interna de objetos `Producto` en memoria, coordinando las búsquedas, registros, actualizaciones y eliminaciones del inventario.
* **`main.py`**: Modulo principal encargado de inicializar el servicio de archivos, cargar los datos persistentes al arranque, presentar el menú interactivo al usuario y solicitar la actualización del archivo JSON tras operaciones de modificación.

---

## 4. Explicación del Archivo `productos.json` y Flujos de Trabajo

### Funcionamiento de `datos/productos.json`
El archivo almacena una lista de diccionarios donde cada elemento corresponde a la representación serializada de un producto:

```json
[
    {
        "id_producto": 1,
        "nombre": "Seco de Pollo",
        "precio": 3.5,
        "categoria": "Plato Fuerte"
    }
]
```

### Flujo de Carga (Al iniciar la aplicación)
1. `main.py` instancia `ArchivoServicio` e invoca a `cargar_productos()`.
2. `ArchivoServicio` verifica la existencia de `datos/productos.json`.
3. Lee el archivo con `json.load()` y procesa cada elemento.
4. Se reconstruyen los objetos `Producto` utilizando `Producto.desde_diccionario()`.
5. La lista de objetos reconstruidos se entrega a la clase `Restaurante` para operar normalmente en memoria.

### Flujo de Guardado (Al modificar productos)
1. El usuario realiza una operación de registro, edición o eliminación en el menú.
2. `main.py` ejecuta la acción correspondiente en la clase `Restaurante`.
3. Tras la modificación exitosa, `main.py` solicita a `ArchivoServicio` guardar la lista actualizada.
4. Los objetos `Producto` se convierten en diccionarios (`a_diccionario()`).
5. Se sobrescribe el archivo mediante `json.dump()` con sangría y codificación adecuada.

---

## 5. Manejo Controlado de Excepciones

El sistema captura y gestiona de forma específica los siguientes errores:

* **`FileNotFoundError`**: Si el archivo `datos/productos.json` no existe en la primera ejecución, se retorna una lista vacía sin detener la aplicación. El archivo se genera automáticamente al registrar el primer producto.
* **`json.JSONDecodeError`**: Si el archivo existe pero su contenido no es un JSON válido o está corrupto, se informa al usuario y se inicializa la colección vacía sin que el programa colapse.
* **`PermissionError`**: Maneja situaciones donde el sistema operativo restringe la lectura o escritura por falta de permisos.
* **`KeyError` / `ValueError`**: Capturados durante la reconstrucción de objetos si los registros recuperados presentan claves faltantes o tipos de datos inválidos.
* **Validaciones internas de `Producto`**: Impiden el ingreso o deserialización de precios negativos o campos obligatorios vacíos.

---

## 6. Instrucciones de Ejecución

1. Clonar el repositorio:
   ```bash
   git clone <URL_DEL_REPOSITORIO>
   cd restaurante_app
   ```

2. Ejecutar el archivo principal desde la terminal o VS Code:
   ```bash
   python main.py
   ```

---

## 7. Comprobación de Persistencia

Para verificar que los datos permanecen almacenados después de cerrar la aplicación:

1. Ejecutar `main.py` y seleccionar la opción para registrar un nuevo producto (ej. ID: `101`, Nombre: `Jugo de Maracuyá`, Precio: `1.50`, Categoría: `Bebida`).
2. Verificar en el menú que el producto aparezca listado.
3. Salir de la aplicación (Opción `4`).
4. Abrir y revisar el archivo `datos/productos.json` para comprobar que la información fue guardada en disco.
5. Volver a ejecutar `python main.py` y seleccionar la opción de listar productos. El registro previo se cargará automáticamente.