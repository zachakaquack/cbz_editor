from PySide6.QtGui import Qt
from PySide6.QtWidgets import QFrame, QLabel, QSizePolicy, QVBoxLayout


class NoPagesSplash(QFrame):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.setMinimumWidth(680 + 16)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        self.main_layout: QVBoxLayout = QVBoxLayout(self)
        self.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(10, 10, 10, 10)
        self.main_layout.setSpacing(100)
        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label1: QLabel = QLabel(":(")
        label2: QLabel = QLabel("No pages found in this .cbz file!")

        label1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label1.setStyleSheet("font-size: 128px; color: white;")
        label2.setStyleSheet("font-size: 32px; color: gray;")

        self.main_layout.addWidget(label1)
        self.main_layout.addWidget(label2)

    def load_pages(self, _) -> None:
        pass
