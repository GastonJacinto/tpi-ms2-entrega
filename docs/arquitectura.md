# Arquitectura y alcance

## Caso

Gestión de solicitudes académicas. El menú permite registrar solicitudes, cambiar su estado, asignar un responsable, buscar por texto y consultar un reporte por estado. El servicio también admite filtrar las búsquedas por estado. Los datos de prueba son sintéticos.

## Componentes

```mermaid
flowchart LR
    CLI[CLI] --> Servicio[Servicio Solicitudes]
    Servicio --> Puerto[Contrato SolicitudRepository]
    SQLite[SQLiteSolicitudRepository] -. implementa .-> Puerto
    SQLite --> DB[(SQLite)]
    DB --- Estudiantes[Estudiantes]
    DB --- Responsables[Responsables]
    DB --- Solicitudes[Solicitudes]
```

El servicio valida el objeto de entrada y depende de un protocolo de repositorio. El adaptador SQLite realiza las consultas y convierte las filas en objetos del dominio. La CLI solo recoge datos y presenta resultados.

## Límites

El ejemplo no tiene autenticación, autorización, interfaz web, notificaciones ni integración con sistemas institucionales. Es una aplicación local para demostrar refactoring y revisión técnica, no un sistema listo para producción. La base se crea automáticamente en el directorio desde el que se ejecuta el comando.
