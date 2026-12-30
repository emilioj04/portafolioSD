# APE03_SD — Cruce de vehículos

Aplicación web para simular el cruce seguro de vehículos en un puente de un
solo carril. El backend controla concurrencia y evita que vehículos de
direcciones opuestas entren simultáneamente.

## Contenido

- `puente-backend/`: API Spring Boot y lógica de sincronización.
- `puente-frontend/`: interfaz web.
- `docker-compose.yml`: inicia backend y frontend.
- `otros_ejercicios/`: ejercicios adicionales incluidos en la fuente.

## Ejecutar con Docker

Requisitos: Docker Desktop en ejecución.

```powershell
cd .\ape_03
docker compose up --build
```

Abrir `http://localhost:3000`.

La API queda en `http://localhost:8080`.

## Detener

```powershell
docker compose down
```

## Comprobación

1. Abrir la interfaz.
2. Crear vehículos hacia Norte y Sur.
3. Iniciar la simulación.
4. Confirmar que nunca aparecen vehículos Norte y Sur sobre el puente al mismo
   tiempo.
5. Confirmar que el sistema alterna la dirección y no deja una dirección
   esperando indefinidamente.

## Tecnologías

- Java / Spring Boot
- HTML, CSS y JavaScript
- Docker / Docker Compose
- Nginx
