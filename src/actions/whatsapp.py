"""WhatsApp Action — Sends messages and files via WhatsApp Web using Selenium."""

import os
import time
from actions.base import BaseAction
from utils.logger import get_logger

logger = get_logger(__name__)


def _get_whatsapp_driver():
    """Initializes and returns a Selenium WebDriver for WhatsApp Web."""
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from webdriver_manager.chrome import ChromeDriverManager
    
    chrome_options = Options()
    # Use a persistent Chrome profile so QR scan is only needed once
    chrome_options.add_argument("--user-data-dir=./whatsapp_session")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver


def _find_and_click_contact(driver, contact: str):
    """Searches for a contact and clicks on their chat."""
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    # Wait for the search box to appear (means WhatsApp is loaded)
    search_box = WebDriverWait(driver, 60).until(
        EC.presence_of_element_located(
            (By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]')
        )
    )
    
    # Handle messaging "myself"
    if contact.lower() in ["self", "me", "myself", "user"]:
        search_term = "You"
        xpath = '//span[contains(@title, "(You)")]'
    else:
        search_term = contact
        xpath = f'//span[@title="{contact}"]'
        
    search_box.clear()
    search_box.send_keys(search_term)
    time.sleep(2)
    
    # Click on the contact
    contact_elem = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, xpath))
    )
    contact_elem.click()
    time.sleep(1)


class WhatsAppSendFileAction(BaseAction):
    """Sends a file to a contact via WhatsApp Web."""

    action_name = "whatsapp_send_file"

    def execute(self, params: dict) -> str:
        contact = params.get("contact", "")
        file_path = params.get("file_path", "")
        
        if not contact:
            return "No contact name provided."
        if not file_path or not os.path.exists(file_path):
            return f"File not found: {file_path}"
        
        try:
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
            
            driver = _get_whatsapp_driver()
            driver.get("https://web.whatsapp.com")
            
            logger.info("Waiting for WhatsApp Web to load...")
            _find_and_click_contact(driver, contact)
            
            # Click the attachment button
            attach_btn = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located(
                    (By.XPATH, '//div[@title="Attach"]')
                )
            )
            attach_btn.click()
            time.sleep(1)
            
            # Send the file via document input
            doc_input = driver.find_element(
                By.XPATH, '//input[@accept="*"][@type="file"]'
            )
            doc_input.send_keys(os.path.abspath(file_path))
            time.sleep(2)
            
            # Click the send button
            send_btn = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located(
                    (By.XPATH, '//span[@data-icon="send"]')
                )
            )
            send_btn.click()
            
            logger.info(f"File sent to {contact}: {file_path}")
            time.sleep(3)
            driver.quit()
            return f"Successfully sent {os.path.basename(file_path)} to {contact} on WhatsApp"
            
        except Exception as e:
            logger.error(f"WhatsApp error: {e}")
            return f"Failed to send file via WhatsApp: {str(e)}"


class WhatsAppSendMessageAction(BaseAction):
    """Sends a text message to a contact via WhatsApp Web."""

    action_name = "whatsapp_send_message"

    def execute(self, params: dict) -> str:
        contact = params.get("contact", "")
        message = params.get("message", "")
        
        if not contact:
            return "No contact name provided."
        if not message:
            return "No message provided."
        
        try:
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
            from selenium.webdriver.common.keys import Keys
            
            driver = _get_whatsapp_driver()
            driver.get("https://web.whatsapp.com")
            
            logger.info("Waiting for WhatsApp Web to load...")
            _find_and_click_contact(driver, contact)
            
            # Type the message and hit enter
            msg_box = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located(
                    (By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
                )
            )
            msg_box.send_keys(message)
            msg_box.send_keys(Keys.ENTER)
            
            logger.info(f"Message sent to {contact}")
            time.sleep(3)
            driver.quit()
            return f"Successfully sent message to {contact} on WhatsApp"
            
        except Exception as e:
            logger.error(f"WhatsApp error: {e}")
            return f"Failed to send message via WhatsApp: {str(e)}"
