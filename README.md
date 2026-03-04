# GLS2 Architecture Playground

This repository contains four independent examples of backend architecture styles, all in a single project but in separate folders:

- **monolith/**: Layered monolith with PostgreSQL, Redis cache and migrations.
- **hexagonal/**: Hexagonal (ports & adapters) architecture with switchable DB/CSV adapters.
- **microservices/**: Three microservices (catalog, users, orders) behind an NGINX API gateway.
- **event-driven/**: Event-driven system based on Kafka with orders, billing and notifications services.

Each subproject has its own `Dockerfile`, `docker-compose.yml` and `.env.example`, so they can be run independently.

## Layout

- `monolith/` – Layered monolith (`presentation`, `application`, `domain`, `infrastructure`) with `Product` entity.
- `hexagonal/` – Core domain + ports + use-cases with HTTP and repository adapters.
- `microservices/` – In‑memory services for catalog, users and orders with OpenAPI specs and NGINX gateway.
- `event-driven/` – Kafka-based event flow: `OrderCreated` → `PaymentCaptured` → `EmailSent`.

See the README in each subfolder for specific usage and curl examples.

