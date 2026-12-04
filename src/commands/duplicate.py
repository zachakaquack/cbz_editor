from typing import override

from PySide6.QtGui import QUndoCommand
from cbz import ComicInfo, PageInfo


class DuplicatePageCommand(QUndoCommand):
    def __init__(self, model, *args, **kwargs):
        super().__init__(*args, *kwargs)
        self.model = model
        self.comic: ComicInfo = self.model.cbz
        self.old_index: int = self.model.clicked_page_index

    @override
    def undo(self) -> None:
        # re-add old_page to comic's pages at position old_index
        cbz_pages: list[PageInfo] = self.comic.pages
        _ = cbz_pages.pop(self.old_index + 1)
        self.comic.pages = cbz_pages
        self.model.refresh_cbz()

    @override
    def redo(self) -> None:
        cbz_pages: list[PageInfo] = self.comic.pages
        cbz_pages.insert(self.old_index + 1, cbz_pages[self.old_index])
        self.comic.pages = cbz_pages
        self.model.refresh_cbz()
