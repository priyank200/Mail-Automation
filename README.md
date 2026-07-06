# Mail Automation

A Streamlit-based bulk email automation tool that sends personalized
HTML emails using templates, Excel contacts, and SMTP.

## Features

-   Individual personalized emails
-   HTML email templates
-   Plain-text fallback
-   Excel contact management
-   Random balanced template assignment
-   Email preview
-   Test Mode
-   Dry Run
-   Configurable delays
-   Live progress
-   Campaign logging
-   Resume support
-   `.env` configuration
-   Gmail/Hostinger SMTP support

## Project Structure

``` text
Mail-Automation/
├── app.py
├── campaign.py
├── template_engine.py
├── mail_sender.py
├── config.py
├── requirements.txt
├── .env
├── data/
│   ├── contacts.xlsx
│   ├── templates.json
│   └── HTML_templates/
├── output/
└── logs/
```

## Installation

``` bash
pip install -r requirements.txt
```

## Environment

``` env
SMTP_SERVER=smtp.hostinger.com
SMTP_PORT=465
SENDER_EMAIL=founders@example.com
EMAIL_PASSWORD=your_password
```

## Contacts

Required Excel columns:

-   First Name
-   Middle Name (optional)
-   Last Name (optional)
-   Email

Additional tracking columns are generated automatically: Status,
Template ID, Subject, Sent Time and Error.

## Templates

Each template entry contains:

``` json
{
  "id": 1,
  "subject": "{{first_name}} can do much more with its computer lab",
  "html_file": "template1.html"
}
```

Supported placeholders:

-   {{first_name}}
-   {{middle_name}}
-   {{last_name}}
-   {{full_name}}
-   {{email}}

## Run

``` bash
streamlit run app.py
```

## Workflow

1.  Upload Contacts Excel.
2.  Upload templates.json.
3.  Preview emails.
4.  Enable Test Mode if required.
5.  Start Campaign.
6.  Download updated Excel and campaign log.

## Output Files

-   output/updated_contacts.xlsx
-   output/campaign_log.csv
-   logs/app.log

## Future Improvements

-   Scheduling
-   Attachments from UI
-   HTML template ZIP upload
-   Analytics dashboard
-   Pause / Resume
-   Embedded images

## Author

Priyank Mundra
