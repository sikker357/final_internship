from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time, hashlib
from config import LINKEDIN_EMAIL, LINKEDIN_PASSWORD, KEYWORDS, LOCATIONS

def get_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    # options.add_argument("--headless")  # uncomment for background mode
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

def linkedin_login(driver):
    driver.get("https://www.linkedin.com/login")
    time.sleep(2)
    driver.find_element(By.ID, "username").send_keys(LINKEDIN_EMAIL)
    driver.find_element(By.ID, "password").send_keys(LINKEDIN_PASSWORD)
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    time.sleep(3)

def scrape_linkedin_jobs(driver, keyword, location):
    jobs = []
    url = f"https://www.linkedin.com/jobs/search/?keywords={keyword}&location={location}&sortBy=DD"
    driver.get(url)
    time.sleep(3)

    # Scroll to load more jobs
    for _ in range(5):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(1.5)

    soup = BeautifulSoup(driver.page_source, "html.parser")
    job_cards = soup.find_all("li", class_=lambda x: x and "jobs-search-results__list-item" in x)

    for card in job_cards:
        try:
            title   = card.find("a", class_=lambda x: x and "job-card-list__title" in x).get_text(strip=True)
            company = card.find("span", class_=lambda x: x and "job-card-container__primary-description" in x).get_text(strip=True)
            loc     = card.find("li", class_=lambda x: x and "job-card-container__metadata-item" in x).get_text(strip=True)
            date    = card.find("time").get("datetime", "unknown") if card.find("time") else "unknown"
            link    = "https://linkedin.com" + card.find("a")["href"].split("?")[0]

            job_id = hashlib.md5(f"{title}{company}{date}".encode()).hexdigest()
            jobs.append({
                "id": job_id, "title": title, "company": company,
                "location": loc, "posted_date": date,
                "source": "linkedin", "url": link, "description": ""
            })
        except Exception:
            continue
    return jobs

def run_linkedin_scraper():
    driver = get_driver()
    linkedin_login(driver)
    all_jobs = []
    for kw in KEYWORDS:
        for loc in LOCATIONS:
            all_jobs.extend(scrape_linkedin_jobs(driver, kw, loc))
            time.sleep(2)
    driver.quit()
    return all_jobs
