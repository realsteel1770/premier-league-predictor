import schedule
import time
from main import update_dataset

schedule.every().monday.at("09:00").do(update_dataset)

while True:
    schedule.run_pending()
    time.sleep(60)