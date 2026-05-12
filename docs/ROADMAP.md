# Roadmap por Etapas

## Etapa 1 - MVP (implementada base)

- Estructura modular completa.
- Backend FastAPI funcional.
- Comandos Windows principales por texto:
  - abrir apps,
  - abrir YouTube/WhatsApp/Chrome/VSCode,
  - crear/abrir carpetas,
  - mover archivos,
  - cerrar procesos,
  - placeholders de volumen.
- Memoria conversacional con SQLite.
- Multiusuario por `profile_id`.
- UI PyQt6 oscura con indicador de escucha.
- Sistema de plugins base.

## Etapa 2 - Voz local y natural

- Wake word always-on: "Hola Flor de Maria".
- STT local (Vosk/Whisper local).
- TTS natural (Coqui TTS).
- Deteccion de latencia y cola de audio.

## Etapa 3 - IA avanzada

- Integrar OpenAI API con fallback local.
- Memoria semantica.
- Resumen de conversaciones largas.
- Herramientas de razonamiento por plugins.

## Etapa 4 - Biometria y seguridad fuerte

- Enrolamiento facial por perfil.
- Huella de voz por perfil.
- Anti-spoofing foto/audio en tiempo real.
- Cifrado fuerte de secretos con keyring/DPAPI.

## Etapa 5 - Producto instalable

- Empaquetado `.exe` con PyInstaller.
- Instalador (Inno Setup o NSIS).
- Auto updater con releases firmados.

## Etapa 6 - Escalado

- Migracion SQLite -> PostgreSQL.
- Sincronizacion opcional (AWS/Supabase).
- Observabilidad y telemetria opt-in.

## Firebase

Se deja fuera por ahora, tal como pediste. Se puede sumar despues como proveedor adicional de sync/auth.
