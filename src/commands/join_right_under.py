from io import BytesIO
from pathlib import Path
from typing import override
from os import remove as os_remove

from PIL import Image
from PySide6.QtGui import QUndoCommand
from cbz import ComicInfo, PageInfo


class JoinRightUnderCommand(QUndoCommand):
    """
    joins pages rightward. the selected image goes UNDER the RIGHT image
    """

    def __init__(self, model, *args, **kwargs):
        super().__init__(*args, *kwargs)
        self.model = model
        self.comic: ComicInfo = self.model.cbz
        self.old_left_page: PageInfo = self.model.clicked_page
        self.old_left_page_index: int = self.model.clicked_page_index
        self.old_right_page: PageInfo

    @override
    def undo(self) -> None:
        # replace pages[old_left_page_index] with old_left_page, insert old_right_page index + 1
        cbz_pages = self.comic.pages
        cbz_pages[self.old_left_page_index] = self.old_left_page
        cbz_pages.insert(self.old_left_page_index + 1, self.old_right_page)
        self.comic.pages = cbz_pages
        self.model.refresh_cbz()

    @override
    def redo(self) -> None:
        # combine the two pages, replace pages[old_left_page_index] w/ combined page
        cbz_pages = self.comic.pages

        img1 = Image.open(BytesIO(cbz_pages[self.old_left_page_index].content))
        img2 = Image.open(BytesIO(cbz_pages[self.old_left_page_index + 1].content))
        blank = Image.new(
            "RGBA", (max(img1.width, img2.width), img1.height + img2.height)
        )
        blank.paste(img2)
        blank.paste(img1, (0, img2.height))

        # this does not work for some reason
        # new_page: PageInfo = PageInfo.loads(blank.tobytes())

        # workaround time
        TEMP_FILE = Path.cwd() / f"{self.old_left_page_index:03}.png"
        blank.save(TEMP_FILE, "PNG")
        new_page: PageInfo = PageInfo.load(TEMP_FILE)
        os_remove(TEMP_FILE)

        cbz_pages[self.old_left_page_index] = new_page
        self.old_right_page = cbz_pages.pop(self.old_left_page_index + 1)
        self.comic.pages = cbz_pages

        self.model.refresh_cbz()
