import schedule
import time
import subprocess
from datetime import datetime

def job():
    print(f" [ETL Task Started] Triggered automatically at: {datetime.now()}")
    subprocess.run(["python", "scripts/live_nav_fetch.py"], shell=True)
    print(" System tables updated successfully.")

schedule.every().monday.at("20:00").do(job)
schedule.every().tuesday.at("20:00").do(job)
schedule.every().wednesday.at("20:00").do(job)
schedule.every().thursday.at("20:00").do(job)
schedule.every().friday.at("20:00").do(job)

print(" Bluestock Scheduler Active. Monitoring for Weekday 8:00 PM intervals...")
while True:
    schedule.run_pending()
    time.sleep(60)