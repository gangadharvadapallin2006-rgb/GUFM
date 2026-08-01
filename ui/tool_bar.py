from PySide6.QtWidgets import QToolBar
from PySide6.QtGui import QAction



class ToolBar(QToolBar):
    def __init__(self, parent=None):
        super().__init__("Main Toolbar", parent)

        self.create_toolbar()

    def create_toolbar(self):
        self.home_action = QAction("Home", self)
        self.back_action = QAction("Back", self)
        self.forward_action = QAction("Forward", self)
        self.up_action = QAction("Up", self)
        self.refresh_action = QAction("Refresh", self)
        self.new_folder_action = QAction("New Folder", self)
        self.rename_action = QAction("Rename", self)
        self.search_action = QAction("Search", self)
        self.delete_action = QAction("Delete", self)
        self.copy_action = QAction("Copy", self)
        self.cut_action = QAction("Cut", self)
        self.paste_action = QAction("Paste", self)

        self.addAction(self.home_action)
        self.addAction(self.back_action)
        self.addAction(self.forward_action)
        self.addAction(self.up_action)
        self.addSeparator()
        self.addAction(self.refresh_action)
        self.addAction(self.new_folder_action)
        self.addAction(self.rename_action)
        self.addAction(self.delete_action)
        self.addAction(self.rename_action)
        self.addAction(self.delete_action)

        self.addSeparator()

        self.addAction(self.copy_action)
        self.addAction(self.cut_action)
        self.addAction(self.paste_action)

        self.addSeparator()

        self.addAction(self.search_action)
        self.addSeparator()
        self.addAction(self.search_action)