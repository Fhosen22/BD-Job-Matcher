from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from database import save_job
import time

def auto_scrape():
    options = Options()
    options.add_argument('--headless')
    driver = webdriver.Chrome(options=options)
    
    # আইটি জবের পেজ
    driver.get("https://jobs.bdjobs.com/jobsearch.asp?fcatId=8")
    
    job_elements = driver.find_elements(By.CLASS_NAME, 'job-title-text')
    
    for el in job_elements:
        try:
            title = el.text
            link = el.find_element(By.TAG_NAME, 'a').get_attribute('href')
            # ডাটাবেজে সেভ হচ্ছে
            save_job(title, f"Full details of {title}", link)
        except:
            continue
            
    driver.quit()
    print("Scraping Completed!")