from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QListWidget, QFileDialog, QMessageBox, QAbstractItemView, QListWidgetItem
from PyQt5.QtGui import QPixmap, QImage, QIcon
from PyQt5.QtCore import Qt, QSize
import os, fitz
from core.pdf_utils import rotate_pages

class RotateUI(QWidget):
    def __init__(self):
        super().__init__()
        self.current_pdf = None
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        lbl = QLabel("Rotate Pages")
        lbl.setObjectName("headerTitle")
        layout.addWidget(lbl)
        
        # File Loading
        top_layout = QHBoxLayout()
        self.btn_load = QPushButton("Load PDF")
        self.btn_load.clicked.connect(self._load_file)
        self.lbl_file = QLabel("No file loaded.")
        top_layout.addWidget(self.btn_load)
        top_layout.addWidget(self.lbl_file)
        top_layout.addStretch()
        layout.addLayout(top_layout)
        
        # Grid View
        self.page_list = QListWidget()
        self.page_list.setViewMode(QListWidget.IconMode)
        self.page_list.setIconSize(QSize(150, 200))
        self.page_list.setResizeMode(QListWidget.Adjust)
        self.page_list.setSelectionMode(QAbstractItemView.MultiSelection)
        self.page_list.setStyleSheet(
            "QListWidget { background-color: #2A2D2E; border: 1px solid #333; padding: 10px; }"
            "QListWidget::item:selected { background-color: #007ACC; border-radius: 4px; }"
        )
        layout.addWidget(self.page_list)
        
        # Action Buttons
        btn_layout = QHBoxLayout()
        self.btn_rot_left = QPushButton("Rotate Selected Left (-90)")
        self.btn_rot_left.clicked.connect(lambda: self._rotate(-90))
        
        self.btn_rot_right = QPushButton("Rotate Selected Right (+90)")
        self.btn_rot_right.clicked.connect(lambda: self._rotate(90))
        
        btn_layout.addWidget(self.btn_rot_left)
        btn_layout.addWidget(self.btn_rot_right)
        btn_layout.addStretch()
        layout.addLayout(btn_layout)

    def _load_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select PDF", "", "PDF Files (*.pdf)")
        if path:
            self.current_pdf = path
            self.lbl_file.setText(os.path.basename(path))
            self._render_pages()

    def _render_pages(self):
        self.page_list.clear()
        doc = fitz.open(self.current_pdf)
        for i in range(len(doc)):
            page = doc.load_page(i)
            pix = page.get_pixmap(matrix=fitz.Matrix(0.5, 0.5))
            fmt = QImage.Format_RGB888 if pix.alpha == 0 else QImage.Format_RGBA8888
            img = QImage(pix.samples, pix.width, pix.height, pix.stride, fmt)
            item = QListWidgetItem(QIcon(QPixmap.fromImage(img)), f"Page {i+1}")
            self.page_list.addItem(item)
        doc.close()

    def _rotate(self, angle):
        if not self.current_pdf: return QMessageBox.warning(self, "Warning", "Load a PDF first.")
        
        sel = self.page_list.selectedItems()
        if not sel: return QMessageBox.warning(self, "Warning", "Select pages to rotate.")
        
        pages_to_rotate = [self.page_list.row(item) for item in sel]
        
        save_path, _ = QFileDialog.getSaveFileName(self, "Save PDF", "", "PDF Files (*.pdf)")
        if save_path:
            try:
                rotate_pages(self.current_pdf, save_path, pages_to_rotate, angle)
                QMessageBox.information(self, "Success", "Rotated and saved successfully!")
                self.current_pdf = save_path
                self._render_pages() # Refresh with new file
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed: {str(e)}")
