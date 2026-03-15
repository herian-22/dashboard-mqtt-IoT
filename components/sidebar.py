from PySide6.QtWidgets import QFrame, QVBoxLayout, QPushButton, QLabel, QSpacerItem, QSizePolicy
from PySide6.QtCore import Qt, Signal

class Sidebar(QFrame):
    nav_changed = Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("Sidebar")
        self.setFixedWidth(240)
        
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(10, 20, 10, 20)
        self.layout.setSpacing(10)
        
        # Logo / Title
        self.title_label = QLabel("ANTIGRAVITY HMI")
        self.title_label.setStyleSheet("font-size: 18px; font-weight: bold; color: #00ffd5; margin-bottom: 20px;")
        self.title_label.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(self.title_label)
        
        # Navigation Buttons
        self.btn_dashboard = self._create_nav_btn("Dashboard", 0)
        self.btn_pico = self._create_nav_btn("PICO Benchmarking", 1)
        self.btn_tinyml = self._create_nav_btn("AI Analytics", 2)
        self.btn_adaptation = self._create_nav_btn("Training Log", 3)
        
        self.buttons = [self.btn_dashboard, self.btn_pico, self.btn_tinyml, self.btn_adaptation]
        self.btn_dashboard.setChecked(True)
        
        self.layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))
        
        # Bottom info
        self.status_label = QLabel("SYSTEM: STABLE")
        self.status_label.setStyleSheet("color: #9aa6b2; font-size: 11px;")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(self.status_label)

    def _create_nav_btn(self, text, index):
        btn = QPushButton(text)
        btn.setObjectName("SidebarNav")
        btn.setCheckable(True)
        btn.setAutoExclusive(True)
        btn.clicked.connect(lambda: self.nav_changed.emit(index))
        self.layout.addWidget(btn)
        return btn
