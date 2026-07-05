from ui.main_window import MainWindow
from database.db_manager import DatabaseManager
from database.models import Account, Folder, Email
from core.imap_client import IMAPClient
from PyQt6.QtWidgets import QMessageBox

class Controller:
    def __init__(self):
        self.db_manager = DatabaseManager()
        self.window = MainWindow()
        
        self.connect_signals()
        self.load_initial_data()
        
    def show(self):
        self.window.show()

    def connect_signals(self):
        self.window.check_mail_action.triggered.connect(self.check_mail)
        self.window.new_mail_action.triggered.connect(self.new_mail)

    def load_initial_data(self):
        session = self.db_manager.get_session()
        
        # Create dummy data if empty
        if session.query(Account).count() == 0:
            dummy_acc = Account(
                email="user@example.com", 
                password="password", 
                imap_server="imap.example.com", 
                smtp_server="smtp.example.com"
            )
            session.add(dummy_acc)
            session.commit()
            
            inbox = Folder(name="Inbox", account_id=dummy_acc.id)
            sent = Folder(name="Sent", account_id=dummy_acc.id)
            session.add_all([inbox, sent])
            session.commit()
            
            # Add a dummy email
            email = Email(
                folder_id=inbox.id,
                subject="Welcome to eBox",
                sender="admin@ebox.local",
                recipient="user@example.com",
                body_text="This is a welcome message."
            )
            session.add(email)
            session.commit()

        accounts = session.query(Account).all()
        
        for account in accounts:
            acc_item = self.window.folder_tree.add_account(account.email)
            for folder in account.folders:
                self.window.folder_tree.add_folder(acc_item, folder.name)
        
        session.close()

    def check_mail(self):
        QMessageBox.information(self.window, "Check Mail", "Checking for new messages...")

    def new_mail(self):
        QMessageBox.information(self.window, "New Mail", "Compose new email window.")
