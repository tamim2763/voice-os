"""Email Handler Action — Opens email client to check messages."""

import webbrowser
from actions.base import BaseAction
from utils.logger import get_logger

logger = get_logger(__name__)


class CheckEmailAction(BaseAction):
    """Opens email in the browser to check for important messages."""

    action_name = "check_email"

    def execute(self, params: dict) -> str:
        email_filter = params.get("filter", "important")
        
        gmail_urls = {
            "important": "https://mail.google.com/mail/u/0/#important",
            "unread": "https://mail.google.com/mail/u/0/#inbox/is:unread",
            "all": "https://mail.google.com/mail/u/0/#inbox",
        }
        
        url = gmail_urls.get(email_filter, gmail_urls["important"])
        
        logger.info(f"Opening email with filter: {email_filter}")
        webbrowser.open(url)
        return f"Opening Gmail showing {email_filter} emails"
