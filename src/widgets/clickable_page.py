from typing import override

from PySide6.QtCore import QBuffer, QIODevice, QMimeData, QSize, Signal
from PySide6.QtGui import QDrag, QImage, QImageReader, QMouseEvent, QPixmap, Qt
from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout
from cbz import PageInfo, PageType

from consts import DEFAULT_PAGE_IMAGE_WIDTH, Colors

PAGE_MIME_TYPE = "application/x-manga-page-index"


class ClickablePageFrame(QLabel):

    clicked: Signal = Signal(int)

    def __init__(self, page_info: PageInfo, index: int, *args, **kwargs):
        super().__init__(*args, *kwargs)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        self.index: int = index
        self.page_info: PageInfo = page_info
        self.pm: QPixmap
        self._setup_page()

        # applies the border for us
        self.remove_border()

    def _setup_page(self) -> None:
        buf = QBuffer()
        buf.setData(self.page_info.content)
        if not buf.open(QIODevice.OpenModeFlag.ReadOnly):
            return

        reader = QImageReader(buf)
        reader.setAutoTransform(True)

        orig_size = reader.size()
        if orig_size.isValid() and orig_size.width() > 0:
            target_w = min(DEFAULT_PAGE_IMAGE_WIDTH, orig_size.width())
            target_h = max(
                1, round(orig_size.height() * (target_w / orig_size.width()))
            )
            reader.setScaledSize(QSize(target_w, target_h))

        img = reader.read()
        buf.close()

        if img.isNull():
            return

        self.pm = QPixmap.fromImage(img)
        self.setPixmap(self.pm)

    def add_border(self) -> None:
        # reset back to "selected" border
        self.setStyleSheet(f"border: 5px solid {Colors.main_hl};")

    def remove_border(self) -> None:
        # change based on our page info
        match self.page_info.type:
            case PageType.FRONT_COVER:
                self.setStyleSheet(f"border: 5px solid {Colors.front_cover}")
            case _:
                self.setStyleSheet("padding: 5px;")

    @override
    def mousePressEvent(self, ev: QMouseEvent, /) -> None:
        self.clicked.emit(self.index)
        return super().mousePressEvent(ev)

    @override
    def mouseMoveEvent(self, ev: QMouseEvent, /) -> None:
        if ev.buttons() & Qt.MouseButton.LeftButton:
            drag = QDrag(self)
            mime = QMimeData()
            mime.setData(PAGE_MIME_TYPE, f"{self.index}".encode())
            drag.setMimeData(mime)
            thumb = self.pm.scaled(
                120,  # MAGIC: arbitrary width
                180,  # MAGIC: arbitrary height
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.FastTransformation,
            )
            drag.setPixmap(thumb)
            drag.setHotSpot(thumb.rect().center())

            _ = drag.exec(Qt.DropAction.MoveAction)
        return super().mouseMoveEvent(ev)
