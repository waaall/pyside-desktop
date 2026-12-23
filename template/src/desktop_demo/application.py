from .core import item_name


class Items:
    def __init__(self):
        self.names = []

    def add(self, text):
        name = item_name(text)
        if name in self.names:
            raise ValueError("名称已存在")
        self.names.append(name)
        return name
