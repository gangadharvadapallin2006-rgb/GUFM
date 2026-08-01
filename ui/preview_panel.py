from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout
from pathlib import Path
from datetime import datetime


class PreviewPanel(QWidget):
    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()

        self.title = QLabel("📄 File Preview")

        self.file_name = QLabel("File Name:")
        self.file_size = QLabel("Size:")
        self.file_type = QLabel("Type:")
        self.modified = QLabel("Modified:")

        layout.addWidget(self.title)
        layout.addWidget(self.file_name)
        layout.addWidget(self.file_size)
        layout.addWidget(self.file_type)
        layout.addWidget(self.modified)

        layout.addStretch()

        self.setLayout(layout)

    def update_preview(self, path):
        file = Path(path)

        if not file.exists():
            return

        self.file_name.setText(f"📄 File Name : {file.name}")

        if file.is_file():
            size = file.stat().st_size
            self.file_size.setText(f"📦 Size : {size:,} bytes")
        else:
            self.file_size.setText("📦 Size : Folder")

        self.file_type.setText(f"🏷 Type : {file.suffix}")

        modified = datetime.fromtimestamp(
            file.stat().st_mtime
        )

        self.modified.setText(
            f"📅 Modified : {modified.strftime('%d-%b-%Y %H:%M')}"
        )