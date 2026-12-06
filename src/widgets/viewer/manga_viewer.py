from typing import override

from PySide6.QtCore import QPoint, Signal
from PySide6.QtGui import QDragEnterEvent, QDragMoveEvent, QDropEvent, Qt
from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QScrollArea,
    QSizePolicy,
)
from cbz import PageInfo

from widgets.clickable_page import ClickablePageFrame

PAGE_MIME_TYPE = "application/x-manga-page-index"


class MangaViewer(QScrollArea):

    new_page_clicked: Signal = Signal(PageInfo, int)
    pages_reordered: Signal = Signal(list)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.setAcceptDrops(True)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self._previously_selected_index: int = 0

        # width of everything is 680, width of scrollbar is 16
        self.setMinimumWidth(680 + 16)
        self.pages: list[ClickablePageFrame] = []

        self.main_widget: QFrame = QFrame()
        self.main_layout: QGridLayout = QGridLayout(self.main_widget)
        self.main_widget.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(20, 20, 20, 20)
        self.main_layout.setSpacing(20)
        self.main_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter
        )

        self.setWidget(self.main_widget)
        self.setWidgetResizable(True)

    def _clear_layout_only(self) -> None:
        """remove without actually deleting the ClickablePageFrame widgets"""
        while (child := self.main_layout.takeAt(0)) is not None:
            widget = child.widget()
            if widget is not None:
                widget.setParent(self.main_widget)

    def _populate_grid(self) -> None:
        """
        actually fill out the grid with the current `self.pages`
        """

        # kill everything first
        self._clear_layout_only()
        for i, page in enumerate(self.pages):
            row, column = i // 2, i % 2
            # align vcenter so the borders are drawn properly and they don't stretch
            self.main_layout.addWidget(
                page, row, column, alignment=Qt.AlignmentFlag.AlignVCenter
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

    def _get_widget_pos_in_grid(self, viewer_pos: QPoint) -> QPoint:
        """mangaviewer widget coordinates -> self.main_widget coordinates"""
        global_pos: QPoint = self.mapToGlobal(viewer_pos)
        return self.main_widget.mapFromGlobal(global_pos)

    def _find_drop_index(self, grid_pos: QPoint) -> int | None:
        # will return None if this doesnt go through
        for i, page in enumerate(self.pages):
            if page.geometry().contains(grid_pos):
                return i

    @override
    def dragEnterEvent(self, ev: QDragEnterEvent, /) -> None:
        if ev.mimeData().hasFormat(PAGE_MIME_TYPE):
            ev.acceptProposedAction()
        else:
            ev.ignore()

    @override
    def dragMoveEvent(self, ev: QDragMoveEvent, /) -> None:
        if not ev.mimeData().hasFormat(PAGE_MIME_TYPE):
            ev.ignore()
            return
        ev.accept()

    @override
    def dropEvent(self, ev: QDropEvent, /) -> None:
        if not ev.mimeData().hasFormat(PAGE_MIME_TYPE):
            ev.ignore()
            return

        source_widget = ev.source()
        if (
            not isinstance(source_widget, ClickablePageFrame)
            or source_widget not in self.pages
        ):
            ev.ignore()
            return

        old_index: int = self.pages.index(source_widget)
        grid_pos: QPoint = self._get_widget_pos_in_grid(ev.position().toPoint())
        new_target_index: int | None = self._find_drop_index(grid_pos)
        if new_target_index is None or new_target_index == old_index:
            return

        # the actual swap
        page_to_move = self.pages.pop(old_index)
        self.pages.insert(new_target_index, page_to_move)
        self._previously_selected_index = new_target_index
        page_to_move.index, self.pages[old_index].index = new_target_index, old_index

        self._populate_grid()
        self.handle_clicked_page(self._previously_selected_index)

        # PageInfo object surprisingly has no idea what index its page is, so we can just send it out easily
        self.pages_reordered.emit([p.page_info for p in self.pages])

        ev.setDropAction(Qt.DropAction.MoveAction)
        ev.accept()
