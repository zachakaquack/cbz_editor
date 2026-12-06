from PySide6.QtGui import Qt
from PySide6.QtWidgets import QFrame, QPushButton, QSizePolicy, QVBoxLayout


class ButtonsOverlay(QFrame):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.main_layout: QVBoxLayout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(5)
        self.main_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft
        )

        for i in range(5):
            button: QPushButton = QPushButton(f"{i}")
            button.setStyleSheet("padding: 5px;")
            _ = button.clicked.connect(
                lambda _=False, index=i: print(f"button #{index + 1} clicked")
            )
            self.main_layout.addWidget(button)
