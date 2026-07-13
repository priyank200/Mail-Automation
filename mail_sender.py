"""
mail_sender.py

Handles:
- Gmail SMTP
- Individual email sending
- HTML & Plain Text
- Attachments
- Retry mechanism
- Logging

Author: Priyank
"""

import logging
import mimetypes
import random
import smtplib
import ssl
import time
from email.message import EmailMessage
from pathlib import Path

from config import (
    SMTP_PORT,
    SMTP_SERVER,
    MAX_RETRY,
    SENDER_NAME,
)

# ============================================================
# Logger
# ============================================================

logger = logging.getLogger(__name__)

if not logger.handlers:
    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler = logging.FileHandler("logs/app.log")

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)


# ============================================================
# Mail Sender Class
# ============================================================

class MailSender:

    def __init__(self, sender_email: str, email_password: str):

        self.sender_email = sender_email
        self.email_password = email_password
        self.smtp = None

    
    # -------------------------------------------------------

    def connect(self):

        context = ssl.create_default_context()

        if SMTP_PORT == 465:

            self.smtp = smtplib.SMTP_SSL(
                SMTP_SERVER,
                SMTP_PORT,
                timeout=30,
            )

        else:

            self.smtp = smtplib.SMTP(
                SMTP_SERVER,
                SMTP_PORT,
                timeout=30,
            )

            self.smtp.ehlo()

            self.smtp.starttls(context=context)

            self.smtp.ehlo()

        self.smtp.login(
            self.sender_email,
            self.email_password,
        )

    # -------------------------------------------------------
    def disconnect(self):

        if self.smtp:

            try:

                self.smtp.quit()

            except:

                pass

            self.smtp = None

    # --------------------------------------------------------

    def _build_message(
        self,
        recipient,
        subject,
        plain_text,
        html_text=None,
        attachment_path=None,
        attachment_name=None
    ):

        msg = EmailMessage()

        # msg["From"] = self.sender_email
        msg["From"] = f"{SENDER_NAME} <{self.sender_email}>"
        msg["To"] = recipient
        msg["Subject"] = subject

        msg.set_content(plain_text)

        if html_text:
            msg.add_alternative(html_text, subtype="html")

        # ----------------------------
        # Attachment
        # ----------------------------

        if attachment_path:

            attachment = Path(attachment_path)

            if attachment.exists():

                mime_type, _ = mimetypes.guess_type(
                    str(attachment)
                )

                if mime_type is None:
                    mime_type = "application/octet-stream"

                maintype, subtype = mime_type.split("/")

                with open(attachment, "rb") as f:

                    msg.add_attachment(
                        f.read(),
                        maintype=maintype,
                        subtype=subtype,
                        filename=attachment_name or attachment.name,
                    )

        return msg

    # --------------------------------------------------------

    def send_email(
        self,
        recipient,
        subject,
        plain_text,
        html_text=None,
        attachment_path=None,
        attachment_name=None
    ):

        message = self._build_message(
            recipient,
            subject,
            plain_text,
            html_text,
            attachment_path,
            attachment_name
        )

        last_error = ""

        for attempt in range(MAX_RETRY):

            try:
                self.smtp.send_message(message)
                logger.info(f"SUCCESS -> {recipient}")
                return True, ""    
            
            except Exception as e:
                last_error = str(e)
                logger.error(
                    f"FAILED ({attempt + 1}) -> {recipient} -> {last_error}"
                )
                #random time delay between retries to avoid being flagged as spam
                time.sleep(random.uniform(1, 3))  

        return False, last_error
      