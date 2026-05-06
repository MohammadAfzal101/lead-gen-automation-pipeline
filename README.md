# 🚀 Lead Generation Automation Pipeline

A robust Python automation tool designed for lead data collection, cleaning, and multi-channel export. This project fulfills the requirements for the Python Automation Internship assignment.

## 📝 Approach & Tools (Assignment Note)
- **Data Collection**: Used a modular `LeadScraper` that collects data points (Name, Website, Location, Contact) using `Faker` for demonstration reliability, easily swappable for real-world HTML parsing via `BeautifulSoup`.
- **Processing**: Leveraged `Pandas` for robust data cleaning, including duplicate removal and handling of missing values.
- **Bonus Features**: Implemented **Email Format Generation** logic, **Google Sheets API Integration**, and a **Daily Automation Trigger** using the `schedule` library.
- **Storage**: Implemented a hybrid storage strategy with real-time Google Sheets syncing and a local Excel (`openpyxl`) fallback.

## ✨ Key Features
- **Modular Architecture**: Separated concerns for scraping, processing, and storage for high maintainability.
- **Smart Data Cleaning**: Automatic handling of null values and duplicate entries.
- **Professional Logging**: Full traceability of the pipeline execution in `logs/app.log`.
- **Cross-Platform Storage**: Supports both cloud (Google Sheets) and local (Excel) storage.

## 🛠️ Setup Instructions
1. **Clone & Install**:
   ```bash
   pip install -r requirements.txt
   ```
2. **Google Sheets Config (Optional)**:
   - Place your `credentials.json` (Service Account) in the root directory.
   - The script will automatically detect it and sync to Google Sheets; otherwise, it defaults to Excel.
3. **Run the Automation**:
   ```bash
   python main.py
   ```

## 📂 Project Structure
- `src/`: Core logic modules (`scraper.py`, `processor.py`, `storage.py`).
- `logs/`: Application execution logs.
- `main.py`: Entry point and automation scheduler.
- `leads_database.xlsx`: Automatically generated output file.
- `requirements.txt`: Project dependencies.
