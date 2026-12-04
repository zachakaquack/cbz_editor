from typing import override

from PySide6.QtCore import Signal
from PySide6.QtGui import QTransform, Qt
from PySide6.QtWidgets import (
    QFrame,
    QGraphicsProxyWidget,
    QGraphicsScene,
    QGraphicsView,
    QSizePolicy,
    QVBoxLayout,
)
from cbz import PageInfo

from widgets.clickable_page import ClickablePageFrame


class LongStripViewer(QGraphicsView):

    new_page_clicked: Signal = Signal(PageInfo, int)
    pages_reordered: Signal = Signal(list)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.setStyleSheet("background-color: transparent;")
        # width of everything is 680, width of scrollbar is 16
        self.setMinimumWidth(680 + 16)
        self.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)

        self.main_scene: QGraphicsScene = QGraphicsScene()
        self.setScene(self.main_scene)

        self.image_holder = (  # pyright: ignore[reportUnannotatedClassAttribute]
            self._ImageHolder()
        )

        _ = self.image_holder.new_page_clicked.connect(self.new_page_clicked.emit)
        _ = self.image_holder.pages_reordered.connect(self.pages_reordered.emit)

        self.proxy: QGraphicsProxyWidget = self.main_scene.addWidget(self.image_holder)

    def load_pages(self, pages: list[PageInfo]) -> None:
        self.image_holder.load_pages(pages)

    def change_width(self, scale_factor: float) -> None:
        matrix: QTransform = QTransform()
        matrix = matrix.scale(scale_factor, scale_factor)
        self.setTransform(matrix)

    class _ImageHolder(QFrame):

        new_page_clicked: Signal = Signal(PageInfo, int)
        pages_reordered: Signal = Signal(list)

        def __init__(self, *args, **kwargs):
            super().__init__(*args, *kwargs)

            # TODO: add option to rearrange pages

            self.setStyleSheet("background-color: transparent;")
            self.setSizePolicy(
                QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding
            )
            self._previously_selected_index: int = 0

            self.pages: list[ClickablePageFrame] = []

            self.main_layout: QVBoxLayout = QVBoxLayout(self)
            self.setLayout(self.main_layout)
            self.main_layout.setContentsMargins(20, 20, 20, 20)
            self.main_layout.setSpacing(20)
            self.main_layout.setAlignment(
                Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter
            )

        def _clear_layout_only(self) -> None:
            """remove without actually deleting the ClickablePageFrame widgets"""
            while (child := self.main_layout.takeAt(0)) is not None:
                widget = child.widget()
                if widget is not None:
                    widget.setParent(self)

        def _populate_grid(self) -> None:
            """
            actually fill out the grid with the current `self.pages`
            """

            # kill everything first
            self._clear_layout_only()
            for page in self.pages:
                self.main_layout.addWidget(
                    page, alignment=Qt.AlignmentFlag.AlignVCenter
                )

        def load_pages(self, pages: list[PageInfo]) -> None:
            """
            load the pages and prepare layout to be filled
            """
            while (child := self.main_layout.takeAt(0)) is not None:
                if child.widget() and isinstance(child.widget(), ClickablePageFrame):
                    child.widget().deleteLater()  # pyright: ignore[reportOptionalMemberAccess]
            self.pages = []

            for i, page_info in enumerate(pages):
                page = ClickablePageFrame(page_info, index=i)
                _ = page.clicked.connect(self.handle_clicked_page)
                self.pages.append(page)

            self._populate_grid()

        def handle_clicked_page(self, index: int) -> None:
            self._previously_selected_index = index
            self.new_page_clicked.emit(self.pages[index].page_info, index)
            for i, page in enumerate(self.pages):
                if i == index:
                    page.add_border()
                else:
                    page.remove_border()
