from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame
from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve, Property, QRect
from PySide6.QtGui import QPainter, QColor, QPen, QBrush

class MQTTPill(QLabel):
    def __init__(self, parent=None):
        super().__init__("MQTT: CONNECTED", parent)
        self.setObjectName("StatusPill")
        self.setAlignment(Qt.AlignCenter)

class CircularGauge(QWidget):
    def __init__(self, title="CPU LOAD", parent=None):
        super().__init__(parent)
        self.setMinimumSize(120, 120)
        self.value = 0
        self.title = title
        
    def set_value(self, val):
        self.value = val
        self.update()
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        rect = self.rect().adjusted(10, 10, -10, -10)
        
        # Background Arc
        painter.setPen(QPen(QColor("#1b2130"), 8))
        painter.drawArc(rect, -45 * 16, 270 * 16)
        
        # Value Arc
        painter.setPen(QPen(QColor("#66ccff"), 8))
        span_angle = int(self.value / 100.0 * 270 * 16)
        painter.drawArc(rect, (225 - (self.value/100.0 * 270)) * 16, span_angle) # Fixed angle logic
        
        # Correct value arc starting from bottom left
        painter.drawArc(rect, 225 * 16, -span_angle)
        
        # Text
        painter.setPen(QColor("#eaf6ff"))
        painter.setFont(self.font())
        painter.drawText(rect, Qt.AlignCenter, f"{int(self.value)}%")
        
        painter.setPen(QColor("#9aa6b2"))
        painter.drawText(rect.adjusted(0, 30, 0, 0), Qt.AlignCenter, self.title)

class AnomalyBanner(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(40)
        self.setObjectName("Card")
        self.layout = QHBoxLayout(self)
        self.layout.setContentsMargins(15, 0, 15, 0)
        
        self.label = QLabel("SYSTEM STATUS: NOMINAL")
        self.label.setStyleSheet("font-weight: bold; letter-spacing: 1px;")
        self.layout.addWidget(self.label)
        self.layout.addStretch()
        
        self.setStyleSheet("background-color: #1b2130; border: 1px solid #1b2130;")

    def set_anomaly(self, is_anomaly):
        if is_anomaly:
            self.label.setText("⚠ ANOMALY DETECTED")
            self.setStyleSheet("background-color: rgba(255, 110, 199, 0.2); border: 2px solid #ff6ec7;")
            self.label.setStyleSheet("color: #ff6ec7; font-weight: bold;")
        else:
            self.label.setText("SYSTEM STATUS: NOMINAL")
            self.setStyleSheet("background-color: #1b2130; border: 1px solid #1b2130;")
            self.label.setStyleSheet("color: #00ffd5; font-weight: bold;")

class PulseIndicator(QWidget):
    def __init__(self, color="#ff6ec7", parent=None):
        super().__init__(parent)
        self.setFixedSize(20, 20)
        self.color = QColor(color)
        self._opacity = 0.5
        
        self.anim = QPropertyAnimation(self, b"opacity")
        self.anim.setDuration(1200)
        self.anim.setStartValue(0.2)
        self.anim.setEndValue(1.0)
        self.anim.setEasingCurve(QEasingCurve.InOutQuad)
        self.anim.setLoopCount(-1)
        self.anim.start()

    @Property(float)
    def opacity(self):
        return self._opacity

    @opacity.setter
    def opacity(self, val):
        self._opacity = val
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        c = self.color
        c.setAlphaF(self._opacity)
        painter.setBrush(QBrush(c))
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(self.rect().adjusted(2, 2, -2, -2))
        
        # Inner solid dot
        c.setAlphaF(1.0)
        painter.setBrush(QBrush(c))
        painter.drawEllipse(self.rect().adjusted(6, 6, -6, -6))
