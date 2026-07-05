from PyQt6.QtWidgets import QTreeWidget, QTreeWidgetItem

class EmailList(QTreeWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setHeaderLabels(["Subject", "Sender", "Date"])
        self.setAlternatingRowColors(True)
        self.setRootIsDecorated(False) # Look like a list, not a tree
        
    def add_email(self, subject, sender, date):
        item = QTreeWidgetItem(self)
        item.setText(0, subject)
        item.setText(1, sender)
        item.setText(2, str(date))
        return item
