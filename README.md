# S6 - Proyecto DevOps

## 1. Descripción

Proyecto desarrollado para la evaluación de la Unidad 2 de DevOps.

Consiste en una aplicación web local compuesta por dos servicios que permiten consultar un catálogo documental simulado:

- **Frontend:** interfaz web servida mediante Nginx Alpine.
- **API:** servicio desarrollado en Python Flask que proporciona los datos del catálogo documental.

Los servicios se ejecutan mediante Docker Compose y se comunican a través de una red interna de Docker.

## 2. Tecnologías utilizadas

- Docker y Docker Compose.
- Python 3.12.
- Flask.
- Nginx Alpine.
- Git y GitHub.
- GitHub Actions.

## 3. Arquitectura

La aplicación utiliza una arquitectura de dos servicios:

**Navegador → Frontend (Nginx) → API (Flask).**

El frontend recibe las solicitudes del navegador a través del puerto 8080. Nginx sirve la interfaz web y redirige las solicitudes de la API al servicio Flask utilizando el nombre de servicio `api` y el puerto interno 5000.

La API no expone directamente su puerto al equipo anfitrión. La comunicación entre ambos servicios se realiza mediante una red interna de Docker.

## 4. Estructura del proyecto

```text
s6-proyecto-devops/
├── api/
│   ├── src/
│   ├── tests/
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── src/
│   └── Dockerfile
├── config/
│   └── nginx.conf
├── .github/
│   └── workflows/
│       └── ci-pipeline.yml
├── evidencias/
├── .env.example
├── .gitignore
├── README.md
└── docker-compose.yml
```

## 5. Requisitos previos

Para ejecutar el proyecto se necesita:

- Docker Desktop instalado y en ejecución.
- Docker Compose.
- Git (opcional, para clonar el repositorio).

## 6. Instalación y ejecución

Clonar el repositorio:

```bash
git clone https://github.com/DiothXIII/s6-proyecto-devops.git
```

Ingresar al directorio:

```bash
cd s6-proyecto-devops
```

Validar la configuración de Docker Compose:

```bash
docker compose config
```

Construir las imágenes y ejecutar los servicios:

```bash
docker compose up --build -d
```

Comprobar el estado de los contenedores:

```bash
docker compose ps
```

Una vez que los servicios estén saludables, acceder desde el navegador a:

http://localhost:8080

## 7. Endpoints disponibles

La API dispone de los siguientes endpoints:

| Endpoint | Método | Descripción |
|---|---|---|
| `/health` | GET | Comprueba el estado de la API. |
| `/api/documentos` | GET | Devuelve el catálogo documental en formato JSON. |

Ambos endpoints también pueden consultarse a través de Nginx:

- http://localhost:8080/health
- http://localhost:8080/api/documentos

## 8. Pruebas automatizadas

El proyecto utiliza pytest para comprobar el funcionamiento de la API.

Para ejecutar las pruebas dentro del contenedor:

```bash
docker compose exec api pytest -v
```

Las pruebas verifican:

- La respuesta correcta del endpoint `/health`.
- La respuesta del endpoint `/api/documentos` y la cantidad de documentos entregados.

Resultado obtenido durante la validación: **2 pruebas aprobadas**.

## 9. Integración continua con GitHub Actions

El proyecto incorpora un pipeline de integración continua ubicado en:

`.github/workflows/ci-pipeline.yml`

El workflow se ejecuta ante eventos de `push` y `pull_request` dirigidos a la rama `main`.

El pipeline realiza las siguientes tareas:

1. Descarga el código del repositorio.
2. Construye las imágenes Docker.
3. Ejecuta las pruebas automatizadas de la API.
4. Valida la configuración de Docker Compose.
5. Simula el despliegue mediante la ejecución de los servicios y su posterior apagado.

La ejecución del pipeline fue validada exitosamente en GitHub Actions.

## 10. Seguridad y configuración

- El archivo `.env.example` contiene valores de ejemplo para la configuración del proyecto.
- El archivo `.env` está excluido del control de versiones mediante `.gitignore`.
- La API no publica el puerto 5000 hacia el equipo anfitrión.
- La comunicación entre servicios utiliza una red interna de Docker.
- El archivo de configuración de Nginx se monta como solo lectura dentro del contenedor.

## 11. Detención de los servicios

Para detener y eliminar los contenedores y la red del proyecto, ejecutar:

```bash
docker compose down
```

Para comprobar que no quedan contenedores activos del proyecto:

```bash
docker compose ps
```

## 12. Estado del proyecto

Implementación, ejecución local, pruebas automatizadas e integración continua completadas satisfactoriamente.