import json
import random
from pathlib import Path
from config import DATA_DIR


class TemplateEngine:

    def __init__(self, json_path):

        self.json_path = Path(json_path)

        with open(self.json_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.templates = data["templates"]
        self.html_cache = {}

    # --------------------------------------------------------

    def generate_balanced_assignment(self, total_contacts):
        """
        Returns a shuffled list of template indices.

        Example:
        12 contacts
        5 templates

        returns

        [2,4,1,5,3,2,1,4,5,3,1,2]
        """

        ids = [template["id"] for template in self.templates]

        assignment = []

        while len(assignment) < total_contacts:
            assignment.extend(ids)

        assignment = assignment[:total_contacts]

        random.shuffle(assignment)

        return assignment

    # --------------------------------------------------------

    def get_template_by_id(self, template_id):

        for template in self.templates:

            if template["id"] == template_id:
                return template

        raise ValueError(f"Template {template_id} not found")

    # --------------------------------------------------------

    @staticmethod
    def replace_placeholders(text, row):

        import pandas as pd

        first = "" if pd.isna(row.get("First Name")) else str(row.get("First Name")).strip()
        middle = "" if pd.isna(row.get("Middle Name")) else str(row.get("Middle Name")).strip()
        last = "" if pd.isna(row.get("Last Name")) else str(row.get("Last Name")).strip()

        full_name = " ".join(
        x for x in [first, middle, last] if x
    )   

        replacements = {
            "{{first_name}}": first,
            "{{middle_name}}": middle,
            "{{last_name}}": last,
            "{{full_name}}": full_name,
            "{{email}}": str(row.get("Email", "")),
        }

        for key, value in replacements.items():
            text = text.replace(key, value)

        return text

    # --------------------------------------------------------

    def generate_email(self, template_id, row):

        template = self.get_template_by_id(template_id)

        subject = self.replace_placeholders(
            template["subject"],
            row,
        )

        # -------------------------------------
        # Plain Text Fallback
        # -------------------------------------

        plain_text = f"""
    Hello {'' if row.get('First Name') is None else str(row.get('First Name')).strip()},

    This email contains an HTML version.

    If you're reading this, your email client doesn't support HTML emails.

    Regards,
    Priyank
    """.strip()

        # -------------------------------------
        # HTML Template
        # -------------------------------------

        html_folder = DATA_DIR / "HTML_templates"

        html_file = html_folder / template["html_file"]

        if html_file not in self.html_cache:
            with open(html_file, "r", encoding="utf-8") as f:
                html_text = f.read()

            self.html_cache[html_file] = html_text
        else:
            html_text = self.html_cache[html_file]
            
        html_text = self.replace_placeholders(
            html_text,
            row,
        )

        return subject, plain_text, html_text