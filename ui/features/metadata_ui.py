from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFileDialog, QMessageBox, QFormLayout, QLineEdit
import os
from core.pdf_utils import read_metadata, write_metadata

class MetadataUI(QWidget):
    def __init__(self):
        super().__init__()
        self.current_pdf = None
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        lbl = QLabel("Metadata Editor")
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
        
        # Form Layout
        form = QFormLayout()
        self.fields = {}
        for prop in ["title", "author", "subject", "keywords", "creator"]:
            self.fields[prop] = QLineEdit()
            self.fields[prop].setStyleSheet("padding: 5px; background: #2A2D2E; color: white; border: 1px solid #555;")
            form.addRow(QLabel(prop.capitalize() + ":"), self.fields[prop])
        
        layout.addLayout(form)
        
        # Action Buttons
        self.btn_save = QPushButton("Save Metadata")
        self.btn_save.setStyleSheet("background-color: #007ACC;")
        self.btn_save.clicked.connect(self._save)
        layout.addWidget(self.btn_save)
        layout.addStretch()

    def _load_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select PDF", "", "PDF Files (*.pdf)")
        if path:
            self.current_pdf = path
            self.lbl_file.setText(os.path.basename(path))
            try:
                meta = read_metadata(path)
                for k, v in self.fields.items():
                    v.setText(meta.get(k, ""))
            except Exception as e:
                QMessageBox.warning(self, "Warning", f"Could not read metadata: {str(e)}")

    def _save(self):
        if not self.current_pdf: return QMessageBox.warning(self, "Warning", "Load a PDF first.")
        
        new_meta = {k: v.text() for k, v in self.fields.items()}
        
        save_path, _ = QFileDialog.getSaveFileName(self, "Save PDF", "", "PDF Files (*.pdf)")
        if save_path:
            try:
                write_metadata(self.current_pdf, save_path, new_meta)
                QMessageBox.information(self, "Success", "Metadata updated successfully!")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed: {str(e)}")
