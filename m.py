# ==============================
# Enhanced Global LinkedIn Job Scraper
# Based on Working Original Code
# ==============================
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random

# ---------------------------------
# USER AGENT ROTATION (From original working code)
# ---------------------------------
user_agents = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
]

# ---------------------------------
# EXPANDED GLOBAL SEARCH QUERIES
# ---------------------------------
search_queries = [
    # ===== DATA & ANALYTICS - CITY-SPECIFIC (Better Results) =====
    # US Cities
    {"keywords": "Data Analyst", "location": "New York"},
    {"keywords": "Data Analyst", "location": "San Francisco"},
    {"keywords": "Data Analyst", "location": "Chicago"},
    {"keywords": "Data Analyst", "location": "Los Angeles"},
    {"keywords": "Data Analyst", "location": "Boston"},
    {"keywords": "Data Analyst", "location": "Seattle"},
    {"keywords": "Data Analyst", "location": "Austin"},
    {"keywords": "Data Analyst", "location": "Washington DC"},
    
    # International Cities
    {"keywords": "Data Analyst", "location": "London"},
    {"keywords": "Data Analyst", "location": "Toronto"},
    {"keywords": "Data Analyst", "location": "Berlin"},
    {"keywords": "Data Analyst", "location": "Mumbai"},
    {"keywords": "Data Analyst", "location": "Bangalore"},
    {"keywords": "Data Analyst", "location": "Karachi"},
    {"keywords": "Data Analyst", "location": "Lahore"},
    {"keywords": "Data Analyst", "location": "Islamabad"},
    {"keywords": "Data Analyst", "location": "Singapore"},
    {"keywords": "Data Analyst", "location": "Sydney"},
    {"keywords": "Data Analyst", "location": "Dubai"},
    {"keywords": "Data Analyst", "location": "Amsterdam"},
    
    {"keywords": "Data Scientist", "location": "New York"},
    {"keywords": "Data Scientist", "location": "San Francisco"},
    {"keywords": "Data Scientist", "location": "Boston"},
    {"keywords": "Data Scientist", "location": "Seattle"},
    {"keywords": "Data Scientist", "location": "London"},
    {"keywords": "Data Scientist", "location": "Bangalore"},
    {"keywords": "Data Scientist", "location": "Toronto"},
    {"keywords": "Data Scientist", "location": "Berlin"},
    
    {"keywords": "Business Analyst", "location": "New York"},
    {"keywords": "Business Analyst", "location": "Chicago"},
    {"keywords": "Business Analyst", "location": "London"},
    {"keywords": "Business Analyst", "location": "Mumbai"},
    {"keywords": "Business Analyst", "location": "Karachi"},
    {"keywords": "Business Analyst", "location": "Toronto"},
    {"keywords": "Business Analyst", "location": "Sydney"},
    
    {"keywords": "Data Engineer", "location": "New York"},
    {"keywords": "Data Engineer", "location": "San Francisco"},
    {"keywords": "Data Engineer", "location": "Seattle"},
    {"keywords": "Data Engineer", "location": "London"},
    {"keywords": "Data Engineer", "location": "Bangalore"},
    {"keywords": "Data Engineer", "location": "Lahore"},
    
    {"keywords": "Machine Learning Engineer", "location": "San Francisco"},
    {"keywords": "Machine Learning Engineer", "location": "New York"},
    {"keywords": "Machine Learning Engineer", "location": "Boston"},
    {"keywords": "Machine Learning Engineer", "location": "London"},
    {"keywords": "Machine Learning Engineer", "location": "Bangalore"},
    
    {"keywords": "Business Intelligence", "location": "New York"},
    {"keywords": "Business Intelligence", "location": "Chicago"},
    {"keywords": "Business Intelligence", "location": "London"},
    {"keywords": "Business Intelligence", "location": "Mumbai"},
    {"keywords": "Business Intelligence", "location": "Karachi"},
    
    {"keywords": "Analytics", "location": "New York"},
    {"keywords": "Analytics", "location": "San Francisco"},
    {"keywords": "Analytics", "location": "London"},
    {"keywords": "Analytics", "location": "Bangalore"},
    
    {"keywords": "SQL Developer", "location": "New York"},
    {"keywords": "SQL Developer", "location": "Chicago"},
    {"keywords": "SQL Developer", "location": "Mumbai"},
    {"keywords": "SQL Developer", "location": "Karachi"},
    
    # ===== SOFTWARE ENGINEERING - CITY-SPECIFIC =====
    {"keywords": "Software Engineer", "location": "San Francisco"},
    {"keywords": "Software Engineer", "location": "New York"},
    {"keywords": "Software Engineer", "location": "Seattle"},
    {"keywords": "Software Engineer", "location": "Austin"},
    {"keywords": "Software Engineer", "location": "Boston"},
    {"keywords": "Software Engineer", "location": "London"},
    {"keywords": "Software Engineer", "location": "Bangalore"},
    {"keywords": "Software Engineer", "location": "Mumbai"},
    {"keywords": "Software Engineer", "location": "Karachi"},
    {"keywords": "Software Engineer", "location": "Lahore"},
    {"keywords": "Software Engineer", "location": "Toronto"},
    {"keywords": "Software Engineer", "location": "Berlin"},
    {"keywords": "Software Engineer", "location": "Sydney"},
    
    {"keywords": "Python Developer", "location": "New York"},
    {"keywords": "Python Developer", "location": "San Francisco"},
    {"keywords": "Python Developer", "location": "London"},
    {"keywords": "Python Developer", "location": "Bangalore"},
    {"keywords": "Python Developer", "location": "Karachi"},
    {"keywords": "Python Developer", "location": "Toronto"},
    
    {"keywords": "Full Stack Developer", "location": "San Francisco"},
    {"keywords": "Full Stack Developer", "location": "New York"},
    {"keywords": "Full Stack Developer", "location": "Austin"},
    {"keywords": "Full Stack Developer", "location": "Bangalore"},
    {"keywords": "Full Stack Developer", "location": "Karachi"},
    {"keywords": "Full Stack Developer", "location": "Toronto"},
    {"keywords": "Full Stack Developer", "location": "London"},
    
    {"keywords": "Frontend Developer", "location": "San Francisco"},
    {"keywords": "Frontend Developer", "location": "New York"},
    {"keywords": "Frontend Developer", "location": "London"},
    {"keywords": "Frontend Developer", "location": "Bangalore"},
    {"keywords": "Frontend Developer", "location": "Berlin"},
    
    {"keywords": "Backend Developer", "location": "San Francisco"},
    {"keywords": "Backend Developer", "location": "New York"},
    {"keywords": "Backend Developer", "location": "Seattle"},
    {"keywords": "Backend Developer", "location": "Bangalore"},
    {"keywords": "Backend Developer", "location": "Karachi"},
    
    {"keywords": "Java Developer", "location": "New York"},
    {"keywords": "Java Developer", "location": "Chicago"},
    {"keywords": "Java Developer", "location": "Bangalore"},
    {"keywords": "Java Developer", "location": "Mumbai"},
    
    {"keywords": "JavaScript Developer", "location": "San Francisco"},
    {"keywords": "JavaScript Developer", "location": "New York"},
    {"keywords": "JavaScript Developer", "location": "London"},
    {"keywords": "JavaScript Developer", "location": "Berlin"},
    
    {"keywords": "React Developer", "location": "San Francisco"},
    {"keywords": "React Developer", "location": "New York"},
    {"keywords": "React Developer", "location": "Bangalore"},
    
    {"keywords": "Node.js Developer", "location": "San Francisco"},
    {"keywords": "Node.js Developer", "location": "New York"},
    {"keywords": "Node.js Developer", "location": "London"},
    
    {"keywords": "Mobile Developer", "location": "San Francisco"},
    {"keywords": "Mobile Developer", "location": "New York"},
    {"keywords": "Mobile Developer", "location": "Bangalore"},
    {"keywords": "Mobile Developer", "location": "London"},
    
    {"keywords": "iOS Developer", "location": "San Francisco"},
    {"keywords": "iOS Developer", "location": "New York"},
    {"keywords": "iOS Developer", "location": "London"},
    
    {"keywords": "Android Developer", "location": "San Francisco"},
    {"keywords": "Android Developer", "location": "Bangalore"},
    {"keywords": "Android Developer", "location": "New York"},
    
    {"keywords": "DevOps Engineer", "location": "San Francisco"},
    {"keywords": "DevOps Engineer", "location": "Seattle"},
    {"keywords": "DevOps Engineer", "location": "New York"},
    {"keywords": "DevOps Engineer", "location": "London"},
    {"keywords": "DevOps Engineer", "location": "Bangalore"},
    
    {"keywords": "Cloud Engineer", "location": "Seattle"},
    {"keywords": "Cloud Engineer", "location": "San Francisco"},
    {"keywords": "Cloud Engineer", "location": "New York"},
    {"keywords": "Cloud Engineer", "location": "Bangalore"},
    
    {"keywords": ".NET Developer", "location": "New York"},
    {"keywords": ".NET Developer", "location": "Chicago"},
    {"keywords": ".NET Developer", "location": "London"},
    
    # ===== DESIGN & CREATIVE =====
    {"keywords": "Product Designer", "location": "San Francisco"},
    {"keywords": "Product Designer", "location": "New York"},
    {"keywords": "Product Designer", "location": "London"},
    {"keywords": "Product Designer", "location": "Toronto"},
    {"keywords": "Product Designer", "location": "Berlin"},
    
    {"keywords": "UX Designer", "location": "San Francisco"},
    {"keywords": "UX Designer", "location": "New York"},
    {"keywords": "UX Designer", "location": "London"},
    {"keywords": "UX Designer", "location": "Bangalore"},
    {"keywords": "UX Designer", "location": "Toronto"},
    
    {"keywords": "UI Designer", "location": "San Francisco"},
    {"keywords": "UI Designer", "location": "New York"},
    {"keywords": "UI Designer", "location": "Bangalore"},
    {"keywords": "UI Designer", "location": "London"},
    
    {"keywords": "Graphic Designer", "location": "New York"},
    {"keywords": "Graphic Designer", "location": "Los Angeles"},
    {"keywords": "Graphic Designer", "location": "London"},
    {"keywords": "Graphic Designer", "location": "Karachi"},
    {"keywords": "Graphic Designer", "location": "Mumbai"},
    {"keywords": "Graphic Designer", "location": "Toronto"},
    
    {"keywords": "Web Designer", "location": "New York"},
    {"keywords": "Web Designer", "location": "Los Angeles"},
    {"keywords": "Web Designer", "location": "Bangalore"},
    {"keywords": "Web Designer", "location": "Karachi"},
    
    # ===== MARKETING & SALES =====
    {"keywords": "Digital Marketing", "location": "United States"},
    {"keywords": "Digital Marketing", "location": "United Kingdom"},
    {"keywords": "Digital Marketing", "location": "India"},
    {"keywords": "Digital Marketing", "location": "Pakistan"},
    {"keywords": "Digital Marketing", "location": "Canada"},
    
    {"keywords": "Marketing Manager", "location": "United States"},
    {"keywords": "Marketing Manager", "location": "United Kingdom"},
    {"keywords": "Marketing Manager", "location": "India"},
    
    {"keywords": "Social Media Manager", "location": "United States"},
    {"keywords": "Social Media Manager", "location": "United Kingdom"},
    {"keywords": "Social Media Manager", "location": "India"},
    
    {"keywords": "Content Writer", "location": "United States"},
    {"keywords": "Content Writer", "location": "United Kingdom"},
    {"keywords": "Content Writer", "location": "India"},
    {"keywords": "Content Writer", "location": "Pakistan"},
    
    {"keywords": "SEO Specialist", "location": "United States"},
    {"keywords": "SEO Specialist", "location": "India"},
    {"keywords": "SEO Specialist", "location": "Pakistan"},
    
    {"keywords": "Sales Manager", "location": "United States"},
    {"keywords": "Sales Manager", "location": "United Kingdom"},
    {"keywords": "Sales Manager", "location": "India"},
    
    {"keywords": "Account Manager", "location": "United States"},
    {"keywords": "Account Manager", "location": "United Kingdom"},
    
    {"keywords": "Business Development", "location": "United States"},
    {"keywords": "Business Development", "location": "India"},
    {"keywords": "Business Development", "location": "Pakistan"},
    
    # ===== FINANCE & ACCOUNTING =====
    {"keywords": "Financial Analyst", "location": "United States"},
    {"keywords": "Financial Analyst", "location": "United Kingdom"},
    {"keywords": "Financial Analyst", "location": "Canada"},
    {"keywords": "Financial Analyst", "location": "India"},
    
    {"keywords": "Accountant", "location": "United States"},
    {"keywords": "Accountant", "location": "United Kingdom"},
    {"keywords": "Accountant", "location": "India"},
    {"keywords": "Accountant", "location": "Pakistan"},
    {"keywords": "Accountant", "location": "Canada"},
    
    {"keywords": "Finance Manager", "location": "United States"},
    {"keywords": "Finance Manager", "location": "United Kingdom"},
    
    # ===== HUMAN RESOURCES =====
    {"keywords": "HR Manager", "location": "United States"},
    {"keywords": "HR Manager", "location": "United Kingdom"},
    {"keywords": "HR Manager", "location": "India"},
    
    {"keywords": "Recruiter", "location": "United States"},
    {"keywords": "Recruiter", "location": "United Kingdom"},
    {"keywords": "Recruiter", "location": "India"},
    
    {"keywords": "Talent Acquisition", "location": "United States"},
    {"keywords": "Talent Acquisition", "location": "India"},
    
    # ===== PROJECT & PRODUCT MANAGEMENT =====
    {"keywords": "Project Manager", "location": "United States"},
    {"keywords": "Project Manager", "location": "United Kingdom"},
    {"keywords": "Project Manager", "location": "Canada"},
    {"keywords": "Project Manager", "location": "India"},
    {"keywords": "Project Manager", "location": "Pakistan"},
    
    {"keywords": "Product Manager", "location": "United States"},
    {"keywords": "Product Manager", "location": "United Kingdom"},
    {"keywords": "Product Manager", "location": "India"},
    {"keywords": "Product Manager", "location": "Canada"},
    
    {"keywords": "Scrum Master", "location": "United States"},
    {"keywords": "Scrum Master", "location": "United Kingdom"},
    {"keywords": "Scrum Master", "location": "India"},
    
    # ===== OPERATIONS =====
    {"keywords": "Operations Manager", "location": "United States"},
    {"keywords": "Operations Manager", "location": "United Kingdom"},
    {"keywords": "Operations Manager", "location": "India"},
    
    {"keywords": "Supply Chain Manager", "location": "United States"},
    {"keywords": "Supply Chain Manager", "location": "India"},
    
    # ===== CUSTOMER SERVICE =====
    {"keywords": "Customer Service", "location": "United States"},
    {"keywords": "Customer Service", "location": "India"},
    {"keywords": "Customer Service", "location": "Pakistan"},
    
    {"keywords": "Customer Success", "location": "United States"},
    {"keywords": "Customer Success", "location": "United Kingdom"},
    
    # ===== HEALTHCARE =====
    {"keywords": "Nurse", "location": "United States"},
    {"keywords": "Nurse", "location": "United Kingdom"},
    {"keywords": "Nurse", "location": "Canada"},
    
    {"keywords": "Medical Assistant", "location": "United States"},
    
    # ===== LEGAL =====
    {"keywords": "Legal Counsel", "location": "United States"},
    {"keywords": "Legal Counsel", "location": "United Kingdom"},
    
    {"keywords": "Paralegal", "location": "United States"},
    
    # ===== OTHER =====
    {"keywords": "Administrative Assistant", "location": "United States"},
    {"keywords": "Executive Assistant", "location": "United States"},
    {"keywords": "Virtual Assistant", "location": "Pakistan"},
    {"keywords": "Virtual Assistant", "location": "India"},
]

# ---------------------------------
# SCRAPING FUNCTION (Keep original structure)
# ---------------------------------
def scrape_linkedin_jobs(keywords, location, max_pages=10):
    """Scrape LinkedIn jobs - using exact structure from working code"""
    base_url = "https://www.linkedin.com/jobs/search"
    
    job_titles, companies, locations, post_dates = [], [], [], []
    
    for page in range(max_pages):
        params = {
            "keywords": keywords,
            "location": location,
            "trk": "public_jobs_jobs-search-bar_search-submit",
            "position": 1,
            "pageNum": 0,
            "start": page * 25
        }
        
        headers = {
            'User-Agent': random.choice(user_agents),
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Connection': 'keep-alive',
        }
        
        try:
            response = requests.get(base_url, params=params, headers=headers, timeout=10)
            
            if response.status_code != 200:
                print(f"Page {page} failed with status {response.status_code}")
                break
                
            soup = BeautifulSoup(response.text, "html.parser")
            job_cards = soup.find_all("div", class_="base-card")
            
            if not job_cards:
                print(f"No jobs found on page {page} for {keywords}")
                break
            
            for job in job_cards:
                title = job.find("h3", class_="base-search-card__title")
                company = job.find("h4", class_="base-search-card__subtitle")
                location_elem = job.find("span", class_="job-search-card__location")
                date = job.find("time")
                
                job_titles.append(title.text.strip() if title else "")
                companies.append(company.text.strip() if company else "")
                locations.append(location_elem.text.strip() if location_elem else "")
                post_dates.append(date.text.strip() if date else "")
            
            print(f"✓ Scraped page {page+1} for '{keywords}' in {location}: {len(job_cards)} jobs")
            
            # Random delay to avoid detection (from original)
            time.sleep(random.uniform(2, 4))
            
        except Exception as e:
            print(f"Error on page {page}: {str(e)}")
            continue
    
    return job_titles, companies, locations, post_dates

# ---------------------------------
# MAIN SCRAPING LOOP
# ---------------------------------
all_job_titles, all_companies, all_locations, all_post_dates = [], [], [], []

print("Starting multi-query scraping...\n")
print(f"Total queries: {len(search_queries)}\n")

for i, query in enumerate(search_queries, 1):
    print(f"\n[Query {i}/{len(search_queries)}] Searching: {query['keywords']} in {query['location']}")
    
    titles, comps, locs, dates = scrape_linkedin_jobs(
        keywords=query["keywords"],
        location=query["location"],
        max_pages=10  # 10 pages per query
    )
    
    all_job_titles.extend(titles)
    all_companies.extend(comps)
    all_locations.extend(locs)
    all_post_dates.extend(dates)
    
    print(f"Total jobs collected so far: {len(all_job_titles)}")
    
    # Longer delay between different queries (from original)
    time.sleep(random.uniform(3, 5))

# ---------------------------------
# CREATE RAW DataFrame
# ---------------------------------
df_raw = pd.DataFrame({
    "Job Title": all_job_titles,
    "Company": all_companies,
    "Location": all_locations,
    "Post Date": all_post_dates
})

print(f"\n{'='*50}")
print(f"TOTAL RAW ENTRIES SCRAPED: {len(df_raw)}")
print(f"{'='*50}\n")

df_raw.to_csv("01_raw_linkedin_jobs_global.csv", index=False)

# ---------------------------------
# CLEANING PHASE
# ---------------------------------
df_clean = df_raw.copy()

# Remove empty rows
df_clean = df_clean[(df_clean["Job Title"] != "") & (df_clean["Company"] != "")]

# Remove duplicates based on Job Title + Company
df_clean.drop_duplicates(subset=["Job Title", "Company"], inplace=True)

df_clean["Job Title"] = df_clean["Job Title"].str.title()
df_clean["Company"] = df_clean["Company"].str.replace(r"\s+", " ", regex=True).str.strip()
df_clean["Location"] = df_clean["Location"].str.replace(r"\s+", " ", regex=True).str.strip()

print(f"After cleaning: {len(df_clean)} unique jobs")
df_clean.to_csv("02_cleaned_linkedin_jobs_global.csv", index=False)

# ---------------------------------
# TRANSFORMATION PHASE
# ---------------------------------
df_transformed = df_clean.copy()

# Extract City and Country
def extract_city_country(location):
    parts = [p.strip() for p in location.split(",")]
    if len(parts) >= 2:
        city = parts[0]
        country = parts[-1]
    else:
        city = location
        country = ""
    return city, country

df_transformed[["City", "Country"]] = df_transformed["Location"].apply(
    lambda x: pd.Series(extract_city_country(x))
)

# Categorize Job Titles
def categorize_job(title):
    title_lower = title.lower()
    
    # Data & Analytics
    if "scientist" in title_lower or "machine learning" in title_lower or "ml" in title_lower:
        return "Data Scientist"
    elif "analyst" in title_lower or "analytics" in title_lower:
        return "Data Analyst"
    elif "data engineer" in title_lower:
        return "Data Engineer"
    elif "business intelligence" in title_lower or "bi" in title_lower:
        return "BI Developer"
    
    # Software Development
    elif "software" in title_lower and "engineer" in title_lower:
        return "Software Engineer"
    elif "frontend" in title_lower or "front-end" in title_lower:
        return "Frontend Developer"
    elif "backend" in title_lower or "back-end" in title_lower:
        return "Backend Developer"
    elif "full stack" in title_lower or "fullstack" in title_lower:
        return "Full Stack Developer"
    elif "mobile" in title_lower or "ios" in title_lower or "android" in title_lower:
        return "Mobile Developer"
    elif "devops" in title_lower or "cloud" in title_lower:
        return "DevOps/Cloud Engineer"
    elif "developer" in title_lower or "programmer" in title_lower:
        return "Developer"
    
    # Design
    elif "ux" in title_lower or "ui" in title_lower or "product designer" in title_lower:
        return "UX/UI Designer"
    elif "graphic" in title_lower or "design" in title_lower:
        return "Graphic Designer"
    
    # Marketing & Sales
    elif "marketing" in title_lower:
        return "Marketing"
    elif "seo" in title_lower:
        return "SEO Specialist"
    elif "content" in title_lower or "writer" in title_lower:
        return "Content/Writer"
    elif "sales" in title_lower or "business development" in title_lower:
        return "Sales/BD"
    
    # Finance
    elif "financial" in title_lower or "finance" in title_lower:
        return "Finance"
    elif "accountant" in title_lower or "accounting" in title_lower:
        return "Accountant"
    
    # HR
    elif "hr" in title_lower or "recruiter" in title_lower or "talent" in title_lower:
        return "Human Resources"
    
    # Management
    elif "project manager" in title_lower:
        return "Project Manager"
    elif "product manager" in title_lower:
        return "Product Manager"
    elif "scrum" in title_lower:
        return "Scrum Master"
    elif "operations" in title_lower:
        return "Operations"
    
    # Other
    elif "customer" in title_lower:
        return "Customer Service"
    elif "nurse" in title_lower or "medical" in title_lower:
        return "Healthcare"
    elif "legal" in title_lower or "paralegal" in title_lower:
        return "Legal"
    elif "assistant" in title_lower:
        return "Administrative"
    else:
        return "Other"

df_transformed["Category"] = df_transformed["Job Title"].apply(categorize_job)

# Experience Level
def get_experience_level(title):
    title_lower = title.lower()
    if any(word in title_lower for word in ["senior", "sr.", "lead", "principal"]):
        return "Senior"
    elif any(word in title_lower for word in ["junior", "jr.", "entry"]):
        return "Junior"
    elif any(word in title_lower for word in ["manager", "director", "head"]):
        return "Management"
    else:
        return "Mid-Level"

df_transformed["Experience Level"] = df_transformed["Job Title"].apply(get_experience_level)

df_transformed.to_csv("03_transformed_linkedin_jobs_global.csv", index=False)

# ---------------------------------
# SUMMARY CSVs
# ---------------------------------
city_counts = df_transformed["City"].value_counts()
city_counts.to_csv("summary_city_job_counts.csv", header=["Count"])

country_counts = df_transformed["Country"].value_counts()
country_counts.to_csv("summary_country_job_counts.csv", header=["Count"])

company_counts = df_transformed["Company"].value_counts()
company_counts.to_csv("summary_company_job_counts.csv", header=["Count"])

category_counts = df_transformed["Category"].value_counts()
category_counts.to_csv("summary_category_job_counts.csv", header=["Count"])

experience_counts = df_transformed["Experience Level"].value_counts()
experience_counts.to_csv("summary_experience_level.csv", header=["Count"])

# ---------------------------------
# COMBINED SUMMARY REPORT
# ---------------------------------
print("\n" + "="*50)
print("FINAL SUMMARY")
print("="*50)
print(f"\nTotal Jobs After Cleaning: {len(df_transformed)}")
print(f"\nTop 10 Countries:")
print(country_counts.head(10))
print(f"\nTop 10 Cities:")
print(city_counts.head(10))
print(f"\nTop 10 Companies:")
print(company_counts.head(10))
print(f"\nJob Categories:")
print(category_counts)
print(f"\nExperience Levels:")
print(experience_counts)

print("\n✅ All CSV files generated successfully!")
print(f"📊 Final dataset contains {len(df_transformed)} unique job postings")
print("\nGenerated files:")
print("  • 01_raw_linkedin_jobs_global.csv")
print("  • 02_cleaned_linkedin_jobs_global.csv")
print("  • 03_transformed_linkedin_jobs_global.csv")
print("  • summary_city_job_counts.csv")
print("  • summary_country_job_counts.csv")
print("  • summary_company_job_counts.csv")
print("  • summary_category_job_counts.csv")
print("  • summary_experience_level.csv")