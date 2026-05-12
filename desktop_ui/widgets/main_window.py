import json
from pathlib import Path

import httpx
import pyttsx3
from PyQt6.QtCore import QTimer
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from desktop_ui.widgets.robot_avatar import RobotAvatar


class AssistantWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.profile_id = "default_user"
        self.assistant_name = "Flor de Maria"
        self.active_session = False
        self.ui_data_file = Path("data") / "ui_settings.json"

        self._load_ui_settings()

        self.setWindowTitle(f"{self.assistant_name} - Robot Assistant")
        self.resize(980, 700)

        self.tts = pyttsx3.init()
        self.tts.setProperty("rate", 170)

        container = QWidget()
        self.setCentralWidget(container)
        layout = QVBoxLayout(container)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(12)

        title = QLabel(self.assistant_name)
        title.setFont(QFont("Segoe UI", 24, QFont.Weight.Bold))

        self.status_label = QLabel("Estado: en espera de activacion (di: Hola Flor de Maria)")
        self.status_label.setFont(QFont("Segoe UI", 11))

        self.robot = RobotAvatar()

        self.pulse = QLabel("●")
        self.pulse.setStyleSheet("color: #64748b; font-size: 28px;")

        top = QHBoxLayout()
        top.addWidget(title)
        top.addStretch()
        top.addWidget(self.status_label)
        top.addWidget(self.pulse)

        self.chat = QTextEdit()
        self.chat.setReadOnly(True)

        self.name_input = QLineEdit(self.assistant_name)
        self.name_input.setPlaceholderText("Nombre del asistente")
        self.save_name_btn = QPushButton("Guardar nombre")
        self.save_name_btn.clicked.connect(self.save_assistant_name)

        name_row = QHBoxLayout()
        name_row.addWidget(self.name_input)
        name_row.addWidget(self.save_name_btn)

        self.input = QLineEdit()
        self.input.setPlaceholderText("Escribe: Hola Flor de Maria para activar, luego comandos...")
        self.input.returnPressed.connect(self.send_command)

        self.send_btn = QPushButton("Enviar")
        self.send_btn.clicked.connect(self.send_command)

        row = QHBoxLayout()
        row.addWidget(self.input)
        row.addWidget(self.send_btn)

        layout.addLayout(top)
        layout.addWidget(self.robot)
        layout.addLayout(name_row)
        layout.addWidget(self.chat)
        layout.addLayout(row)

        self._pulse_on = True
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate_frame)
        self.timer.start(180)

        self.setStyleSheet(
            """
            QWidget { background-color: #020617; color: #e2e8f0; font-family: Segoe UI; }
            QTextEdit { background-color: #0f172a; border: 1px solid #1e293b; border-radius: 12px; padding: 12px; }
            QLineEdit { background-color: #0f172a; border: 1px solid #334155; border-radius: 10px; padding: 10px; }
            QPushButton { background-color: #0ea5e9; border: none; border-radius: 10px; padding: 10px 14px; color: #041016; font-weight: 700; }
            QPushButton:hover { background-color: #38bdf8; }
            """
        )

        self._set_state("sleep", "Estado: en espera de activacion (di: Hola Flor de Maria)")
        self.chat.append("Sistema: Avatar robot iniciado. Di 'Hola Flor de Maria' para activar la sesion.")

    def _load_ui_settings(self) -> None:
        if not self.ui_data_file.exists():
            return
        try:
            data = json.loads(self.ui_data_file.read_text(encoding="utf-8"))
            self.assistant_name = data.get("assistant_name", self.assistant_name)
            self.profile_id = data.get("profile_id", self.profile_id)
        except (OSError, json.JSONDecodeError):
            pass

    def _save_ui_settings(self) -> None:
        self.ui_data_file.parent.mkdir(parents=True, exist_ok=True)
        data = {"assistant_name": self.assistant_name, "profile_id": self.profile_id}
        self.ui_data_file.write_text(json.dumps(data, ensure_ascii=True, indent=2), encoding="utf-8")

    def save_assistant_name(self) -> None:
        value = self.name_input.text().strip()
        if not value:
            return
        self.assistant_name = value
        self.setWindowTitle(f"{self.assistant_name} - Robot Assistant")
        self._save_ui_settings()
        self.chat.append(f"Sistema: Nombre del asistente actualizado a {self.assistant_name}.")

    def animate_frame(self) -> None:
        self._pulse_on = not self._pulse_on
        color = "#22c55e" if self._pulse_on and self.active_session else "#64748b"
        self.pulse.setStyleSheet(f"color: {color}; font-size: 28px;")
        self.robot.tick()

    def _set_state(self, state: str, status: str) -> None:
        self.robot.set_state(state)
        self.status_label.setText(status)

    def _speak(self, text: str) -> None:
        self._set_state("speaking", "Estado: hablando")
        try:
            self.tts.say(text)
            self.tts.runAndWait()
        except RuntimeError:
            pass
        self._set_state("listening", "Estado: escuchando")

    def send_command(self) -> None:
        text = self.input.text().strip()
        if not text:
            return

        self.chat.append(f"Tu: {text}")
        self.input.clear()

        normalized = text.lower().strip()

        if normalized in {"hola flor de maria", "hola flor de maría"}:
            self.active_session = True
            self._set_state("listening", "Estado: escuchando")
            welcome = f"Hola. Soy {self.assistant_name}. Estoy lista para ayudarte."
            self.chat.append(f"{self.assistant_name}: {welcome}")
            self._speak(welcome)
            return

        if normalized in {"duerme", "modo reposo"}:
            self.active_session = False
            self._set_state("sleep", "Estado: en reposo")
            msg = "Entrando en modo reposo. Di Hola Flor de Maria para despertarme."
            self.chat.append(f"{self.assistant_name}: {msg}")
            self._speak(msg)
            return

        if not self.active_session:
            self.chat.append("Sistema: Primero di 'Hola Flor de Maria' para activar la sesion.")
            return

        self._set_state("thinking", "Estado: procesando")

        payload = {"profile_id": self.profile_id, "text": text}
        try:
            response = httpx.post("http://127.0.0.1:8000/api/v1/assistant/command", json=payload, timeout=10.0)
            response.raise_for_status()
            data = response.json()
            reply = data["reply"]
            self.chat.append(f"{self.assistant_name}: {reply}")
            self._speak(reply)
        except Exception as exc:
            self._set_state("listening", "Estado: escuchando")
            self.chat.append(f"Error conectando con backend: {exc}")
