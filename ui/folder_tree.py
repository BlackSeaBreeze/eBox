from PyQt6.QtWidgets import QTreeWidget, QTreeWidgetItem

class FolderTree(QTreeWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setHeaderLabel("Folders")
        self.setColumnCount(1)
        
    def add_account(self, account_name):
        item = QTreeWidgetItem(self)
        item.setText(0, account_name)
        item.setExpanded(True)
        return item
        
    def add_folder(self, parent_item, folder_name):
        item = QTreeWidgetItem(parent_item)
        item.setText(0, folder_name)
        return item
