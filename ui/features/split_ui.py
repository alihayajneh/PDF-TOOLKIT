import os
import fitz  # PyMuPDF
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QListWidget, QFileDialog, QMessageBox, QAbstractItemView, QListWidgetItem, QMenu)
from PyQt5.QtGui import QPixmap, QImage, QIcon
from PyQt5.QtCore import Qt, QSize
from core.pdf_utils import split_pdf

class SplitUI(QWidget):
    def __init__(self):
        super().__init__()
        self.current_pdf_path = None
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        header = QLabel("Split PDF")
        header.setObjectName("headerTitle")
        layout.addWidget(header)
        
        # Load File section
        top_layout = QHBoxLayout()
        self.btn_load = QPushButton("Load PDF")
        self.btn_load.clicked.connect(self._load_pdf)
        
        self.lbl_file = QLabel("No file loaded.")
        top_layout.addWidget(self.btn_load)
        top_layout.addWidget(self.lbl_file)
        top_layout.addStretch()
        layout.addLayout(top_layout)
        
        # Grid View for Pages
        self.page_list = QListWidget()
        self.page_list.setViewMode(QListWidget.IconMode)
        self.page_list.setIconSize(QSize(150, 200))
        self.page_list.setResizeMode(QListWidget.Adjust)
        self.page_list.setSelectionMode(QAbstractItemView.MultiSelection)
        self.page_list.setSpacing(10)
        self.page_list.setStyleSheet(
            "QListWidget { background-color: #2A2D2E; border: 1px solid #333; border-radius: 4px; padding: 10px; }"
            "QListWidget::item { padding: 5px; }"
            "QListWidget::item:selected { background-color: #007ACC; border-radius: 4px; border: 2px solid #55AAFF; }"
        )
        self.page_list.setContextMenuPolicy(Qt.CustomContextMenu)
        self.page_list.customContextMenuRequested.connect(self._show_context_menu)
        layout.addWidget(self.page_list)
        
        # Bottom Buttons
        btn_layout = QHBoxLayout()
        self.btn_select_all = QPushButton("Select All")
        self.btn_select_all.clicked.connect(self.page_list.selectAll)
        self.btn_clear_sel = QPushButton("Clear Selection")
        self.btn_clear_sel.clicked.connect(self.page_list.clearSelection)
        
        self.btn_extract = QPushButton("Extract Selected Pages")
        self.btn_extract.setStyleSheet("background-color: #28A745;")
        self.btn_extract.clicked.connect(self._extract_pages)
        
        btn_layout.addWidget(self.btn_select_all)
        btn_layout.addWidget(self.btn_clear_sel)
        btn_layout.addStretch()
        btn_layout.addWidget(self.btn_extract)
        layout.addLayout(btn_layout)

    def _load_pdf(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Select PDF to Split", "", "PDF Files (*.pdf)")
        if file_path:
            self.current_pdf_path = file_path
            self.lbl_file.setText(os.path.basename(file_path))
            self._render_pages()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_A and event.modifiers() == Qt.ControlModifier:
            if self.page_list.hasFocus():
                self.page_list.selectAll()
        else:
            super().keyPressEvent(event)

    def _show_context_menu(self, position):
        menu = QMenu()
        menu.setStyleSheet("QMenu { background-color: #2A2D2E; color: white; border: 1px solid #333; } "
                           "QMenu::item { padding: 5px 20px; } "
                           "QMenu::item:selected { background-color: #007ACC; }")
        
        select_all_action = menu.addAction("Select All")
        clear_action = menu.addAction("Clear Selection")
        
        action = menu.exec_(self.page_list.mapToGlobal(position))
        if action == select_all_action:
            self.page_list.selectAll()
        elif action == clear_action:
            self.page_list.clearSelection()
            
    def _render_pages(self):
        self.page_list.clear()
        try:
            doc = fitz.open(self.current_pdf_path)
            for i in range(len(doc)):
                page = doc.load_page(i)
                # Render to image using FitZ (PyMuPDF)
                pix = page.get_pixmap(matrix=fitz.Matrix(0.5, 0.5))  # Lower resolution for thumbnail
                fmt = QImage.Format_RGB888 if pix.alpha == 0 else QImage.Format_RGBA8888
                img = QImage(pix.samples, pix.width, pix.height, pix.stride, fmt)
                
                # Add to ListWidget
                pixmap = QPixmap.fromImage(img)
                icon = QIcon(pixmap)
                
                item = QListWidgetItem(icon, f"Page {i+1}")
                self.page_list.addItem(item)
            doc.close()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Could not load PDF: {str(e)}")

    def _extract_pages(self):
        if not self.current_pdf_path:
            QMessageBox.warning(self, "Warning", "Please load a PDF first.")
            return
            
        selected_items = self.page_list.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Warning", "Please select at least one page to extract.")
            return
            
        # Get 0-indexed page numbers based on the list row
        pages_to_extract = [self.page_list.row(item) for item in selected_items]
        pages_to_extract.sort()
        
        save_path, _ = QFileDialog.getSaveFileName(self, "Save Extracted Pages", "", "PDF Files (*.pdf)")
        if save_path:
            try:
                split_pdf(self.current_pdf_path, save_path, pages_to_extract)
                QMessageBox.information(self, "Success", f"Extracted {len(pages_to_extract)} pages successfully!")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to extract pages: {str(e)}")
