# Arquitectura - Flor de Maria

## Vista General

El proyecto esta dividido en capas para escalar a futuro sin romper el MVP:

- `backend/`: API FastAPI, motor de comandos, memoria, perfiles, seguridad, plugins.
- `desktop_ui/`: interfaz PyQt6 modo oscuro con indicador de escucha.
- `plugins/`: plugins externos cargables.
- `shared/`: esquemas compartidos.
- `data/`: almacenamiento local (SQLite y perfiles por usuario).
- `packaging/`: instalador/ejecutable y auto updater (base).
- `scripts/`: comandos de bootstrap y ejecucion.

## Backend

- API HTTP (`/api/v1/assistant/command`) recibe texto y perfil.
- `CommandEngine` detecta intencion y ejecuta acciones Windows.
- `MemoryService` guarda historial por perfil en SQLite.
- `ProfileService` separa configuraciones por `profile_id`.
- `AIService` abstrae proveedor IA (MVP local, listo para OpenAI/local model).
- `PluginLoader` carga plugins desde `plugins/builtin`.

## Seguridad

- Credenciales por `.env` (sin hardcode).
- `SecretsManager` es abstraccion para cifrado local (MVP base64 placeholder).
- Acciones sensibles (apagar/reiniciar/bloquear) requieren bandera:
  `ALLOW_DANGEROUS_SYSTEM_ACTIONS=true`.

## Biometria (Fase Avanzada)

`BiometricGuardService` queda preparado para:
- deteccion facial con OpenCV + face_recognition,
- validacion de voz,
- anti-spoofing foto/audio en tiempo real.

## Persistencia y Escalabilidad

- DB actual: SQLite
- Capa ORM: SQLAlchemy
- Migracion futura: PostgreSQL solo cambiando `DATABASE_URL` + migraciones.

## Nube

`CloudSyncService` preparado para sincronizacion opcional con AWS/Supabase.
Firebase queda diferido segun tu solicitud.

## Instalacion y Actualizacion

- `packaging/pyinstaller/flor_de_maria.spec` base para `.exe`.
- `AutoUpdaterService` define puntos de extension para canal firmado de actualizaciones.
