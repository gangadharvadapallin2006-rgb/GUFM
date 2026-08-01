from PySide6.QtWidgets import QListWidget


class SideBar(QListWidget):
    def __init__(self):
        super().__init__()

        self.setup_sidebar()

    def setup_sidebar(self):
        self.setMaximumWidth(220)

        self.locations = {
            "🏠 Home": "home",
            "🖥 Desktop": "desktop",
            "📁 Documents": "documents",
            "⬇ Downloads": "downloads",
            "🖼 Pictures": "pictures",
            "🎵 Music": "music",
            "🎬 Videos": "videos",
        }

        self.addItems(self.locations.keys())