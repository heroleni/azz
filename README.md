```markdown
# azz

## Descripción

azz es una aplicación web construida con FastAPI que sigue los principios de la arquitectura limpia (Clean Architecture). Utiliza MySQL como sistema de gestión de bases de datos y Docker Compose para la orquestación de contenedores, lo que permite un despliegue simplificado y una gestión eficiente de sus servicios.

## Instalación

### Requisitos Previos

Asegúrate de tener instalado lo siguiente en tu máquina:

- Docker
- Docker Compose

### Pasos de Instalación

1. Clona el repositorio:

   ```bash
   git clone https://github.com/tu_usuario/azz.git
   cd azz
   ```

2. Construye los contenedores:

   ```bash
   docker-compose build
   ```

3. Levanta la aplicación:

   ```bash
   docker-compose up
   ```

## Variables de Entorno

Las variables de entorno necesarias se encuentran en el archivo `.env`. Asegúrate de definir las siguientes:

```
# Base de datos
DB_HOST=mysql
DB_PORT=3306
DB_USER=tu_usuario
DB_PASSWORD=tu_contraseña
DB_NAME=tu_base_de_datos

# Configuración de FastAPI
HOST=0.0.0.0
PORT=8000
```

Puedes crear un archivo `.env` en la raíz del proyecto utilizando un ejemplo como el siguiente:

```
DB_USER=root
DB_PASSWORD=secret
DB_NAME=azz_db
```

## Comandos Básicos

- **Iniciar la aplicación:** 
  ```bash
  docker-compose up
  ```

- **Detener la aplicación:** 
  ```bash
  docker-compose down
  ```

- **Acceder al contenedor de la aplicación:** 
  ```bash
  docker-compose exec app bash
  ```

- **Ejecutar migraciones de base de datos:** 
  ```bash
  docker-compose exec app alembic upgrade head
  ```

## Librerías Utilizadas

- FastAPI: framework web para construir APIs de manera rápida y eficiente.
- SQLAlchemy: ORM para la interacción con la base de datos.
- Alembic: herramienta para la gestión de migraciones de bases de datos.

¡Bienvenido a azz! Esperamos que disfrutes desarrollando y contribuyendo a este proyecto.
```
