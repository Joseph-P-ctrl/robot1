import re
from pathlib import Path

from backend.app.automation.windows_controller import WindowsController
from backend.app.plugins.loader import PluginLoader


class CommandEngine:
    def __init__(self) -> None:
        self.windows = WindowsController()
        self.plugin_loader = PluginLoader(Path("plugins/builtin"))
        self.plugins = self.plugin_loader.load_plugins()

    def process(self, text: str) -> dict:
        normalized = text.strip().lower()

        for plugin in self.plugins:
            if plugin.can_handle(normalized):
                return plugin.handle(normalized)

        if normalized.startswith("abre chrome"):
            return self._response(self.windows.open_application("chrome"), "open_app")

        if normalized.startswith("abre visual studio code") or normalized.startswith("abre vscode"):
            return self._response(self.windows.open_application("vscode"), "open_app")

        if normalized.startswith("abre youtube"):
            query = self._extract_query(normalized)
            return self._response(self.windows.open_youtube(query), "open_youtube", {"query": query})

        if normalized.startswith("abre whatsapp"):
            return self._response(self.windows.open_whatsapp_web(), "open_whatsapp")

        if normalized.startswith("abre visual studio"):
            return self._response(self.windows.open_application("vscode"), "open_app")

        if normalized.startswith("abre explorador"):
            return self._response(self.windows.open_application("explorer"), "open_app")

        if normalized.startswith("buscar videos de"):
            query = normalized.replace("buscar videos de", "", 1).strip()
            return self._response(self.windows.open_youtube(query), "search_videos", {"query": query})

        if normalized.startswith("busca "):
            query = normalized.replace("busca", "", 1).strip()
            return self._response(self.windows.search_web(query), "search_web", {"query": query})

        if normalized.startswith("crea una carpeta llamada"):
            folder_name = normalized.replace("crea una carpeta llamada", "", 1).strip()
            return self._response(self.windows.create_folder(folder_name), "create_folder", {"name": folder_name})

        if normalized.startswith("abre carpeta"):
            folder = normalized.replace("abre carpeta", "", 1).strip()
            return self._response(self.windows.open_folder(folder), "open_folder", {"path": folder})

        if normalized.startswith("mueve archivo"):
            pattern = r"mueve archivo\s+(.+)\s+a\s+(.+)"
            match = re.match(pattern, normalized)
            if not match:
                return self._response("Formato esperado: mueve archivo origen a destino", "move_file_error")
            src, dst = match.group(1).strip(), match.group(2).strip()
            return self._response(self.windows.move_file(src, dst), "move_file", {"source": src, "destination": dst})

        if normalized.startswith("cierra"):
            proc = normalized.replace("cierra", "", 1).strip()
            if not proc.endswith(".exe"):
                proc = f"{proc}.exe"
            return self._response(self.windows.close_application(proc), "close_app", {"process": proc})

        if "apaga" in normalized:
            return self._response(self.windows.shutdown(), "shutdown")

        if "reinicia" in normalized:
            return self._response(self.windows.restart(), "restart")

        if "bloquea" in normalized:
            return self._response(self.windows.lock_session(), "lock_session")

        if normalized.startswith("volumen"):
            digits = re.findall(r"\d+", normalized)
            value = int(digits[0]) if digits else 50
            return self._response(self.windows.set_volume(value), "volume", {"value": value})

        return self._response("No reconozco ese comando aun. Intenta con 'abre chrome' o 'crea una carpeta llamada tareas'.", "fallback")

    @staticmethod
    def _extract_query(text: str) -> str | None:
        markers = ["y busca", "buscar"]
        for marker in markers:
            if marker in text:
                query = text.split(marker, 1)[1].strip()
                return query or None
        return None

    @staticmethod
    def _response(reply: str, action: str, data: dict | None = None) -> dict:
        return {"reply": reply, "action": action, "data": data or {}}
