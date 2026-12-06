from PySide6.QtCore import QObject, Signal
from cbz import ComicInfo


class CombinerModel(QObject):

    new_cbzs_loaded: Signal = Signal()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.cbzs: list[ComicInfo] | None = None

    def load_comics(self, comics: list[ComicInfo]) -> None:
        self.cbzs = comics
        self.new_cbzs_loaded.emit()
