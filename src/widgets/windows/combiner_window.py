from PySide6.QtGui import Qt
from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QScrollArea,
    QSizePolicy,
    QVBoxLayout,
)
from cbz import ComicInfo

from other.combiner_model import CombinerModel


class CombinerWindow(QScrollArea):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.setMinimumSize(int(1664 * 0.9), int(936 * 0.9))
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.setWindowFlag(Qt.WindowType.Window, True)

        self.model: CombinerModel = CombinerModel()

        self.main_frame: QFrame = QFrame()
        self.main_layout: QVBoxLayout = QVBoxLayout(self.main_frame)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        self.main_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter
        )

        self.setWidget(self.main_frame)
        self.setWidgetResizable(True)

        # for i in range(100):
        #     label: QLabel = QLabel(f"combiner #{i + 1}")
        #     self.main_layout.addWidget(label)

    def load_files(self, files: list[str]) -> None:
        # turn each file into a comicinfo
        comics = [ComicInfo.from_cbz(item) for item in files]
        self.model.load_comics(comics)
