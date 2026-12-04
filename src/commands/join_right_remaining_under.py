from io import BytesIO
from pathlib import Path
from typing import override
from os import remove as os_remove

from PIL import Image
from PySide6.QtGui import QUndoCommand
from cbz import ComicInfo, PageInfo


class JoinRightRemainingUnderCommand(QUndoCommand):
    """
    joins pages rightward for the rest of the pages
    """

    def __init__(self, model, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.model = model
        self.comic: ComicInfo = self.model.cbz
        self.old_starting_index: int  # first left-page that gets joined
        self.old_pages: list[PageInfo] = []  # a backup of the entire pages to undo to

    @override
    def undo(self) -> None:
        # just replace the pages with the backup lol
        cbz_pages = self.comic.pages
        new_pages: list[PageInfo] = cbz_pages[0 : self.old_starting_index]
        new_pages.extend(self.old_pages)
        self.comic.pages = new_pages
        self.model.refresh_cbz()

    @override
    def redo(self) -> None:
        # combine the two pages, replace pages[old_left_page_index] w/ combined page
        cbz_pages = self.comic.pages
        self.old_starting_index = self.model.clicked_page_index
        new_pages: list[PageInfo] = cbz_pages[0 : self.old_starting_index]
        for i in range(self.old_starting_index, len(cbz_pages), 2):

            # don't try to combine the last page if there is no other page to combine
            # just add the page to the end and leave it alone
            if i >= len(cbz_pages) - 1:
                new_pages.extend(cbz_pages[i:])
                break

            img1 = Image.open(BytesIO(cbz_pages[i].content))
            img2 = Image.open(BytesIO(cbz_pages[i + 1].content))
            blank = Image.new(
                "RGBA", (max(img1.width, img2.width), img1.height + img2.height)
            )
            blank.paste(img2)
            blank.paste(img1, (0, img2.height))

            # this does not work for some reason
            # new_page: PageInfo = PageInfo.loads(blank.tobytes())

            # workaround time
            # some bullshit method of getting the actual page number
            # i just came up with it randomly and its probably not the best but oh well
            actual_page_num: int = (i % 2 + i) // 2
            TEMP_FILE = Path.cwd() / f"{actual_page_num:003}.png"
            blank.save(TEMP_FILE, "PNG")
            new_page: PageInfo = PageInfo.load(TEMP_FILE)
            os_remove(TEMP_FILE)

            # backup the old pages
            self.old_pages.append(cbz_pages[i])
            self.old_pages.append(cbz_pages[i + 1])

            new_pages.append(new_page)

        self.comic.pages = new_pages
        self.model.refresh_cbz()
