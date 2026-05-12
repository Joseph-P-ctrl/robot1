import importlib.util
from pathlib import Path

from backend.app.plugins.base import CommandPlugin


class PluginLoader:
    def __init__(self, plugins_dir: Path):
        self.plugins_dir = plugins_dir

    def load_plugins(self) -> list[CommandPlugin]:
        plugins: list[CommandPlugin] = []
        if not self.plugins_dir.exists():
            return plugins

        for file in self.plugins_dir.glob("*.py"):
            if file.name.startswith("__"):
                continue
            spec = importlib.util.spec_from_file_location(file.stem, file)
            if not spec or not spec.loader:
                continue
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            plugin = getattr(module, "plugin", None)
            if plugin is not None:
                plugins.append(plugin)
        return plugins
