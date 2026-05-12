import os
import shutil
import subprocess
import webbrowser
from pathlib import Path

from backend.app.core.config import settings


class WindowsController:
    def __init__(self) -> None:
        self.app_aliases = {
            "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            "vscode": r"C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\Code.exe",
            "explorer": "explorer.exe",
            "whatsapp": "msedge.exe",
        }

    def open_application(self, name: str) -> str:
        key = name.strip().lower()
        target = self.app_aliases.get(key, name)
        expanded = os.path.expandvars(target)
        if Path(expanded).exists():
            subprocess.Popen([expanded], shell=False)
            return f"Abriendo {name}."

        try:
            os.startfile(name)  # type: ignore[attr-defined]
            return f"Intentando abrir {name}."
        except OSError:
            return f"No pude abrir {name}."

    def close_application(self, process_name: str) -> str:
        subprocess.run(["taskkill", "/IM", process_name, "/F"], capture_output=True, text=True)
        return f"Intentando cerrar {process_name}."

    def shutdown(self) -> str:
        if not settings.allow_dangerous_system_actions:
            return "Accion bloqueada por seguridad: habilita ALLOW_DANGEROUS_SYSTEM_ACTIONS=true."
        subprocess.Popen(["shutdown", "/s", "/t", "0"])
        return "Apagando equipo."

    def restart(self) -> str:
        if not settings.allow_dangerous_system_actions:
            return "Accion bloqueada por seguridad: habilita ALLOW_DANGEROUS_SYSTEM_ACTIONS=true."
        subprocess.Popen(["shutdown", "/r", "/t", "0"])
        return "Reiniciando equipo."

    def lock_session(self) -> str:
        if not settings.allow_dangerous_system_actions:
            return "Accion bloqueada por seguridad: habilita ALLOW_DANGEROUS_SYSTEM_ACTIONS=true."
        subprocess.Popen(["rundll32.exe", "user32.dll,LockWorkStation"])
        return "Bloqueando sesion."

    def set_volume(self, value: int) -> str:
        return f"Control de volumen MVP pendiente. Valor solicitado: {value}."

    def open_folder(self, folder_path: str) -> str:
        path = Path(folder_path).expanduser().resolve()
        if not path.exists():
            return f"La carpeta no existe: {path}"
        os.startfile(str(path))  # type: ignore[attr-defined]
        return f"Abriendo carpeta {path}."

    def create_folder(self, folder_path: str) -> str:
        path = Path(folder_path).expanduser().resolve()
        path.mkdir(parents=True, exist_ok=True)
        return f"Carpeta creada en {path}."

    def move_file(self, source: str, destination: str) -> str:
        src = Path(source).expanduser().resolve()
        dst = Path(destination).expanduser().resolve()
        if not src.exists():
            return f"No existe el archivo origen: {src}"
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(dst))
        return f"Archivo movido a {dst}."

    def open_youtube(self, query: str | None = None) -> str:
        if query:
            webbrowser.open(f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}")
            return f"Abriendo YouTube con busqueda: {query}."
        webbrowser.open("https://www.youtube.com")
        return "Abriendo YouTube."

    def open_whatsapp_web(self) -> str:
        webbrowser.open("https://web.whatsapp.com")
        return "Abriendo WhatsApp Web."

    def search_web(self, query: str) -> str:
        webbrowser.open(f"https://www.google.com/search?q={query.replace(' ', '+')}")
        return f"Buscando en la web: {query}."
