from PySide6.QtWidgets import (
    QLabel,
    QHBoxLayout,
    QMainWindow,
    QWidget,
    QInputDialog,
    QMessageBox,
)
from ui.file_view import FileView
from ui.menu_bar import MenuBar
from ui.side_bar import SideBar
from ui.tool_bar import ToolBar
from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QSplitter
from ui.preview_panel import PreviewPanel
from managers.file_manager import FileManager



class MainWindow(QMainWindow):
   def paste_item(self):
    if self.clipboard["path"] is None:
        QMessageBox.information(
            self,
            "Paste",
            "Clipboard is empty."
        )
        return

    destination = self.file_view.model.filePath(
        self.file_view.rootIndex()
    )

    try:
        if self.clipboard["operation"] == "copy":
            FileManager.copy_item(
                self.clipboard["path"],
                destination
            )

        elif self.clipboard["operation"] == "cut":
            FileManager.move_item(
                self.clipboard["path"],
                destination
            )

            self.clipboard = {
                "path": None,
                "operation": None
            }

        self.file_view.refresh_view()

        print("Paste completed!")

    except Exception as e:
        QMessageBox.critical(
            self,
            "Paste Error",
            str(e)
        )
        
   def cut_selected_item(self):
      index = self.file_view.currentIndex()

      if not index.isValid():
        QMessageBox.warning(
            self,
            "Cut",
            "Please select a file or folder."
        )
        return

      self.clipboard = {
        "path": self.file_view.model.filePath(index),
        "operation": "cut"
    }

      print("Cut:", self.clipboard)
   def copy_selected_item(self):
     index = self.file_view.currentIndex()

     if not index.isValid():
        QMessageBox.warning(
            self,
            "Copy",
            "Please select a file or folder."
        )
        return

     self.clipboard = {
        "path": self.file_view.model.filePath(index),
        "operation": "copy"
    }

     print("Copied:", self.clipboard)
    
   def delete_selected_item(self):
        index = self.file_view.currentIndex()

        if not index.isValid():
            QMessageBox.warning(
              self,
              "Delete",
              "Please select a file or folder."
            )
            return

        path = self.file_view.model.filePath(index)

        reply = QMessageBox.question(
           self,
           "Delete",
           f"Delete\n\n{path} ?",
        QMessageBox.Yes | QMessageBox.No
    )

        if reply == QMessageBox.Yes:
         try:
            FileManager.delete_item(path)

            current_path = self.file_view.model.filePath(
                self.file_view.rootIndex()
            )

            self.file_view.change_directory(current_path)

            print("Deleted!")

         except Exception as e:
            QMessageBox.critical(
                self,
                "Delete Error",
                str(e)
            )
   def rename_selected_item(self):
       index = self.file_view.currentIndex()

       if not index.isValid():
        QMessageBox.warning(
            self,
            "Rename",
            "Please select a file or folder first."
        )
        return

       old_path = self.file_view.model.filePath(index)

       from pathlib import Path
       old_name = Path(old_path).name

       new_name, ok = QInputDialog.getText(
        self,
        "Rename",
        "Enter new name:",
        text=old_name
    )

       if ok and new_name.strip():
        try:
            FileManager.rename_item(old_path, new_name)

            self.file_view.refresh_view()

            print("Renamed successfully!")

        except Exception as e:
            QMessageBox.critical(
                self,
                "Rename Error",
                str(e)
            )
    
   def create_new_folder(self):
       current_index = self.file_view.rootIndex()

       current_path = self.file_view.model.filePath(current_index)

       new_folder = FileManager.create_folder(current_path)

       print("Created:", new_folder)

       self.file_view.refresh_view()
   def open_selected_file(self, index):
       path = self.file_view.model.filePath(index)
       FileManager.open_file(path)
   def update_preview(self, index):
        path = self.file_view.model.filePath(index)
        self.preview_panel.update_preview(path)
   def change_folder(self, folder_name):
      print(">>> change_folder() called <<<")
      home = Path.home()

      folder_map = {
        "🏠 Home": home,
        "🖥 Desktop": home / "Desktop",
        "📁 Documents": home / "Documents",
        "⬇ Downloads": home / "Downloads",
        "🖼 Pictures": home / "Pictures",
        "🎵 Music": home / "Music",
        "🎬 Videos": home / "Videos",
    }

      folder = folder_map.get(folder_name)

      if folder and folder.exists():
        self.file_view.change_directory(str(folder))
   def __init__(self):
     super().__init__()

     self.clipboard = {
        "path": None,
        "operation": None,
    }

     self.setup_window()

   def setup_window(self):
        self.setWindowTitle("Universal File Manager")
        self.resize(1200, 800)

        self.setMenuBar(MenuBar(self))
       

        # Main widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main layout
        layout = QHBoxLayout()
        central_widget.setLayout(layout)

        # Sidebar
        

        self.sidebar = SideBar()
        self.file_view = FileView()
        self.file_view.doubleClicked.connect(self.open_selected_file)
       

        self.sidebar.currentTextChanged.connect(self.change_folder)
        splitter = QSplitter(Qt.Horizontal)

        splitter.addWidget(self.sidebar)
        splitter.addWidget(self.file_view)

        self.preview_panel = PreviewPanel()
        self.file_view.clicked.connect(self.update_preview)
        splitter.addWidget(self.preview_panel)

        splitter.setSizes([220, 600, 400])
        self.toolbar = ToolBar(self)
        self.addToolBar(self.toolbar)
        self.toolbar.new_folder_action.triggered.connect(
            self.create_new_folder
    )
        self.toolbar.rename_action.triggered.connect(
            self.rename_selected_item
    )
        self.toolbar.delete_action.triggered.connect(
            self.delete_selected_item
)
        self.toolbar.copy_action.triggered.connect(
    self.copy_selected_item
)

        self.toolbar.cut_action.triggered.connect(
     self.cut_selected_item
)

        self.toolbar.paste_action.triggered.connect(
     self.paste_item
)
        layout.addWidget(splitter)
      
