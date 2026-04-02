import os
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QFileDialog, QMessageBox, QAbstractItemView, QMenu)
from PyQt5.QtCore import Qt
from core.pdf_utils import images_to_pdf
from ui.components.droppable_list import DroppableList

class Img2PdfUI(QWidget):
    def __init__(self):
        super().__init__()
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header = QLabel("Images to PDF")
        header.setObjectName("headerTitle")
        layout.addWidget(header)
        
        # Instructions
        instruction = QLabel("Drag and drop images (PNG, JPG, etc.) below. Reorder them by dragging to set the PDF page sequence.")
        instruction.setWordWrap(True)
        layout.addWidget(instruction)
        
        # List Widget for files
        self.file_list = DroppableList(['.png', '.jpg', '.jpeg', '.bmp', '.gif', '.tiff'])
        self.file_list.files_dropped.connect(self._add_files_from_drop)
        self.file_list.setStyleSheet(
            "QListWidget { background-color: #2A2D2E; border: 1px solid #333; border-radius: 4px; padding: 5px; }"
            "QListWidget::item { padding: 8px; border-bottom: 1px solid #333; }"
            "QListWidget::item:selected { background-color: #007ACC; }"
        )
        self.file_list.setContextMenuPolicy(Qt.CustomContextMenu)
        self.file_list.customContextMenuRequested.connect(self._show_context_menu)
        layout.addWidget(self.file_list)
        
        # Buttons Setup
        btn_layout = QHBoxLayout()
        
        self.btn_add = QPushButton("Add Images")
        self.btn_add.clicked.connect(self._add_files)
        
        self.btn_remove = QPushButton("Remove Selected")
        self.btn_remove.clicked.connect(self._remove_files)
        
        self.btn_clear = QPushButton("Clear All")
        self.btn_clear.clicked.connect(self.file_list.clear)
        
        self.btn_convert = QPushButton("Convert to PDF")
        self.btn_convert.setStyleSheet("background-color: #28A745;")
        self.btn_convert.clicked.connect(self._convert_files)
        
        btn_layout.addWidget(self.btn_add)
        btn_layout.addWidget(self.btn_remove)
        btn_layout.addWidget(self.btn_clear)
        btn_layout.addStretch()
        btn_layout.addWidget(self.btn_convert)
        
        layout.addLayout(btn_layout)

    def _add_files_from_drop(self, paths):
        for path in paths:
            self._add_to_list(path)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Delete or event.key() == Qt.Key_Backspace:
            if self.file_list.hasFocus():
                self._remove_files()
        elif event.key() == Qt.Key_A and event.modifiers() == Qt.ControlModifier:
            if self.file_list.hasFocus():
                self.file_list.selectAll()
        else:
            super().keyPressEvent(event)

    def _show_context_menu(self, position):
        menu = QMenu()
        menu.setStyleSheet("QMenu { background-color: #2A2D2E; color: white; border: 1px solid #333; } "
                           "QMenu::item { padding: 5px 20px; } "
                           "QMenu::item:selected { background-color: #007ACC; }")
        
        remove_action = menu.addAction("Remove Selected")
        clear_action = menu.addAction("Clear All")
        
        action = menu.exec_(self.file_list.mapToGlobal(position))
        if action == remove_action:
            self._remove_files()
        elif action == clear_action:
            self.file_list.clear()

    def _add_to_list(self, path):
        # Prevent duplicates
        for i in range(self.file_list.count()):
            if self.file_list.item(i).text() == path:
                return
        self.file_list.addItem(path)

    def _add_files(self):
        files, _ = QFileDialog.getOpenFileNames(self, "Select Images", "", "Image Files (*.png *.jpg *.jpeg *.bmp *.gif *.tiff)")
        for f in files:
            self._add_to_list(f)
            
    def _remove_files(self):
        for item in self.file_list.selectedItems():
            self.file_list.takeItem(self.file_list.row(item))

    def _convert_files(self):
        count = self.file_list.count()
        if count == 0:
            QMessageBox.warning(self, "Convert", "Please add at least one image file.")
            return
            
        file_paths = [self.file_list.item(i).text() for i in range(count)]
        
        save_path, _ = QFileDialog.getSaveFileName(self, "Save PDF", "", "PDF Files (*.pdf)")
        if save_path:
            try:
                images_to_pdf(file_paths, save_path)
                QMessageBox.information(self, "Success", f"Successfully converted {count} images to:\n{save_path}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to convert images.\nError: {str(e)}")
