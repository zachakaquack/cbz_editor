from typing import override

from PySide6.QtGui import QUndoCommand
from cbz import ComicInfo, PageInfo


class DeletePageCommand(QUndoCommand):
    def __init__(self, model, *args, **kwargs):
        super().__init__(*args, *kwargs)
        self.model = model
        self.comic: ComicInfo = self.model.cbz
        self.old_page: PageInfo
        self.old_index: int = self.model.clicked_page_index

    @override
    def undo(self) -> None:
        # re-add old_page to comic's pages at position old_index
        cbz_pages: list[PageInfo] = self.comic.pages
        _popped_page = cbz_pages.insert(self.old_index, self.old_page)
        self.comic.pages = cbz_pages
        self.model.refresh_cbz()

    @override
    def redo(self) -> None:
        # remove page #{index - 1} from comic's pages
        cbz_pages: list[PageInfo] = self.comic.pages
        self.old_page = cbz_pages.pop(self.old_index)
        self.comic.pages = cbz_pages
        self.model.refresh_cbz()
