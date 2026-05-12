# Flor de Maria - Asistente Virtual para Windows

MVP modular estilo Jarvis para Windows, construido con Python + FastAPI + PyQt6.

## Incluye en esta version

- Modo robot en interfaz (avatar animado con estados: reposo, escuchando, procesando y hablando).
- Activacion por frase: "Hola Flor de Maria".
- Voz local de respuesta con `pyttsx3`.
- Control de acciones de Windows (abrir apps/web, carpetas, mover archivos, cierre de procesos).
- Memoria conversacional con SQLite.
- Multiusuario por perfil (`profile_id`).
- Arquitectura modular para IA, biometria, plugins y nube.
- Interfaz oscura con indicador visual de escucha.

## Estructura

- `backend/` API y logica central.
- `desktop_ui/` interfaz de escritorio.
- `plugins/` plugins cargables.
- `data/` base de datos y perfiles.
- `docs/` arquitectura y roadmap.
- `scripts/` automatizacion de arranque.
- `packaging/` base de empaquetado `.exe`.

## Requisitos

- Windows 10/11
- Python 3.11+

## Como ejecutar (PowerShell)

1. Crear entorno e instalar dependencias:

```powershell
./scripts/bootstrap.ps1
```

2. Levantar backend:

```powershell
./scripts/run_backend.ps1
```

3. En otra terminal, abrir interfaz:

```powershell
./scripts/run_ui.ps1
```

4. O lanzar ambos:

```powershell
./scripts/run_all.ps1
```

## API de prueba

- Health: `GET http://127.0.0.1:8000/api/v1/assistant/health`
- Comando: `POST http://127.0.0.1:8000/api/v1/assistant/command`

Body ejemplo:

```json
{
  "profile_id": "joseph",
  "text": "abre youtube y busca musica relajante"
}
```

## Comandos MVP disponibles

- "Hola Flor de Maria" (activar asistente)
- "duerme" (modo reposo)
- "abre chrome"
- "abre visual studio code"
- "abre explorador"
- "abre youtube"
- "abre youtube y busca musica relajante"
- "abre whatsapp"
- "crea una carpeta llamada tareas"
- "abre carpeta C:/Users/TU_USUARIO/Documents"
- "mueve archivo C:/origen/a.txt a C:/destino/a.txt"
- "cierra chrome"
- "busca videos de programacion"

## Seguridad

- No se usan tecnicas ilegales ni malware.
- Variables sensibles por `.env`.
- Acciones peligrosas bloqueadas por defecto.

## Que sigue

- Wake word y STT/TTS locales reales.
- Reconocimiento facial/voz con anti-spoofing.
- Instalador `.exe` + auto updater completo.
- Integracion cloud opcional (Firebase despues).
