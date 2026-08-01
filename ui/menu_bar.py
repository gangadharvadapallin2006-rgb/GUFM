from PySide6.QtWidgets import QMenuBar


class MenuBar(QMenuBar):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.create_menus()

    def create_menus(self):
        self.file_menu = self.addMenu("File")
        self.edit_menu = self.addMenu("Edit")
        self.view_menu = self.addMenu("View")
        self.tools_menu = self.addMenu("Tools")
        self.help_menu = self.addMenu("Help")