from enum import Enum


class PageActions(Enum):
    """
    actions used for the Actions page for each action
    """

    JOIN_RIGHT_OVER = 0
    """
    put the currently selected page over the right page
    """
    JOIN_RIGHT_UNDER = 1
    """
    put the currently selected page under the right page
    """

    JOIN_RIGHT_REMAINING_OVER = 2
    """
    for each page pairing remaining to the right of the selected page,
    combine them with the "left" page going under the "right" page
    for example, the "left" page is the selected page
    """
    JOIN_RIGHT_REMAINING_UNDER = 3
    """
    for each page pairing remaining to the right of the selected page,
    combine them with the "left" page going under the "right" page
    for example, the "left" page is the selected page
    """

    REMOVE_PAGE = 4
    """
    remove selected page
    """
    DUPLICATE_PAGE = 5
    """
    duplicate selected page
    """

    ADD_PAGE = 6
    """
    open a file gui and add a page
    adds page to right of selected page
    if no page selected, add to beginning of all pages
    """
    EXPORT_PAGE = 7
    """
    export selected page
    if no page selected, does nothing
    """
