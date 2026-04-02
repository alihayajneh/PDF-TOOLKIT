from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QHBoxLayout, QFrame)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class AboutUI(QWidget):
    def __init__(self):
        super().__init__()
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)
        layout.setAlignment(Qt.AlignTop)

        # ── App Icon / Logo text ──────────────────────────────────────────────
        logo = QLabel("📄")
        logo.setAlignment(Qt.AlignCenter)
        logo.setStyleSheet("font-size: 72px;")
        layout.addWidget(logo)

        # ── App Name ─────────────────────────────────────────────────────────
        app_name = QLabel("PDF Tool Kit")
        app_name.setAlignment(Qt.AlignCenter)
        app_name.setStyleSheet(
            "font-size: 32px; font-weight: bold; color: #FFFFFF; letter-spacing: 1px;"
        )
        layout.addWidget(app_name)

        version = QLabel("Version 1.0.0")
        version.setAlignment(Qt.AlignCenter)
        version.setStyleSheet("font-size: 13px; color: #888888;")
        layout.addWidget(version)

        # ── Divider ───────────────────────────────────────────────────────────
        layout.addWidget(self._divider())

        # ── Developer Card ────────────────────────────────────────────────────
        dev_card = QFrame()
        dev_card.setStyleSheet(
            "QFrame { background-color: #252526; border: 1px solid #3A3A3A; border-radius: 10px; }"
        )
        card_layout = QVBoxLayout(dev_card)
        card_layout.setContentsMargins(30, 24, 30, 24)
        card_layout.setSpacing(8)

        dev_label = QLabel("Developed by")
        dev_label.setAlignment(Qt.AlignCenter)
        dev_label.setStyleSheet("font-size: 13px; color: #888888;")
        card_layout.addWidget(dev_label)

        dev_name = QLabel("Dr. Ali Hayajneh")
        dev_name.setAlignment(Qt.AlignCenter)
        dev_name.setStyleSheet(
            "font-size: 22px; font-weight: bold; color: #007ACC;"
        )
        card_layout.addWidget(dev_name)

        layout.addWidget(dev_card)

        # ── Description ───────────────────────────────────────────────────────
        desc = QLabel(
            "A comprehensive, feature-driven PDF toolkit built with PyQt5.\n"
            "Merge, split, compress, watermark, rotate, encrypt, and extract\n"
            "content from your PDF documents with ease."
        )
        desc.setAlignment(Qt.AlignCenter)
        desc.setWordWrap(True)
        desc.setStyleSheet("font-size: 13px; color: #AAAAAA; line-height: 1.6;")
        layout.addWidget(desc)

        # ── Divider ───────────────────────────────────────────────────────────
        layout.addWidget(self._divider())

        # ── Features List ─────────────────────────────────────────────────────
        features_title = QLabel("Features")
        features_title.setAlignment(Qt.AlignCenter)
        features_title.setStyleSheet("font-size: 14px; font-weight: bold; color: #CCCCCC;")
        layout.addWidget(features_title)

        features = [
            ("📎", "Merge PDFs & Images"),
            ("✂️", "Split & Extract Pages"),
            ("🖼️", "Images to PDF"),
            ("🔒", "Encrypt / Decrypt PDFs"),
            ("🗜️", "Compress PDFs"),
            ("💧", "Watermark Documents"),
            ("🔄", "Rotate Pages"),
            ("📝", "Edit Metadata"),
            ("📦", "Extract Text & Images"),
            ("🖼️", "Export Pages to Images"),
        ]

        grid_layout = QHBoxLayout()
        col1 = QVBoxLayout()
        col2 = QVBoxLayout()
        for i, (icon, name) in enumerate(features):
            lbl = QLabel(f"{icon}  {name}")
            lbl.setStyleSheet("font-size: 12px; color: #AAAAAA; padding: 3px 0;")
            if i % 2 == 0:
                col1.addWidget(lbl)
            else:
                col2.addWidget(lbl)
        grid_layout.addLayout(col1)
        grid_layout.addLayout(col2)
        layout.addLayout(grid_layout)

        layout.addStretch()

        # ── Footer ────────────────────────────────────────────────────────────
        footer = QLabel("© 2025 Dr. Ali Hayajneh · All rights reserved")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("font-size: 11px; color: #555555;")
        layout.addWidget(footer)

    def _divider(self):
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("color: #333333; background-color: #333333;")
        line.setFixedHeight(1)
        return line
