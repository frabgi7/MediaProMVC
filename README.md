# MediaPro MVC – Sistema de Gestión Audiovisual

## 1. Descripción del proyecto

MediaPro MVC es una aplicación desarrollada en Python para la gestión de los procesos de una productora audiovisual. Implementa el patrón de arquitectura Modelo-Vista-Controlador (MVC), programación orientada a objetos y conexión con una base de datos MariaDB.

El sistema permite administrar las siguientes entidades:

- Producciones
- Localizaciones
- Personal
- Equipos técnicos
- Talentos
- Escenas
- Planes de rodaje

La interacción con el usuario se realiza mediante una interfaz de consola.

## 2. Tecnologías utilizadas

- Python 3
- MariaDB
- MySQL Connector para Python
- python-dotenv
- HeidiSQL para administración de la base de datos
- PyCharm como entorno de desarrollo
- Git y GitHub para control de versiones

## 3. Arquitectura del proyecto

El proyecto está organizado siguiendo el patrón MVC:

- **Models:** contienen la lógica de acceso a datos, los modelos y las entidades del sistema.
- **Views:** gestionan la presentación de información y la interacción mediante consola.
- **Controllers:** coordinan las operaciones entre los modelos y las vistas.
- **Utils:** contiene utilidades y excepciones personalizadas.
- **SQL:** contiene los scripts necesarios para crear y preparar la base de datos.
- **Imagenes:** almacena las imágenes utilizadas para los registros de talento.

## 4. Requisitos previos

Antes de ejecutar el proyecto se necesita:

- Python 3 instalado.
- Servidor MariaDB en funcionamiento.
- Base de datos `imagenes_creativas`.
- Acceso a la terminal o PyCharm.

## 5. Instalación

### Paso 1. Clonar el repositorio

```bash
git clone https://github.com/frabgi7/MediaProMVC.git
cd MediaProMVC
```

### Paso 2. Crear el entorno virtual

```bash
python -m venv .venv
```

Activar el entorno virtual en Windows:

```powershell
.venv\Scripts\activate
```

### Paso 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### Paso 4. Configurar las variables de entorno

Crear un archivo `.env` en la raíz del proyecto, tomando como referencia `.env.example`.

Configurar los siguientes datos de conexión según el entorno local:

```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=imagenes_creativas
DB_USER=root
DB_PASSWORD=
```

No publicar el archivo `.env` ni compartir contraseñas reales.

### Paso 5. Preparar la base de datos

Ejecutar los scripts SQL de la carpeta `sql` en el orden requerido por sus dependencias:

1. `imagenes_creativas_completas.sql`
2. `02_datos_prueba.sql`
3. `03_triggers_funciones.sql`

Verificar que la base de datos y sus objetos se hayan creado correctamente antes de ejecutar la aplicación.

## 6. Ejecución del sistema

Desde la raíz del proyecto, con el entorno virtual activo, ejecutar:

```bash
python main_consola.py
```

El menú principal permite ingresar a la gestión de las siete entidades del sistema y realizar las operaciones disponibles.

## 7. Funcionalidades

El sistema contempla operaciones de consulta, búsqueda y gestión de registros para las entidades implementadas, mediante controladores y modelos conectados a procedimientos almacenados de la base de datos.

## 8. Seguridad

- Las credenciales de conexión se configuran mediante variables de entorno.
- El archivo `.env` está excluido del control de versiones.
- Se proporciona `.env.example` como plantilla de configuración.
- La conexión a la base de datos está centralizada en el módulo correspondiente.

## 9. Autor

**Frank Fontecha**

Proyecto académico – MediaPro MVC.