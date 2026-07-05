from sqlalchemy import Column, Integer, String, Text, ForeignKey, Boolean, DateTime
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()

class Account(Base):
    __tablename__ = 'accounts'

    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, nullable=False)
    # In a real app, store passwords securely (e.g., keyring). Storing plain for prototype.
    password = Column(String, nullable=False) 
    imap_server = Column(String, nullable=False)
    imap_port = Column(Integer, default=993)
    smtp_server = Column(String, nullable=False)
    smtp_port = Column(Integer, default=465)
    
    folders = relationship("Folder", back_populates="account", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Account(email='{self.email}')>"

class Folder(Base):
    __tablename__ = 'folders'

    id = Column(Integer, primary_key=True)
    account_id = Column(Integer, ForeignKey('accounts.id'), nullable=False)
    name = Column(String, nullable=False)
    parent_id = Column(Integer, ForeignKey('folders.id'), nullable=True)
    
    account = relationship("Account", back_populates="folders")
    emails = relationship("Email", back_populates="folder", cascade="all, delete-orphan")
    
    parent = relationship("Folder", remote_side=[id], back_populates="children")
    children = relationship("Folder", back_populates="parent", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Folder(name='{self.name}')>"

class Email(Base):
    __tablename__ = 'emails'

    id = Column(Integer, primary_key=True)
    folder_id = Column(Integer, ForeignKey('folders.id'), nullable=False)
    subject = Column(String)
    sender = Column(String)
    recipient = Column(String)
    date = Column(DateTime, default=datetime.utcnow)
    body_text = Column(Text)
    body_html = Column(Text)
    is_read = Column(Boolean, default=False)
    message_id = Column(String, unique=True) # UID from server
    
    folder = relationship("Folder", back_populates="emails")

    def __repr__(self):
        return f"<Email(subject='{self.subject}')>"
