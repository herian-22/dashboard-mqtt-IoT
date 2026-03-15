from PySide6.QtWidgets import QFrame, QVBoxLayout, QHBoxLayout, QLabel, QGraphicsDropShadowEffect
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor

class HeroCard(QFrame):
    def __init__(self, title, value, unit="", shadow_color="#00ffd5", parent=None):
        super().__init__(parent)
        self.setObjectName("Card")
        self.setMinimumHeight(120)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 15, 20, 15)
        
        self.title_label = QLabel(title.upper())
        self.title_label.setObjectName("MutedText")
        self.title_label.setStyleSheet("font-size: 11px; font-weight: bold; letter-spacing: 1px;")
        
        self.value_container = QHBoxLayout()
        self.value_label = QLabel(value)
        self.value_label.setObjectName("HeroValue")
        self.unit_label = QLabel(unit)
        self.unit_label.setStyleSheet(f"color: {shadow_color}; font-size: 14px; font-weight: bold; margin-bottom: 5px;")
        self.unit_label.setAlignment(Qt.AlignBottom)
        
        self.value_container.addWidget(self.value_label)
        self.value_container.addWidget(self.unit_label)
        self.value_container.addStretch()
        
        layout.addWidget(self.title_label)
        layout.addLayout(self.value_container)
        
        # Glow Effect
        self._shadow = QGraphicsDropShadowEffect(self)
        self._shadow.setBlurRadius(20)
        self._shadow.setColor(QColor(shadow_color))
        self._shadow.setOffset(0, 0)
        self.setGraphicsEffect(self._shadow)
        
    def update_value(self, value):
        self.value_label.setText(str(value))
