from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QProgressBar, QFrame
from components.indicators import PulseIndicator

class OnlineAdaptationView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        title = QLabel("ONLINE ADAPTATION")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #eaf6ff;")
        layout.addWidget(title)
        
        # Training Status
        status_card = QFrame()
        status_card.setObjectName("Card")
        status_layout = QHBoxLayout(status_card)
        
        self.pulse = PulseIndicator()
        self.status_text = QLabel("MODEL TRAINING IN PROGRESS...")
        self.status_text.setStyleSheet("font-weight: bold; color: #ff6ec7;")
        
        status_layout.addWidget(self.pulse)
        status_layout.addWidget(self.status_text)
        status_layout.addStretch()
        
        layout.addWidget(status_card)
        
        # Progress Bar
        progress_label = QLabel("MEMORY ARENA UTILIZATION")
        progress_label.setObjectName("MutedText")
        self.progress = QProgressBar()
        self.progress.setValue(72)
        
        layout.addWidget(progress_label)
        layout.addWidget(self.progress)
        
        # Log Placeholder
        log_label = QLabel("TRAINING LOGS")
        log_label.setObjectName("MutedText")
        self.log_area = QLabel("Epoch 1/10: Loss 0.045\nEpoch 2/10: Loss 0.038\nEpoch 3/10: Loss 0.032...")
        self.log_area.setStyleSheet("background-color: #070812; padding: 10px; border-radius: 8px; font-family: monospace; color: #9aa6b2;")
        self.log_area.setAlignment(Qt.AlignTop)
        
        layout.addWidget(log_label)
        layout.addWidget(self.log_area)
        
        layout.addStretch()
from PySide6.QtCore import Qt
