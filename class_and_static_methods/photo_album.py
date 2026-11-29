from math import ceil


class PhotoAlbum:
    PHOTOS_PER_PAGE = 4
    def __init__(self, pages):
        self.pages = pages
        self.photos: list[list[str]] = [[] for _ in range(self.pages)]

    @classmethod
    def from_photos_count(cls, photos_count):
        return cls(ceil(photos_count / cls.PHOTOS_PER_PAGE))

    def add_photo(self, label):
        for i, page in enumerate(self.photos):
            if len(page) < self.PHOTOS_PER_PAGE:
                page.append(label)
                return f"{label} photo added successfully on page {i + 1} slot {len(page)}"
        return "No more free slots"

    def display(self):
        page_sep = "-" * 11 + "\n"
        result = page_sep
        for page in self.photos:
            result += " ".join(["[]" for _ in page]) + "\n"
            result += page_sep

        return result.strip()


