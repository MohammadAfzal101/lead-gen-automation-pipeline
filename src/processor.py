import pandas as pd
import logging

logger = logging.getLogger(__name__)

class LeadProcessor:
    def __init__(self, raw_data):
        self.raw_data = raw_data

    def generate_email(self, name, website):
        """Generates a professional email based on name and domain."""
        if not name or not website:
            return "N/A"
        
        parts = str(name).lower().split()
        if len(parts) >= 2:
            email = f"{parts[0][0]}.{parts[1]}@{website}"
        else:
            email = f"{parts[0]}@{website}"
        return email

    def process(self):
        """Cleans and enriches the lead data."""
        logger.info("Starting data processing and cleaning...")
        
        df = pd.DataFrame(self.raw_data)

        # Remove duplicates
        initial_count = len(df)
        df.drop_duplicates(subset=['name', 'website'], keep='first', inplace=True)
        logger.info(f"Removed {initial_count - len(df)} duplicate entries.")

        # Handle missing values
        df['contact_person'] = df['contact_person'].fillna("Unknown Contact")
        df['location'] = df['location'].fillna("Remote / Global")

        # Enrich with email generation
        df['email'] = df.apply(lambda row: self.generate_email(row['contact_person'], row['website']), axis=1)

        logger.info("Data processing complete.")
        return df
