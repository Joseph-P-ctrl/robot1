from PyQt6.QtCore import QPointF, Qt
from PyQt6.QtGui import QColor, QPainter, QPen
from PyQt6.QtWidgets import QWidget


class RobotAvatar(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setMinimumHeight(220)
        self.state = "idle"
        self.phase = 0.0

    def set_state(self, state: str) -> None:
        self.state = state
        self.update()

    def tick(self) -> None:
        self.phase += 0.25
        self.update()

    def paintEvent(self, event) -> None:  # type: ignore[override]
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        width = float(self.width())
        height = float(self.height())
        cx = width / 2
        cy = height / 2

        painter.fillRect(self.rect(), QColor("#0b1220"))

        aura_colors = {
            "idle": "#1d4ed8",
            "listening": "#22c55e",
            "thinking": "#f59e0b",
            "speaking": "#06b6d4",
            "sleep": "#6b7280",
        }
        aura = QColor(aura_colors.get(self.state, "#1d4ed8"))

        for i in range(3):
            radius = 52 + (i * 24) + ((self.phase * 5 + i * 11) % 18)
            pen = QPen(aura, 2)
            pen.setStyle(Qt.PenStyle.SolidLine)
            painter.setPen(pen)
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawEllipse(QPointF(cx, cy), radius, radius)

        head_color = QColor("#111827")
        painter.setPen(QPen(QColor("#334155"), 2))
        painter.setBrush(head_color)
        painter.drawRoundedRect(int(cx - 74), int(cy - 66), 148, 132, 18, 18)

        eye_y = cy - 16
        if self.state == "sleep":
            painter.setPen(QPen(QColor("#94a3b8"), 4))
            painter.drawLine(int(cx - 44), int(eye_y), int(cx - 16), int(eye_y))
            painter.drawLine(int(cx + 16), int(eye_y), int(cx + 44), int(eye_y))
        else:
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(aura)
            blink = 10 if int(self.phase) % 14 != 0 else 3
            painter.drawEllipse(QPointF(cx - 30, eye_y), 14, blink)
            painter.drawEllipse(QPointF(cx + 30, eye_y), 14, blink)

        painter.setPen(QPen(aura, 3))
        mouth_width = 42 if self.state != "speaking" else 58
        painter.drawArc(int(cx - mouth_width / 2), int(cy + 12), mouth_width, 20, 0, -180 * 16)

        painter.setPen(QPen(QColor("#475569"), 3))
        painter.drawLine(int(cx), int(cy - 82), int(cx), int(cy - 98))
        painter.setBrush(aura)
        painter.drawEllipse(QPointF(cx, cy - 102), 6, 6)
