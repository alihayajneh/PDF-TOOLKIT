from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFileDialog, QMessageBox
import os
from core.pdf_utils import compress_pdf

class CompressUI(QWidget):
    def __init__(self):
        super().__init__()
        self.current_pdf = None
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        lbl = QLabel("Compress PDF")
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
        
        self.lbl_size = QLabel("Original Size: --")
        layout.addWidget(self.lbl_size)
        
        # Action Buttons
        self.btn_compress = QPushButton("Compress & Save")
        self.btn_compress.setStyleSheet("background-color: #28A745;")
        self.btn_compress.clicked.connect(self._compress)
        layout.addWidget(self.btn_compress)
        layout.addStretch()

    def _load_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select PDF", "", "PDF Files (*.pdf)")
        if path:
            self.current_pdf = path
            size = os.path.getsize(path) / (1024*1024)
            self.lbl_file.setText(os.path.basename(path))
            self.lbl_size.setText(f"Original Size: {size:.2f} MB")

    def _compress(self):
        if not self.current_pdf: return QMessageBox.warning(self, "Warning", "Load a PDF first.")
        save_path, _ = QFileDialog.getSaveFileName(self, "Save PDF", "", "PDF Files (*.pdf)")
        if save_path:
            try:
                compress_pdf(self.current_pdf, save_path)
                new_size = os.path.getsize(save_path) / (1024*1024)
                QMessageBox.information(self, "Success", f"Compressed Successfully!\nNew Size: {new_size:.2f} MB")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed: {str(e)}")
