Sistema de Inventario de Insumos – Backend + Frontend

Descripción

Proyecto que consiste en el desarrollo de una API REST con Flask, conectada a MySQL, que incluye:

-Autenticación segura con JWT
-Hash de contraseñas con Bcrypt
-CRUD completo de categorías e insumos
-Validación de sesiones y rutas protegidas
-Conexión a MySQL mediante variables de entorno
-Protección CORS
-Arquitectura modular (config, routes, controllers)
-Frontend funcional para administrar los datos desde el navegador



Estructura del Proyecto

inventario_insumos_backend/
│── app.py
│── .env
│── requirements.txt
│── README.md
│── config/
│   └── db.py
│── controllers/
│   ├── auth_controller.py
│   ├── categorias_controller.py
│   └── insumos_controller.py
│── routes/
│   ├── auth_routes.py
│   ├── categorias_routes.py
│   └── insumos_routes.py
│── frontend/
│   ├── login.html
│   ├── dashboard.html
│   ├── login.js
│   ├── dashboard.js
│   └── styles.css
└── requests.http



Modelo de Datos (MySQL)

Base de datos: inventario_forestal

Tabla: usuarios

| Campo    | Tipo         | Descripción                 |
| -------- | ------------ | --------------------------- |
| id       | INT PK AI    | Identificador único         |
| nombre   | VARCHAR(100) | Nombre del usuario          |
| email    | VARCHAR(100) | Correo único                |
| password | VARCHAR(255) | Contraseña en hash (Bcrypt) |

Tabla: categorias

| Campo       | Tipo         | Descripción            |
| ----------- | ------------ | ---------------------- |
| id          | INT PK AI    | Identificador          |
| nombre      | VARCHAR(100) | Nombre de la categoría |
| descripcion | TEXT         | Detalle                |

Tabla: insumos

| Campo        | Tipo         | Descripción             |
| ------------ | ------------ | ----------------------- |
| id           | INT PK AI    | Identificador           |
| nombre       | VARCHAR(100) | Nombre del insumo       |
| descripcion  | TEXT         | Descripción             |
| cantidad     | INT          | Cantidad disponible     |
| categoria_id | INT NULL FK  | Relación con categorías |



Variables de Entorno (.env)

DB_HOST=localhost
DB_USER=root
DB_PASSWORD=
DB_NAME=inventario_forestal

JWT_SECRET=secretosuperseguro123



Instalación y Ejecución

1. Crear entorno virtual

python -m venv venv

Activar:

-Windows: venv\Scripts\activate
-Linux/Mac: source venv/bin/activate

2. Instalar dependencias

pip install -r requirements.txt

3. Ejecutar servidor

python app.py

El backend estará disponible en: http://127.0.0.1:5000/



Frontend

Archivos principales:

-login.html → Inicio de sesión
-dashboard.html → CRUD completo de categorías e insumos (protegido)
-styles.css → Estilos
-login.js → Manejo del login
-dashboard.js → CRUD de categorías e insumos

Recomendación: abrir con Live Server en VS Code o cualquier servidor local.



Seguridad Implementada

-Hash seguro de contraseñas con Bcrypt
-Autenticación con JWT
-Rutas protegidas con @jwt_required()
-Protección CORS para acceso desde frontend
-Validación de datos y manejo de errores



Endpoints Principales

Autenticación

-POST /auth/register → Crear usuario
-POST /auth/login → Iniciar sesión

Categorías

-GET /categorias/ → Listar
-POST /categorias/ → Crear
-DELETE /categorias/<id> → Eliminar

Insumos

-GET /insumos/ → Listar
-POST /insumos/ → Crear
-DELETE /insumos/<id> → Eliminar