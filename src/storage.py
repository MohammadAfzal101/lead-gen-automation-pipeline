import gspread
from oauth2client.service_account import ServiceAccountCredentials
import pandas as pd
import logging
import os

logger = logging.getLogger(__name__)

class StorageHandler:
    def __init__(self, credentials_path, sheet_name):
        self.creds_path = credentials_path
        self.sheet_name = sheet_name

    def save_to_google_sheets(self, df):
        """Saves data to Google Sheets, with local Excel fallback."""
        if not os.path.exists(self.creds_path):
            logger.warning(f"Credentials file '{self.creds_path}' not found. Falling back to local Excel.")
            self.save_to_local_excel(df)
            return

        try:
            scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
            creds = ServiceAccountCredentials.from_json_keyfile_name(self.creds_path, scope)
            client = gspread.authorize(creds)
            
            sheet = client.open(self.sheet_name).get_worksheet(0)
            sheet.clear()
            sheet.update([df.columns.values.tolist()] + df.values.tolist())
            
            logger.info(f"Data synced to Google Sheet: {self.sheet_name}")
        except Exception as e:
            logger.error(f"Google Sheets sync failed: {e}")
            self.save_to_local_excel(df)

    def save_to_local_excel(self, df, filename="leads_database.xlsx"):
        """Saves data to a local Excel file."""
        try:
            df.to_excel(filename, index=False)
            logger.info(f"Data saved locally to {filename}")
        except Exception as e:
            logger.error(f"Failed to save local Excel: {e}")
