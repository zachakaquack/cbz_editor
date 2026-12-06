from cbz import ComicInfo


class CombinerModel:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.cbzs: list[ComicInfo] | None = None
