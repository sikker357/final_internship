from scraper.linkedin_scraper import run_linkedin_scraper
from scraper.googlejobs_scraper import run_google_jobs_scraper
from scraper.company_enricher import get_company_background
from analyser.alignment_scorer import score_job
from db.database import save_jobs, get_all_jobs, Session, Job

def run():
    print("🔍 Scraping LinkedIn...")
    linkedin_jobs = run_linkedin_scraper()

    print("🔍 Scraping Google Jobs...")
    google_jobs = run_google_jobs_scraper()

    all_jobs = linkedin_jobs + google_jobs
    new = save_jobs(all_jobs)
    print(f"✅ {new} new jobs saved (duplicates removed)")

    # Enrich + Score unprocessed jobs
    session = Session()
    jobs_to_score = session.query(Job).filter(Job.alignment_score == 0.0).all()
    for job in jobs_to_score:
        job.alignment_score = score_job(job.title, job.description)
        if not job.company_info:
            job.company_info = get_company_background(job.company)
    session.commit()
    session.close()

    print("📊 All jobs analyzed! Run dashboard.py to visualize.")

if __name__ == "__main__":
    run()
