import imaplib
import email
from email.header import decode_header

class IMAPClient:
    def __init__(self, server, port=993, username=None, password=None):
        self.server = server
        self.port = port
        self.username = username
        self.password = password
        self.connection = None

    def connect(self):
        try:
            self.connection = imaplib.IMAP4_SSL(self.server, self.port)
            if self.username and self.password:
                self.connection.login(self.username, self.password)
            return True
        except Exception as e:
            print(f"Connection failed: {e}")
            return False

    def list_folders(self):
        if not self.connection:
            return []
        try:
            status, folders = self.connection.list()
            if status == 'OK':
                # Parse folder names (simplified)
                folder_list = []
                for folder in folders:
                    name = folder.decode().split(' "|" ')[-1].strip('"')
                    folder_list.append(name)
                return folder_list
        except Exception as e:
            print(f"Failed to list folders: {e}")
        return []

    def select_folder(self, folder_name="INBOX"):
        if not self.connection:
            return False
        try:
            status, _ = self.connection.select(folder_name)
            return status == 'OK'
        except Exception as e:
            print(f"Failed to select folder: {e}")
            return False

    def fetch_emails(self, limit=10):
        if not self.connection:
            return []
        try:
            status, messages = self.connection.search(None, 'ALL')
            if status != 'OK':
                return []
            
            email_ids = messages[0].split()
            # Get latest emails
            latest_email_ids = email_ids[-limit:]
            
            emails = []
            for e_id in reversed(latest_email_ids):
                _, msg_data = self.connection.fetch(e_id, '(RFC822)')
                for response_part in msg_data:
                    if isinstance(response_part, tuple):
                        msg = email.message_from_bytes(response_part[1])
                        subject, encoding = decode_header(msg["Subject"])[0]
                        if isinstance(subject, bytes):
                            subject = subject.decode(encoding if encoding else "utf-8")
                        emails.append({"id": e_id, "subject": subject, "from": msg.get("From")})
            return emails
        except Exception as e:
            print(f"Failed to fetch emails: {e}")
            return []

    def disconnect(self):
        if self.connection:
            try:
                self.connection.logout()
            except:
                pass
