import requests
from bs4 import BeautifulSoup
import hashlib, time
from config import KEYWORDS, LOCATIONS

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/122.0"}

def scrape_google_jobs(keyword, location):
    jobs = []
    query = f"{keyword} {location}"
    url   = f"https://www.google.com/search?q={query}&ibp=htl;jobs"
    resp  = requests.get(url, headers=HEADERS)
    soup  = BeautifulSoup(resp.text, "html.parser")

    cards = soup.find_all("div", class_="iFjolb")  # Google's job card class
    for card in cards:
        try:
            title   = card.find("div", class_="BjJfJf").get_text(strip=True)
            company = card.find("div", class_="vNEEBe").get_text(strip=True)
            loc     = card.find("div", class_="Qk80Jf").get_text(strip=True)
            date    = card.find("span", class_="LL4CDc").get_text(strip=True) if card.find("span", class_="LL4CDc") else "unknown"
            job_id  = hashlib.md5(f"{title}{company}{date}".encode()).hexdigest()
            jobs.append({
                "id": job_id, "title": title, "company": company,
                "location": loc, "posted_date": date,
                "source": "google_jobs", "url": url, "description": ""
            })
        except Exception:
            continue
    return jobs

def run_google_jobs_scraper():
    all_jobs = []
    for kw in KEYWORDS:
        for loc in LOCATIONS:
            all_jobs.extend(scrape_google_jobs(kw, loc))
            time.sleep(1.5)
    return all_jobs
