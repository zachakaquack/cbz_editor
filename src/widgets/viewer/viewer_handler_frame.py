from typing import override

from PySide6.QtCore import QPoint, QRect, Signal
from PySide6.QtGui import QDropEvent, QResizeEvent, Qt
from PySide6.QtWidgets import QFrame, QSizePolicy, QVBoxLayout
from cbz import PageInfo

from consts import Colors
from widgets.no_pages_splash import NoPagesSplash
from widgets.switcher import Switcher
from widgets.viewer.buttons_overlay import ButtonsOverlay
from widgets.viewer.longstrip_viewer import LongStripViewer
from widgets.viewer.manga_viewer import MangaViewer


class ViewerHandlerFrame(QFrame):

    new_page_clicked: Signal = Signal(PageInfo, int)  # index of page
    pages_reordered: Signal = Signal(list)  # list[PageInfo]
    switched_to_manga: Signal = Signal()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self._page_infos: list[PageInfo] = []

        self.setStyleSheet(f"background-color: {Colors.viewer_bg};")
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        self.main_layout: QVBoxLayout = QVBoxLayout(self)
        self.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        self.main_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter
        )

        # each viewer will recv a list of PageInfo's which do hold image data
        # each viewer is responsible to display the images in their own way
        # (manga vs long strip)
        self.switcher: Switcher = Switcher(self)
        self.switcher.setGeometry(self.rect())

        self.manga_viewer: MangaViewer = MangaViewer()
        self.long_strip_viewer: LongStripViewer = LongStripViewer()
        self.no_pages_splash: NoPagesSplash = NoPagesSplash()

        self.overlay: ButtonsOverlay = ButtonsOverlay(self)
        self.overlay.move(0, 0)
        self.overlay.raise_()

        _ = self.switcher.addSwitcher("manga", self.manga_viewer)
        _ = self.switcher.addSwitcher("long_strip", self.long_strip_viewer)
        _ = self.switcher.addSwitcher("no_pages", self.no_pages_splash)
        _ = self.switcher.setMainSwitch("no_pages")

        _ = self.manga_viewer.new_page_clicked.connect(self.new_page_clicked.emit)
        _ = self.manga_viewer.pages_reordered.connect(self.pages_reordered.emit)

        _ = self.long_strip_viewer.new_page_clicked.connect(self.new_page_clicked.emit)
        _ = self.long_strip_viewer.pages_reordered.connect(self.pages_reordered.emit)

    def reset_pages(self) -> None:
        self._page_infos = []

    def load_pages_and_switch(
        self, pages: list[PageInfo] | None, switch_to: str = "dontswitch"
    ) -> None:

        # if we get pages, use those pages now and in the future
        if pages is not None:
            self._page_infos = pages

        # if we recv pages and there are none, swap to splash screen
        if self._page_infos == []:
            _ = self.switcher.switchTo("no_pages")
            return

        # if we're on no pages splash, switch to manga by default
        if self.switcher.active_switch and self.switcher.active_switch[0] == "no_pages":
            _ = self.switcher.switchTo("manga")
            # used to tell the sidebar to disable the width meter
            self.switched_to_manga.emit()

        if switch_to != "dontswitch":
            _ = self.switcher.switchTo(switch_to)
        if self.switcher.active_switch:
            _current_name, current_widget = self.switcher.active_switch
            current_widget.load_pages(self._page_infos)

    @override
    def dropEvent(self, ev: QDropEvent, /) -> None:
        return super().dropEvent(ev)

    @override
    def resizeEvent(self, event: QResizeEvent, /) -> None:
        new_rect: QRect = self.switcher.rect()
        new_rect.setSize(event.size())
        self.switcher.setGeometry(new_rect)

        padding_rect: QRect = QRect(QPoint(10, 10), self.overlay.sizeHint())
        self.overlay.setGeometry(padding_rect)

        return super().resizeEvent(event)
