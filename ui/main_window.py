from PyQt5.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QListWidget, QStackedWidget, QVBoxLayout, QLabel
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PDF Tool Kit")
        self.resize(1000, 600)
        
        self._init_ui()
        
    def _init_ui(self):
        # Main Layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Sidebar
        self.sidebar = QListWidget()
        self.sidebar.setObjectName("sidebar")
        self.sidebar.setFixedWidth(200)
        self.sidebar.setFocusPolicy(Qt.NoFocus)
        main_layout.addWidget(self.sidebar)
        
        # Content Area
        self.stacked_widget = QStackedWidget()
        main_layout.addWidget(self.stacked_widget)
        
        # Populate Sidebar and Content
        from ui.features.merge_ui import MergeUI
        from ui.features.split_ui import SplitUI
        from ui.features.img2pdf_ui import Img2PdfUI
        from ui.features.security_ui import SecurityUI
        from ui.features.pdf2img_ui import Pdf2ImgUI
        from ui.features.extract_ui import ExtractUI
        from ui.features.compress_ui import CompressUI
        from ui.features.watermark_ui import WatermarkUI
        from ui.features.rotate_ui import RotateUI
        from ui.features.metadata_ui import MetadataUI
        from ui.features.about_ui import AboutUI
        
        self._add_feature("Merge PDFs", MergeUI())
        self._add_feature("Split PDFs", SplitUI())
        self._add_feature("Images to PDF", Img2PdfUI())
        self._add_feature("Security", SecurityUI())
        self._add_feature("PDF to Images", Pdf2ImgUI())
        self._add_feature("Extract Resources", ExtractUI())
        self._add_feature("Compress PDF", CompressUI())
        self._add_feature("Watermark", WatermarkUI())
        self._add_feature("Rotate Pages", RotateUI())
        self._add_feature("Metadata Info", MetadataUI())
        self._add_separator()
        self._add_feature("ℹ️  About", AboutUI())
        
        # Connect Sidebar to Stacked Widget
        self.sidebar.currentRowChanged.connect(self.stacked_widget.setCurrentIndex)
        self.sidebar.setCurrentRow(0)
        
    def _add_feature(self, name, widget):
        self.sidebar.addItem(name)
        self.stacked_widget.addWidget(widget)

    def _add_separator(self):
        from PyQt5.QtWidgets import QListWidgetItem
        from PyQt5.QtCore import Qt
        from PyQt5.QtGui import QColor
        item = QListWidgetItem()
        item.setFlags(Qt.NoItemFlags)  # non-selectable
        item.setForeground(QColor("#444444"))
        item.setSizeHint(__import__('PyQt5.QtCore', fromlist=['QSize']).QSize(0, 1))
        self.sidebar.addItem(item)
        # Add a matching blank placeholder so stacked widget indices stay aligned
        from PyQt5.QtWidgets import QWidget
        self.stacked_widget.addWidget(QWidget())
        
    def _create_placeholder(self, text):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        label = QLabel(text)
        label.setObjectName("headerTitle")
        label.setAlignment(Qt.AlignCenter)
        layout.addWidget(label)
        return widget
