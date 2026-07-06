# import smtplib
# import ssl
# import time
# import logging
# from datetime import datetime
# from email.message import EmailMessage
# from pathlib import Path
# # import mimetypes

# # ==========================================================
# # CONFIG
# # ==========================================================

# SENDER_EMAIL = "kushmundra@kgpian.iitkgp.ac.in"
# APP_PASSWORD = "npkf zjyp yeod fyih"      # <-- Add your App Password here

# RECIPIENTS = [
#     "strawhatluffy0802@gmail.com",
#     "priyank.mundra02@gmail.com",
#     "priyankmundra61@gmail.com",
#     "alllifephotos17@gmail.com",
# ]

# SMTP_SERVER = "smtp.gmail.com"
# SMTP_PORT = 587

# # ==========================================================
# # LOGGING
# # ==========================================================

# logging.basicConfig(
#     filename="mail_automation.log",
#     level=logging.INFO,
#     format="%(asctime)s | %(levelname)s | %(message)s"
# )

# # ==========================================================
# # EMAIL SENDER
# # ==========================================================

# def send_email(
#         subject,
#         plain_text,
#         html_text=None,
#         recipients=None,
#         attachment_path=None,
#         retries=3
# ):
#     if recipients is None:
#         recipients = RECIPIENTS

#     message = EmailMessage()

#     message["Subject"] = subject
#     message["From"] = SENDER_EMAIL
#     message["To"] = ", ".join(recipients)

#     message.set_content(plain_text)

#     if html_text:
#         message.add_alternative(html_text, subtype="html")

#     # # Attachment
#     # if attachment_path:
#     #     attachment_path = Path(attachment_path)

#     #     if attachment_path.exists():

#     #         mime_type, _ = mimetypes.guess_type(str(attachment_path))

#     #         if mime_type is None:
#     #             mime_type = "application/octet-stream"

#     #         maintype, subtype = mime_type.split("/")

#     #         with open(attachment_path, "rb") as f:
#     #             message.add_attachment(
#     #                 f.read(),
#     #                 maintype=maintype,
#     #                 subtype=subtype,
#     #                 filename=attachment_path.name
#     #             )

#     for attempt in range(retries):

#         try:

#             context = ssl.create_default_context()

#             with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as smtp:

#                 smtp.starttls(context=context)

#                 smtp.login(SENDER_EMAIL, APP_PASSWORD)

#                 smtp.send_message(message)

#             print("✅ Email Sent Successfully!")
#             logging.info("Email sent successfully.")
#             return True

#         except Exception as e:

#             print(f"Attempt {attempt+1} Failed:", e)
#             logging.error(e)

#             time.sleep(5)

#     print("❌ Failed after retries.")
#     return False

# # ==========================================================
# # SCHEDULER
# # ==========================================================

# def schedule_email(
#         send_datetime,
#         subject,
#         plain_text,
#         html_text=None,
#         recipients=None,
#         attachment_path=None
# ):

#     if isinstance(send_datetime, str):
#         send_datetime = datetime.strptime(
#             send_datetime,
#             "%Y-%m-%d %H:%M"
#         )

#     print(f"Scheduled for : {send_datetime}")

#     while True:

#         now = datetime.now()

#         if now >= send_datetime:
#             send_email(
#                 subject,
#                 plain_text,
#                 html_text,
#                 recipients,
#                 attachment_path
#             )
#             break

#         remaining = send_datetime - now

#         print(
#             f"\rWaiting... {remaining}",
#             end=""
#         )

#         time.sleep(1)

# # ==========================================================
# # TEST MAIL CONTENT
# # ==========================================================

# SUBJECT = "Testing Python Mail Automation 🚀"

# PLAIN_TEXT = """
# Hello,

# This is a test email sent using Python.

# Features Tested:
# ✔ Gmail SMTP
# ✔ Multiple Recipients
# ✔ TLS Encryption
# ✔ HTML Email
# ✔ Scheduling Support

# If you received this email, the automation is working correctly.

# Regards,
# Priyank
# """

# HTML_TEXT = """
# <html>
# <body style="font-family:Arial">

# <h2>🚀 Python Mail Automation</h2>

# <p>Hello,</p>

# <p>This is a <b>test email</b> sent using Python.</p>

# <p><b>Features Tested</b></p>

# <ul>
# <li>✅ Gmail SMTP</li>
# <li>✅ Multiple Recipients</li>
# <li>✅ HTML Email</li>
# <li>✅ Scheduling</li>
# <li>✅ Attachments</li>
# <li>✅ TLS Encryption</li>
# </ul>

# <p style="color:green;">
# If you received this email,
# everything is working correctly.
# </p>

# <br>

# Regards,<br>
# <b>Priyank Mundra</b>

# </body>
# </html>
# """

# # ==========================================================
# # MAIN
# # ==========================================================

# if __name__ == "__main__":

#     # -------- OPTION 1 : SEND NOW --------

#     send_email(
#         subject=SUBJECT,
#         plain_text=PLAIN_TEXT,
#         html_text=HTML_TEXT,
#         attachment_path=None
#     )

#     # -------- OPTION 2 : SCHEDULE --------
#     # Uncomment to test scheduling.
#     # Comment out the send_email() call above first.
#     #
#     # schedule_email(
#     #     "2026-07-04 18:30",
#     #     SUBJECT,
#     #     PLAIN_TEXT,
#     #     HTML_TEXT,
#     #     attachment_path=None
#     # )


from mail_sender import MailSender

sender = MailSender(
    sender_email="kushmundra@kgpian.iitkgp.ac.in",
    app_password = "npkf zjyp yeod fyih"  
)

success, error = sender.send_email(
    recipient="priyankmundra61@gmail.com",
    subject="MailSender Test",
    plain_text="Hello Priyank!\n\nThis email is sent using the MailSender class."
)

print(success)
print(error)