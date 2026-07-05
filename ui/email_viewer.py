from PyQt6.QtWidgets import QTextEdit

class EmailViewer(QTextEdit):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setReadOnly(True)
        self.setPlaceholderText("Select an email to view content...")
        
    def set_email_content(self, subject, sender, body_html=None, body_text=None):
        content = f"<h2>{subject}</h2>"
        content += f"<p><b>From:</b> {sender}</p><hr>"
        
        if body_html:
            content += body_html
        elif body_text:
            content += f"<pre>{body_text}</pre>"
        else:
            content += "<i>No content</i>"
            
        self.setHtml(content)
