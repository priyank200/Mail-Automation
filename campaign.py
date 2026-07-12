import random
import time
from datetime import datetime
import pandas as pd

from config import (
    EMAIL_PASSWORD ,
    SENDER_EMAIL,
    UPDATED_CONTACTS,
    CAMPAIGN_LOG,
    DEFAULT_MIN_DELAY,
    DEFAULT_MAX_DELAY,
)
from mail_sender import MailSender
from template_engine import TemplateEngine


class CampaignManager:

    def __init__(
        self,
        contacts_path,
        templates_path,
        attachment_path=None,
        attachment_name=None,
        min_delay=DEFAULT_MIN_DELAY,
        max_delay=DEFAULT_MAX_DELAY,
        test_mode=False,
        test_count=5,
    ):

        self.sender = MailSender(
                SENDER_EMAIL,
                EMAIL_PASSWORD ,
            )

        self.template_engine = TemplateEngine(
            templates_path
        )

        self.contacts_path = contacts_path

        self.df = pd.read_excel(contacts_path)
        
        self.attachment_path = attachment_path
        self.attachment_name = attachment_name

        self.min_delay = min_delay
        self.max_delay = max_delay

        self.test_mode = test_mode
        self.test_count = test_count

        self._prepare_dataframe()
        self.pending_contacts = self.get_pending_contacts()

        self.template_assignment = (
            self.template_engine.generate_balanced_assignment(
                len(self.pending_contacts)
            )
        )

    # ---------------------------------------------------------

    def _prepare_dataframe(self):

        required_columns = [
            "Status",
            "Template ID",
            "Subject",
            "Sent Time",
            "Error",
        ]

        for col in required_columns:

            if col not in self.df.columns:
                self.df[col] = ""

            self.df[col] = self.df[col].fillna("").astype(str)
    # ---------------------------------------------------------

    def get_pending_contacts(self):

        pending = self.df[
            self.df["Status"] != "Sent"
        ].copy()

        if self.test_mode:
            pending = pending.head(self.test_count)

        return pending

    # ---------------------------------------------------------

    def get_template_assignment(self):
        return self.template_assignment

    # ---------------------------------------------------------

    def preview(self, count=5):

        pending = self.pending_contacts
        assignments = self.template_assignment

        previews = []

        count = min(count, len(pending))

        for i in range(count):

            row = pending.iloc[i]

            template_id = assignments[i]

            subject, plain_text, html_text = (
                    self.template_engine.generate_email(
                        template_id,
                        row,
                    )
            )
            name_parts = []

            for col in ["First Name", "Middle Name", "Last Name"]:
                value = row.get(col, "")
                if not pd.isnull(value) and str(value).strip() != "":
                    name_parts.append(str(value).strip())

            name = " ".join(name_parts)

            previews.append(
                {
                    "name": name,
                    "email": row["Email"],
                    "template_id": template_id,
                   "subject": subject,
                    "plain_text": plain_text,
                    "html": html_text,
                }
            )

        return previews

    # ---------------------------------------------------------

    def run(self, progress_callback=None):

        pending = self.pending_contacts
        assignments = self.template_assignment

        total = len(pending)

        sent = 0

        failed = 0

        self.sender.connect() # To Connect to the SMTP server before sending emails
        try:
            for i, (index, row) in enumerate(
                pending.iterrows()
            ):

                template_id = assignments[i]

                subject, plain_text, html_text = (
                    self.template_engine.generate_email(
                        template_id,
                        row,
                    )
            )

                success, error = self.sender.send_email(
                        recipient=row["Email"],
                        subject=subject,
                        plain_text=plain_text,
                        html_text=html_text,
                        attachment_path=self.attachment_path,
                        attachment_name=self.attachment_name
                    )

                if success:

                    self.df.loc[index, "Status"] = "Sent"

                    self.df.loc[
                        index,
                        "Template ID",
                    ] = str(template_id)

                    self.df.loc[
                        index,
                        "Subject",
                    ] = subject

                    self.df.loc[
                        index,
                        "Sent Time",
                    ] = datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )

                    self.df.loc[index, "Error"] = ""

                    sent += 1

                else:

                    self.df.loc[
                        index,
                        "Status",
                    ] = "Failed"

                    self.df.loc[
                        index,
                        "Error",
                    ] = error

                    failed += 1

                # -------------------------
                # Save after every email
                # -------------------------

                if (i + 1) % 10 == 0:
                    self.df.to_excel(UPDATED_CONTACTS, index=False)

                # -------------------------
                # Campaign Log
                # -------------------------

                log = pd.DataFrame(
                    [
                        {
                            "Time": datetime.now(),
                            "Email": row["Email"],
                            "Template ID": template_id,
                            "Subject": subject,
                            "Status": (
                                "Sent"
                                if success
                                else "Failed"
                            ),
                            "Error": error,
                        }
                    ]
                )

                if CAMPAIGN_LOG.exists():

                    log.to_csv(
                        CAMPAIGN_LOG,
                        mode="a",
                        header=False,
                        index=False,
                    )

                else:

                    log.to_csv(
                        CAMPAIGN_LOG,
                        index=False,
                    )

                if progress_callback:

                    progress_callback(
                        current=i + 1,
                        total=total,
                        sent=sent,
                        failed=failed,
                        email=row["Email"],
                    )

                if i != total - 1:

                    wait = random.randint(
                        self.min_delay,
                        self.max_delay,
                    )

                    time.sleep(wait)
                    
            self.df.to_excel(UPDATED_CONTACTS, index=False)
       
        finally:
            self.sender.disconnect()
        return sent, failed