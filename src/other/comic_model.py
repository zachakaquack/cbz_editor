from pathlib import Path
from PySide6.QtGui import QUndoStack
from PySide6.QtWidgets import QFileDialog
from cbz import (
    AgeRating,
    ComicInfo,
    Format,
    LanguageISO,
    Manga,
    PageInfo,
    PageType,
    Rating,
    YesNo,
)

from PySide6.QtCore import QObject, Signal
from langcodes import Language

from commands.delete_page import DeletePageCommand
from commands.duplicate import DuplicatePageCommand
from commands.join_right_over import JoinRightOverCommand
from commands.join_right_remaining_over import JoinRightRemainingOverCommand
from commands.join_right_remaining_under import JoinRightRemainingUnderCommand
from commands.join_right_under import JoinRightUnderCommand
from other.information_enum import InformationUpdateType
from other.page_actions_enum import PageActions


class ComicModel(QObject):

    new_cbz_loaded: Signal = Signal()
    pages_updated: Signal = Signal()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.current_cbz_path: Path | None = None
        self.cbz: ComicInfo | None = None
        self.clicked_page: PageInfo | None = None
        self.clicked_page_index: int = -1

        self.edit_stack: QUndoStack = QUndoStack()

    def close_current_cbz(self) -> None:
        self.current_cbz_path = None
        self.cbz = None
        self.clicked_page = None
        self.clicked_page_index = -1
        self.edit_stack.clear()

    def _update_cbz(self) -> None:
        if self.current_cbz_path:
            self.cbz = ComicInfo.from_cbz(self.current_cbz_path)
            self.clicked_page = self.cbz.pages[0]
            self.clicked_page_index = 0
            self.new_cbz_loaded.emit()

    def get_all_pages_pageinfo(self) -> list[PageInfo]:
        return self.cbz.pages if self.cbz else []

    def update_current_cbz_path(self, new_path: Path) -> None:
        self.current_cbz_path = new_path
        self._update_cbz()

    def update_current_page(self, new_page_info: PageInfo, new_index: int) -> None:
        self.clicked_page = new_page_info
        self.clicked_page_index = new_index

    def update_page_order(self, new_page_order: list[PageInfo]) -> None:
        if self.cbz:
            self.cbz.pages = new_page_order

    def refresh_cbz(self) -> None:
        # it's gonna be in the same spot, so just reload it
        self.new_cbz_loaded.emit()

    def handle_new_page_action(self, action: PageActions) -> None:

        if self.cbz is None:
            return

        match action:
            case PageActions.JOIN_RIGHT_OVER:
                self._join_right_over()
            case PageActions.JOIN_RIGHT_UNDER:
                self._join_right_under()

            case PageActions.JOIN_RIGHT_REMAINING_OVER:
                self._join_right_remaining_over()
            case PageActions.JOIN_RIGHT_REMAINING_UNDER:
                self._join_right_remaining_under()

            case PageActions.REMOVE_PAGE:
                self._remove_page()
            case PageActions.DUPLICATE_PAGE:
                self._duplicate_page()

            case PageActions.ADD_PAGE:
                self._add_page()
            case PageActions.EXPORT_PAGE:
                self._export_page()

    # these four functions below don't need to check
    # for self.cbz existing because the functions will not
    # be called if self.cbz doesn't exist
    def _join_right_over(self) -> None:
        # dont do it if no room to join right
        if self.clicked_page_index >= len(self.cbz.pages) - 1:
            return

        self.edit_stack.push(JoinRightOverCommand(self))

    def _join_right_under(self) -> None:
        # dont do it if no room to join right
        if self.clicked_page_index >= len(self.cbz.pages) - 1:
            return

        self.edit_stack.push(JoinRightUnderCommand(self))

    def _join_right_remaining_over(self) -> None:
        # dont do it if no room to join right
        if self.clicked_page_index >= len(self.cbz.pages) - 1:
            return
        self.edit_stack.push(JoinRightRemainingOverCommand(self))

    def _join_right_remaining_under(self) -> None:
        # dont do it if no room to join right
        if self.clicked_page_index >= len(self.cbz.pages) - 1:
            return
        self.edit_stack.push(JoinRightRemainingUnderCommand(self))

    def _remove_page(self) -> None:
        if self.clicked_page_index != -1:
            self.edit_stack.push(DeletePageCommand(self))

        if self.cbz is not None and len(self.cbz.pages) == 0:
            self.clicked_page_index = -1
            self.clicked_page = None

    def _duplicate_page(self) -> None:
        if self.clicked_page_index != -1:
            self.edit_stack.push(DuplicatePageCommand(self))

    def prepare_filename(self) -> str:
        series = "Unknown Series" if not self.cbz else self.cbz.series
        number = "Unknown Number" if not self.cbz else self.cbz.number
        return f"{series} - Chapter {number}" + ".cbz"

    def prepare_page_filename(self) -> str:
        series = "Unknown Series" if not self.cbz else self.cbz.series
        number = "Unknown Number" if not self.cbz else self.cbz.number
        page_index = "?" if not self.cbz else self.clicked_page_index
        return f"{series} - Chapter {number} - Page #{page_index}" + ".png"

    def save_cbz_to(self, path: Path) -> None:
        if self.cbz:
            self.cbz.save(path)

    def _add_page(self) -> None:
        popup: QFileDialog = QFileDialog()
        # TODO: open more than one file at once, open a dir of images
        file, _ = popup.getOpenFileName(
            caption="Choose Image File...", filter="Image Files (*.png *.jpg)"
        )

        if self.cbz is None:
            return

        if file:
            page: PageInfo = PageInfo.load(file)
            self._check_pages_before_adding(page)
            if self.clicked_page_index == -1:
                # if we haven't selected a page yet, default to beginning of list
                self.cbz.pages.insert(0, page)
            else:
                self.cbz.pages.insert(self.clicked_page_index + 1, page)
            self.refresh_cbz()
            self.pages_updated.emit()

    def _check_pages_before_adding(self, most_recent_added_page: PageInfo) -> None:

        if self.cbz is None:
            return

        # TODO: warning here when add warning system

        # only check if we have more than one page, otherwise duplicate page will trigger
        for i, page in enumerate(self.cbz.pages):
            if page.content == most_recent_added_page.content:
                print("DUPLICATE PAGE ON INDEX:", i)

    def _export_page(self) -> None:
        if self.clicked_page_index == -1:
            return

        popup: QFileDialog = QFileDialog()
        save_location = popup.getSaveFileName(
            caption="Save .png File...",
            dir=self.prepare_page_filename(),
            filter="All Files(*);;Comic Files(*.png)",
        )[0]
        if not save_location:
            return
        if self.clicked_page:
            self.clicked_page.save(save_location)

    def create_new_cbz(self) -> None:
        self.cbz = ComicInfo(title="New .cbz")
        self.refresh_cbz()

    # KILL EVERYONE!!!!!
    # surely theres a better way to do this
    def handle_updated_information(
        self, info_type: InformationUpdateType, new_value: str
    ) -> None:

        if not self.cbz:
            return
        if not self.clicked_page:
            return

        # print(f"{info_type = }, {new_value = }")
        match info_type:
            case InformationUpdateType.PAGE_TYPE:
                self.clicked_page.type = PageType(new_value)
                self.cbz.pages[self.clicked_page_index] = self.clicked_page
            case InformationUpdateType.IS_DOUBLE_PAGE:
                self.clicked_page.double = True if new_value == "Yes" else False
                self.cbz.pages[self.clicked_page_index] = self.clicked_page

            case InformationUpdateType.TITLE:
                self.cbz.title = new_value
            case InformationUpdateType.SERIES:
                self.cbz.series = new_value
            case InformationUpdateType.NUMBER:
                self.cbz.number = int(new_value)
            case InformationUpdateType.COUNT:
                self.cbz.count = int(new_value)
            case InformationUpdateType.VOLUME:
                self.cbz.volume = int(new_value)
            case InformationUpdateType.YEAR:
                self.cbz.year = int(new_value)
            case InformationUpdateType.MONTH:
                self.cbz.month = int(new_value)
            case InformationUpdateType.DAY:
                self.cbz.day = int(new_value)
            case InformationUpdateType.WRITER:
                self.cbz.writer = new_value
            case InformationUpdateType.PENCILLER:
                self.cbz.penciller = new_value
            case InformationUpdateType.INKER:
                self.cbz.inker = new_value
            case InformationUpdateType.COLORIST:
                self.cbz.colorist = new_value
            case InformationUpdateType.LETTERER:
                self.cbz.letterer = new_value
            case InformationUpdateType.COVER_ARTIST:
                self.cbz.cover_artist = new_value
            case InformationUpdateType.EDITOR:
                self.cbz.editor = new_value
            case InformationUpdateType.TRANSLATOR:
                self.cbz.translator = new_value
            case InformationUpdateType.PUBLISHER:
                self.cbz.publisher = new_value
            case InformationUpdateType.IMPRINT:
                self.cbz.imprint = new_value
            case InformationUpdateType.GENRE:
                self.cbz.genre = new_value
            case InformationUpdateType.TAGS:
                self.cbz.tags = new_value
            case InformationUpdateType.WEB:
                self.cbz.web = new_value
            case InformationUpdateType.LANGUAGE_ISO:
                # TODO: visible error to user here
                try:
                    if not Language.get(new_value).is_valid():
                        raise ValueError(f"Invalid ISO language code: {new_value!r}")
                except ValueError:
                    raise
                except Exception as e:
                    raise ValueError(f"Invalid ISO language code: {new_value!r}") from e
                self.cbz.language_iso = LanguageISO(new_value)
            case InformationUpdateType.FORMAT:
                self.cbz.format = Format(new_value)
            case InformationUpdateType.BLACK_WHITE:
                self.cbz.black_white = YesNo(new_value)
            case InformationUpdateType.MANGA:
                match new_value:
                    case "Right to Left (Manga)":
                        self.cbz.manga = Manga("Yes")
                    case "Left to Right (Comic)":
                        self.cbz.manga = Manga("No")
                    case "Left to Right (Manga)":
                        self.cbz.manga = Manga("YesAndRightToLeft")
                    case _:
                        self.cbz.manga = Manga("Unknown")

            case InformationUpdateType.AGE_RATING:
                self.cbz.age_rating = AgeRating(new_value)
            case InformationUpdateType.COMMUNITY_RATING:
                try:
                    fl: float = float(new_value)
                except ValueError:
                    fl = 0
                # TODO: error visible to user here
                if fl < 0 or fl > 5.0:
                    fl = 0
                self.cbz.community_rating = Rating(fl)
            case InformationUpdateType.SUMMARY:
                self.cbz.summary = new_value
            case InformationUpdateType.CHARACTERS:
                self.cbz.characters = new_value
            case InformationUpdateType.TEAMS:
                self.cbz.teams = new_value
            case InformationUpdateType.LOCATIONS:
                self.cbz.locations = new_value
            case InformationUpdateType.STORY_ARC:
                self.cbz.story_arc = new_value
            case InformationUpdateType.STORY_ARC_NUMBER:
                self.cbz.story_arc_number = int(new_value)
            case InformationUpdateType.MAIN_CHARACTER_OR_TEAM:
                self.cbz.main_character_or_team = new_value
            case InformationUpdateType.SCAN_INFORMATION:
                self.cbz.scan_information = new_value
            case InformationUpdateType.EAN:
                self.cbz.ean = new_value
            case InformationUpdateType.BOOK_PRICE:
                self.cbz.book_price = new_value

        self.refresh_cbz()
        self.pages_updated.emit()
