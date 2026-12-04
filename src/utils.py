from PySide6.QtCore import QSize
from PySide6.QtGui import QImage, Qt
from cbz import PageInfo


def page_info_to_qimage(page_info: PageInfo, image_width: int) -> QImage:
    img = QImage.fromData(page_info.content)
    img = img.scaled(
        QSize(image_width, 9999),
        Qt.AspectRatioMode.KeepAspectRatio,
        Qt.TransformationMode.SmoothTransformation,
    )
    return img
