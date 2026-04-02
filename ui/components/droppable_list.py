from PyQt5.QtWidgets import QListWidget, QAbstractItemView
from PyQt5.QtCore import Qt, pyqtSignal

class DroppableList(QListWidget):
    files_dropped = pyqtSignal(list)

    def __init__(self, allowed_exts=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.allowed_exts = allowed_exts or []
        self.setDragDropMode(QAbstractItemView.InternalMove)
        self.setDefaultDropAction(Qt.MoveAction)
        self.setSelectionMode(QAbstractItemView.ExtendedSelection)

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.accept()
        else:
            super().dragEnterEvent(event)

    def dragMoveEvent(self, event):
        if event.mimeData().hasUrls():
            event.accept()
        else:
            super().dragMoveEvent(event)

    def dropEvent(self, event):
        if event.mimeData().hasUrls():
            paths = []
            for url in event.mimeData().urls():
                path = url.toLocalFile()
                if not self.allowed_exts or any(path.lower().endswith(ext) for ext in self.allowed_exts):
                    paths.append(path)
            if paths:
                self.files_dropped.emit(paths)
        else:
            super().dropEvent(event)
