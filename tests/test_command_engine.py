from backend.app.services.command_engine import CommandEngine


def test_open_chrome_command_returns_action() -> None:
    engine = CommandEngine()
    result = engine.process("abre chrome")
    assert result["action"] == "open_app"


def test_create_folder_command_returns_action() -> None:
    engine = CommandEngine()
    result = engine.process("crea una carpeta llamada tareas")
    assert result["action"] == "create_folder"
