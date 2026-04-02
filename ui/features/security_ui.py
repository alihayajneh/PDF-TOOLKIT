from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFileDialog, QMessageBox, QLineEdit
import os
from core.pdf_utils import encrypt_pdf, decrypt_pdf

class SecurityUI(QWidget):
    def __init__(self):
        super().__init__()
        self.current_pdf = None
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        lbl = QLabel("PDF Security")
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
        
        # Password Input
        self.txt_pass = QLineEdit()
        self.txt_pass.setPlaceholderText("Enter password here...")
        self.txt_pass.setEchoMode(QLineEdit.Password)
        self.txt_pass.setStyleSheet("padding: 5px; background: #2A2D2E; color: white; border: 1px solid #555;")
        layout.addWidget(QLabel("Password:"))
        layout.addWidget(self.txt_pass)
        
        # Action Buttons
        btn_layout = QHBoxLayout()
        self.btn_encrypt = QPushButton("Encrypt (Add Password)")
        self.btn_encrypt.setStyleSheet("background-color: #D32F2F;")
        self.btn_encrypt.clicked.connect(lambda: self._process(True))
        
        self.btn_decrypt = QPushButton("Decrypt (Remove Password)")
        self.btn_decrypt.setStyleSheet("background-color: #388E3C;")
        self.btn_decrypt.clicked.connect(lambda: self._process(False))
        
        btn_layout.addWidget(self.btn_encrypt)
        btn_layout.addWidget(self.btn_decrypt)
        btn_layout.addStretch()
        
        layout.addLayout(btn_layout)
        layout.addStretch()

    def _load_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select PDF", "", "PDF Files (*.pdf)")
        if path:
            self.current_pdf = path
            self.lbl_file.setText(os.path.basename(path))

    def _process(self, encrypt=True):
        if not self.current_pdf:
            QMessageBox.warning(self, "Warning", "Please load a PDF file first.")
            return
        
        pwd = self.txt_pass.text()
        if not pwd:
            QMessageBox.warning(self, "Warning", "Please enter a password.")
            return

        save_path, _ = QFileDialog.getSaveFileName(self, "Save PDF", "", "PDF Files (*.pdf)")
        if save_path:
            try:
                if encrypt:
                    encrypt_pdf(self.current_pdf, save_path, pwd)
                    QMessageBox.information(self, "Success", "PDF Encrypted Successfully.")
                else:
                    decrypt_pdf(self.current_pdf, save_path, pwd)
                    QMessageBox.information(self, "Success", "PDF Decrypted Successfully.")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed: {str(e)}")
