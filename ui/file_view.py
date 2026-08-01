from PySide6.QtCore import QDir
from PySide6.QtWidgets import QFileSystemModel, QTreeView


class FileView(QTreeView):
    def __init__(self):
        super().__init__()
        self.setup_view()

    def setup_view(self):
        self.model = QFileSystemModel()

        self.model.setRootPath(QDir.homePath())

        self.setModel(self.model)

        self.setRootIndex(
            self.model.index(QDir.homePath())
        )

        self.setAlternatingRowColors(True)
        self.setSortingEnabled(True)

        self.resizeColumnToContents(0)

    def change_directory(self, path):
        """Change the displayed folder."""
        self.setRootIndex(self.model.index(path))

    def refresh_view(self):
        """Refresh the current folder."""
        current_path = self.model.filePath(self.rootIndex())
        self.setRootIndex(self.model.index(current_path))

    def current_path(self):
        """Return the currently selected file/folder."""
        index = self.currentIndex()
        return self.model.filePath(index)