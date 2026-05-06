import schedule
import time
import logging
from src.logger_config import setup_logging
from src.scraper import LeadScraper
from src.processor import LeadProcessor
from src.storage import StorageHandler

# Initialize Logger
logger = setup_logging()

def run_pipeline():
    """Main execution flow."""
    logger.info("=== Starting Lead Generation Pipeline ===")
    
    try:
        # Step 1: Scrape
        # In a real project, replace this with your actual target directory URL
        scraper = LeadScraper("https://example.com/business-directory")
        raw_data = scraper.collect_data()
        
        # Step 2: Process
        processor = LeadProcessor(raw_data)
        cleaned_df = processor.process()
        
        # Step 3: Store
        # Note: 'credentials.json' is required for Google Sheets integration
        storage = StorageHandler("credentials.json", "Leads Database")
        storage.save_to_google_sheets(cleaned_df)
        
        logger.info("=== Pipeline Completed Successfully ===\n")
        
    except Exception as e:
        logger.error(f"Critical Pipeline Error: {e}\n")

# Schedule: Run every day at 09:00 AM
schedule.every().day.at("09:00").do(run_pipeline)

if __name__ == "__main__":
    logger.info("Lead Gen Automation Service Started.")
    
    # Run once on startup
    run_pipeline()
    
    # Keep the script running for the schedule
    logger.info("Waiting for scheduled tasks...")
    while True:
        schedule.run_pending()
        time.sleep(60)
