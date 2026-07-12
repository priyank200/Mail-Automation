import tempfile
from pathlib import Path

import pandas as pd
import streamlit as st

from campaign import CampaignManager

# ============================================================
# Page Config
# ============================================================

st.set_page_config(
    page_title="Mail Automation",
    page_icon="📧",
    layout="wide"
)

# ============================================================
# Session State
# ============================================================

if "campaign" not in st.session_state:
    st.session_state.campaign = None

if "preview" not in st.session_state:
    st.session_state.preview = None

# ============================================================
# Title
# ============================================================

st.title("📧 Mail Automation")

st.markdown("---")

# ============================================================
# Upload Files
# ============================================================

col1, col2 = st.columns(2)

with col1:

    contacts_file = st.file_uploader(
        "Upload Contacts Excel",
        type=["xlsx"]
    )

with col2:

    template_file = st.file_uploader(
        "Upload Templates JSON",
        type=["json"]
    )

st.markdown("---")

# ============================================================
# Attachment
# ============================================================

attachment_file = st.file_uploader(
    "Optional Attachment",
    type=[
        "pdf",
        "docx",
        "pptx",
        "xlsx",
        "csv",
        "png",
        "jpg",
        "jpeg",
        "zip",
    ],
)

attachment_path = None

if attachment_file:

    temp_attachment = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=Path(attachment_file.name).suffix,
    )

    temp_attachment.write(
        attachment_file.getvalue()
    )

    temp_attachment.close()

    attachment_path = temp_attachment.name
    attachment_name = attachment_file.name

    st.success(
        f"✅ Attachment: {attachment_file.name}"
    )

# ============================================================
# Save Uploaded Files
# ============================================================
contacts_path = None
templates_path = None

if contacts_file:

    temp_contacts = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".xlsx"
    )

    temp_contacts.write(contacts_file.getvalue())
    temp_contacts.close()

    contacts_path = temp_contacts.name

    st.success(f"✅ {contacts_file.name}")

if template_file:

    temp_templates = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".json"
    )

    temp_templates.write(template_file.getvalue())
    temp_templates.close()

    templates_path = temp_templates.name

    st.success(f"✅ {template_file.name}")

# ============================================================
# Campaign Settings
# ============================================================

col1, col2 = st.columns(2)

with col1:

    min_delay = st.number_input(
        "Minimum Delay (seconds)",
        min_value=0,
        value=5
    )

with col2:

    max_delay = st.number_input(
        "Maximum Delay (seconds)",
        min_value=0,
        value=10
    )

st.markdown("---")

# ============================================================
# Test Mode
# ============================================================

test_mode = st.checkbox("Enable Test Mode")

test_count = 5

if test_mode:

    test_count = st.number_input(
        "Number of Emails",
        min_value=1,
        value=5
    )

# ============================================================
# Dry Run
# ============================================================

dry_run = st.checkbox(
    "Dry Run (Preview only)"
)

st.markdown("---")

# ============================================================
# Buttons
# ============================================================

col1, col2 = st.columns(2)

preview_btn = col1.button(
    "🔍 Preview Emails",
    use_container_width=True
)

start_btn = col2.button(
    "🚀 Start Campaign",
    use_container_width=True
)

st.markdown("---")

# ============================================================
# Progress
# ============================================================

progress_bar = st.progress(0)

status_placeholder = st.empty()

log_placeholder = st.empty()

summary_placeholder = st.empty()


# ============================================================
# Progress Callback
# ============================================================

def update_progress(current, total, sent, failed, email):

    progress_bar.progress(current / total)

    status_placeholder.info(
        f"""
### 📧 Campaign Progress

Current Email

{email}

Progress

{current}/{total}

✅ Sent : {sent}

❌ Failed : {failed}
"""
    )

# ============================================================
# Preview
# ============================================================

if preview_btn:

    if contacts_path is None or templates_path is None:

        st.error("Please upload both files.")

    else:

        # if st.session_state.campaign:

        #     campaign = st.session_state.campaign

        # else:

        campaign = CampaignManager(
            contacts_path=contacts_path,
            templates_path=templates_path,
            attachment_path=attachment_path,
            min_delay=min_delay,
            max_delay=max_delay,
            test_mode=test_mode,
            test_count=test_count,
        )

        st.session_state.campaign = campaign

        previews = campaign.preview()

        st.subheader("Email Preview")

        for email in previews:

            with st.expander(
                f"📧 {email['name']}  |  Template {email['template_id']}"
            ):

                st.write(f"**To:** {email['email']}")

                st.write(f"**Subject:**")

                st.code(email["subject"])

                st.write("**Body:**")

                st.components.v1.html(
                    email["html"],
                    height=850,
                    scrolling=True,
                )

    

# ============================================================
# Start Campaign
# ============================================================

if start_btn:

    if contacts_path is None or templates_path is None:
        st.error("Please upload both files.")
    else:

    #    if st.session_state.campaign:
    #         campaign = st.session_state.campaign
    #    else:
        campaign = CampaignManager(
            contacts_path=contacts_path,
            templates_path=templates_path,
            min_delay=min_delay,
            max_delay=max_delay,
            test_mode=test_mode,
            test_count=test_count,
            attachment_path=attachment_path,
            attachment_name=attachment_name,
        )
        st.session_state.campaign = campaign

    if dry_run:

            st.success("✅ Dry Run Completed")

            st.write(
                f"Total Contacts: {len(campaign.pending_contacts)}"
            )

            st.write(
                f"Emails to be sent: {len(campaign.pending_contacts)}"
            )

    else:

            with st.spinner("Sending Emails..."):

                sent, failed = campaign.run(
                    progress_callback=update_progress
                )

            summary_placeholder.success(
                f"""
### Campaign Finished

✅ Sent : {sent}

❌ Failed : {failed}
"""
            )


from config import UPDATED_CONTACTS, CAMPAIGN_LOG

st.markdown("---")

col1, col2 = st.columns(2)

if Path(UPDATED_CONTACTS).exists():
    with open(UPDATED_CONTACTS, "rb") as f:
        col1.download_button(
            "📥 Download Updated Excel",
            f,
            file_name="updated_contacts.xlsx",
            use_container_width=True,
        )

if Path(CAMPAIGN_LOG).exists():
    with open(CAMPAIGN_LOG, "rb") as f:
        col2.download_button(
            "📥 Download Campaign Log",
            f,
            file_name="campaign_log.csv",
            use_container_width=True,
        )

