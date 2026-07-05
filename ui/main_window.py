from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QSplitter, QToolBar
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction
from .folder_tree import FolderTree
from .email_list import EmailList
from .email_viewer import EmailViewer

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("eBox")
        self.resize(1024, 768)
        
        self.setup_ui()
        self.setup_toolbar()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QHBoxLayout(central_widget)
        
        # Splitter for 3-pane layout (Folders | Emails | Viewer)
        splitter = QSplitter(Qt.Orientation.Horizontal)
        
        # 1. Folder Tree
        self.folder_tree = FolderTree()
        splitter.addWidget(self.folder_tree)
        
        # 2. Email List
        self.email_list = EmailList()
        splitter.addWidget(self.email_list)
        
        # 3. Email Viewer
        self.email_viewer = EmailViewer()
        splitter.addWidget(self.email_viewer)
        
        # Set initial sizes
        splitter.setSizes([200, 300, 500])
        
        main_layout.addWidget(splitter)

    def setup_toolbar(self):
        toolbar = QToolBar("Main Toolbar")
        self.addToolBar(toolbar)
        
        self.new_mail_action = QAction("New Mail", self)
        self.new_mail_action.setStatusTip("Create a new email")
        toolbar.addAction(self.new_mail_action)
        
        self.check_mail_action = QAction("Check Mail", self)
        self.check_mail_action.setStatusTip("Check for new messages")
        toolbar.addAction(self.check_mail_action)
        
        self.settings_action = QAction("Settings", self)
        toolbar.addAction(self.settings_action)
