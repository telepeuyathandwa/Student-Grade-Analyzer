## READ THIS: THE GUIDE

## Telegram Bot Layer
Youth interact via Telegram (commands, menus, inline buttons).
Bot framework (Aiogram/Telethon) handles conversations.
Sends/receives data via Django APIs.

## Django Backend
Core logic: resumes, jobs, bursaries, applications, analytics.
Models: UserProfile, Resume, JobApplication, BursaryApplication, SkillModule, UsageLog.
Admin panel: NPC analytics dashboard (resumes, jobs, bursaries, skills, engagement).
Claude API integration: resume polishing, cover letters, interview prep (with usage limits).

## Database Layer
PostgreSQL (recommended for Railway).
Stores structured data: users, resumes, jobs, applications, skills, usage logs.
Relationships: User ↔ Resume ↔ Applications ↔ Skills.

## Scraping & APIs
Cron jobs (Railway) run daily at 10 AM.
Adzuna API → entry-level jobs.
Indeed API → broader listings.
BeautifulSoup scraper → government bursaries, internships, learnerships.
Normalized into unified schema → stored in DB.

## Hosting & Deployment
Railway → deploy Django backend + PostgreSQL DB.
GitHub → version control + CI/CD pipeline.
Push to GitHub → Railway auto-deploys.
Cron jobs scheduled in Railway for scraping tasks.

## NPC Analytics Dashboard
Django Admin customized with charts (django-charts/Plotly).
Metrics: resumes generated, jobs applied, bursaries accessed, skills completed, active users.
Exportable reports (CSV/PDF) for funders and partners.

_Why This Architecture Works_
Django → admin panel + ORM + security.
Railway → simple hosting + cron jobs.
GitHub → clean CI/CD pipeline.
Telegram bot → lightweight, accessible, familiar to youth.
Claude API → intelligence layer, capped for cost control.

## Deployment Workflow
Local development
Build Django backend locally → models, APIs, admin panel.
Configure PostgreSQL in Railway.
Test Telegram bot locally → connect to Django APIs.
Keep everything version‑controlled in GitHub.

## GitHub integration
Push code to GitHub repo.
Set up branches → main for production, dev for testing.
Add .env file locally (API keys, DB credentials) → never commit secrets.
Railway will pull directly from GitHub for deployments.

## Railway setup
Create a new Railway project.
Link GitHub repo → Railway auto‑deploys on push.
Add PostgreSQL plugin → Railway provisions DB.
Configure environment variables in Railway (Claude API key, Telegram bot token, Adzuna/Indeed keys).
Set up cron jobs in Railway → scrape jobs daily at 10 AM.

## Deployment pipeline
Push changes to GitHub → Railway auto‑builds Docker image.
Railway deploys Django backend + DB.
Telegram bot connects to Railway backend via API endpoints.
Django admin panel accessible via Railway domain (e.g., yourapp.up.railway.app/admin).

## Monitoring & scaling
Railway dashboard → monitor logs, errors, performance.
Scale dynos if traffic grows.
Use Railway metrics to track uptime and resource usage.
GitHub → rollback to previous commits if deployment breaks.

## NPC analytics reporting
Django admin → view resumes, jobs, bursaries, skills metrics.
Export CSV/PDF reports monthly for NPC board/funders.
Use Railway cron jobs to auto‑generate reports if needed.

_Why This Workflow Works_
GitHub → clean version control + CI/CD.
Railway → hosting, DB, cron jobs, scaling, monitoring.
Django → backend logic + admin dashboards.
Telegram bot → youth‑friendly frontend.

## Database Schema (Django Models)
UserProfile
id (PK)
telegram_id
name, age, location
education, skills, interests
created_at, updated_at

## Resume
id (PK)
user_id (FK → UserProfile)
title (e.g., “Retail CV”, “IT Internship CV”)
resume_json (structured data)
resume_file (PDF/Word path)
created_at

## Job
id (PK)
title, company, location, type
source (adzuna, indeed, gov)
apply_link
scraped_at
active (boolean)

## JobApplication
id (PK)
user_id (FK → UserProfile)
job_id (FK → Job)
resume_id (FK → Resume)
status (applied, interview, hired, rejected)
applied_at

## BursaryApplication
id (PK)
user_id (FK → UserProfile)
bursary_id (FK → Job but type=bursary)
status (applied, pending, awarded, rejected)
applied_at

## SkillModule
id (PK)
user_id (FK → UserProfile)
module_name (e.g., “Excel Basics”, “Soft Skills”)
completed (boolean)
badge (string)
completed_at

## UsageLog
id (PK)
user_id (FK → UserProfile)
claude_calls (int)
reset_date (weekly reset for limits)

## Conversation Flow (Telegram Bot)
Onboarding
/start → Welcome message.
Bot asks: name, age, location, education, skills.
Profile saved in DB.

## Main Menu
_Inline buttons:_
Jobs
Resumes
Bursaries
Skills
Tracker
Help

## Jobs Flow
User clicks “Jobs” → bot shows daily digest (scraped at 10 AM).
Filter: location, type, keyword.
Select job → bot asks “Which resume to attach?”
Resume sent → application logged in DB.

## Resumes Flow
User clicks “Resumes” → options:
Create new resume.
View existing resumes.
Generate PDF/Word.
Claude integration → polish resume text.

## Bursaries Flow
User clicks “Bursaries” → bot shows latest bursary listings.
Filter by field of study.
Select bursary → bot guides through application steps.

## Skills Flow
User clicks “Skills” → bot offers micro‑modules (soft skills, financial literacy, certifications).
Completion → badge stored in DB.

## Tracker Flow
User clicks “Tracker” → bot shows:
Jobs applied + status.
Bursaries applied + status.
Skills completed.
Acts like a personal career dashboard.

## Help Flow
FAQs: “How to create resume?”, “How to apply for jobs?”, “How to access bursaries?”
Contact NPC support if needed.

_Why This Works_
Database schema → clean relationships, scalable.
Conversation flow → simple menus, youth‑friendly, structured.
Claude integration → smart polish, but capped with usage logs.
Daily scraping → jobs always fresh at 10 AM.
NPC analytics → tracked automatically via Django admin.


## LAUNCHING:

## Phase 1 — Core Career Tools
Resume generator → youth create multiple tailored CVs.
Job aggregation → scrape Adzuna, Indeed, government bursaries daily at 10 AM.
Application tracker → logs jobs applied, interview status, outcomes.
Claude integration → resume polishing, cover letters, interview prep (with usage caps).
_Goal: Launch quickly with jobs + resumes, prove immediate value._

## Phase 2 — Education & Financial Support
Certification links → curated free online courses (Google, Microsoft, Coursera).
Soft skills training → communication, teamwork, interview etiquette modules.
Bursary finder → daily bursary listings scraped from government portals.
Financial literacy modules → budgeting, saving, stipend management.
Stipend tracker → helps youth plan around internship stipends or bursary payouts.
_Goal: Expand beyond jobs into skills + financial empowerment._

## Phase 3 — NPC Analytics & Impact
Analytics dashboard → Django admin customized with charts.
Youth engagement metrics → DAU, WAU, MAU, retention, geographic distribution.
Opportunity gap analysis → identify fields with too few opportunities.
Reporting flow → auto‑generate monthly CSV/PDF reports for funders.
_Goal: Show measurable impact, secure funding, and guide expansion._

## Phase 4 — Community & Mentorship (Channel)
Run a Telegram channel (not inside the bot).
Share success stories, motivational posts, mentorship opportunities, peer support.
Keeps bot focused on tools, while channel builds community.
_Goal: Inspire and connect youth beyond applications._

_Why This Rollout Works_
Lean start → jobs + resumes prove value fast.
Gradual expansion → bursaries, certifications, financial literacy add depth.
Analytics → funders see hard numbers.
Community → channel builds trust and motivation.

## CHECKLIST 

## PHASE 1 (4-6 weeks)
_Setup & Infrastructure_
Initialize Django project + apps (users, resumes, jobs, applications).
Configure PostgreSQL on Railway.
Connect GitHub repo → Railway auto‑deploy pipeline.
Add environment variables (Telegram token, Claude API key, Adzuna/Indeed keys).
_User Profiles_
Create UserProfile model (name, age, location, education, skills).
Build onboarding flow in Telegram bot (/start → collect info).
Save profiles in DB.
_Resume Generator_
Create Resume model linked to UserProfile.
Build flow: create new resume, view existing, generate PDF/Word.
Integrate Claude API for polishing (with usage caps via UsageLog).
_Job Aggregation_
Create Job model (title, company, location, type, source, apply_link).
Set up cron job on Railway → scrape Adzuna, Indeed, government bursaries daily at 10 AM.
Normalize results into unified schema → store in DB.
Build Telegram flow: “View jobs” → filter by location/type → select job.
_Application Tracker_
Create JobApplication model linked to User + Job + Resume.
Flow: user selects job → bot asks “Which resume to attach?” → logs application.
Status updates: applied, interview, hired, rejected.
Tracker menu → shows user’s applications + statuses.
_Daily Digest_
Cron job sends digest at 10:30 AM: “Today’s new opportunities: X jobs, Y internships, Z bursaries.”
Inline buttons: View jobs, View internships, View bursaries.
_Admin Analytics (basic)_
Use Django Admin to view:
Resumes generated.
Jobs scraped.
Applications logged.
Export CSV/PDF manually for NPC reporting.
## Phase 1 OUTCOMES
By the end of Phase 1, youth can:
Create multiple resumes.
See fresh jobs daily at 10 AM.
Apply with chosen resume.
Track applications.
NPC can monitor activity via Django Admin.

## Phase 2 (6-8 weeks)
Equip youth with skills, education, and financial empowerment alongside career tools.
_Certification access_
Curated free online certificates (Google, Microsoft, Coursera, LinkedIn Learning).
Youth can browse and enroll directly from the bot.
_Soft skills training_
Modules on communication, teamwork, leadership, interview etiquette.
Completion earns badges stored in their profile.
_Bursary finder_
Daily bursary listings scraped from government portals.
Filter by field of study → apply directly.
Applications tracked in the bot.
_Financial literacy modules_
Lessons on budgeting, saving, and stipend management.
Interactive Q&A to reinforce learning.
_Stipend tracker_
Youth enter stipend amount → bot helps plan monthly budget.
Tracks % saved vs spent → builds financial discipline.
## Phase 2 OUTCOMES
Access certifications to boost employability.
Build soft skills with badges.
Apply for bursaries daily.
Learn financial literacy basics.
Track stipends and savings goals.
NPC impact now extends beyond jobs into education, bursaries, and financial empowerment — all tracked in Django Admin for reporting.

## PHASE 3 (4-6 weeks)
_Resume Metrics_
Counter widget → “Resumes Generated: 1,245 this month.”
Line chart → resumes created over time (daily/weekly trend).
Breakdown table → general CVs vs job‑specific CVs.
_Job Application Metrics_
Pie chart → job sources (Adzuna vs Indeed vs Gov).
Bar chart → application outcomes (applied, interview, hired, rejected).
Conversion rate widget → % of applications leading to interviews.
_Bursary & Financial Metrics_
Counter widget → bursaries accessed/applied.
Heatmap → bursary applications by field of study (IT, business, engineering).
Tracker panel → stipend tracker usage (active vs inactive).
_Skills & Training Metric_
Badge counter → total badges earned (soft skills, financial literacy, certifications).
Completion chart → % of users completing at least one module.
Leaderboard → top skills completed by youth.
_Youth Engagement Metrics_
DAU/WAU/MAU graph → daily, weekly, monthly active users.
Retention funnel → first‑time users vs returning users.
Geo‑map → distribution by province (Rustenburg, Gauteng, Cape Town, etc.).
_Opportunity Gap Analysis_
Bar chart → jobs available vs jobs applied per sector.
Overlay chart → bursary demand vs bursary supply.
Insights panel → “Youth in IT apply 3x more than bursaries available.”
_Reporting Flow_
Export buttons → CSV, PDF.
Auto‑report scheduler → monthly impact summary emailed to NPC board.
Example: “This month: 320 resumes, 120 bursary applications, 45 hires.”
## Phase 3 OUTCOMES
By the end of this phase, your NPC can:
Show hard numbers proving impact.
Generate funding reports automatically.
Identify opportunity gaps to guide expansion.
Build trust signals with youth, partners, and government.

## Phase 4 (3-4 weeks)
Build a community space for mentorship, inspiration, and peer support — separate from the bot’s automation.
_Content Plan_
Success stories → highlight youth who landed jobs, bursaries, or certifications.
Mentorship posts → NPC mentors share career tips, study hacks, financial advice.
Motivational content → quotes, short videos, encouragement for job seekers.
Opportunities spotlight → bursaries, internships, workshops, hackathons.
_Posting Schedule_
Daily → motivational post or opportunity spotlight.
Weekly → success story or mentor Q&A.
Monthly → impact summary (resumes generated, jobs applied, bursaries accessed).
_Engagement Tactics_
Polls → “Which skill do you want next: Excel or Communication?”
Q&A sessions → mentors answer live questions.
Peer sharing → youth post their own tips or wins.
Challenges → e.g., “Save 10% of your stipend this month.”
_Integration with Bot_
Bot handles tools and automation (resumes, jobs, bursaries, skills).
Channel handles community and mentorship (stories, guidance, inspiration).
Cross‑links: bot can push “Join channel for success stories,” channel can remind “Use bot to generate your CV.”
## Phase 4 OUTCOMES
By the end of this phase, your NPC ecosystem has:
A bot for automation and career tools.
A channel for mentorship, inspiration, and community.
Together → youth get both practical tools and emotional support, making the project holistic.

# Root project structure
npc_bot/
├── backend/                # Django backend
│   ├── manage.py
│   ├── npc_bot/            # Django project settings
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── users/              # User profiles
│   │   ├── models.py
│   │   ├── views.py
│   │   └── urls.py
│   ├── resumes/            # Resume generator
│   │   ├── models.py
│   │   ├── views.py
│   │   └── urls.py
│   ├── jobs/               # Job aggregation
│   │   ├── models.py
│   │   ├── scraper.py
│   │   ├── views.py
│   │   └── urls.py
│   ├── bursaries/          # Bursary finder
│   │   ├── models.py
│   │   ├── scraper.py
│   │   └── views.py
│   ├── skills/             # Soft skills + certifications
│   │   ├── models.py
│   │   ├── modules.py
│   │   └── views.py
│   ├── finance/            # Stipend tracker + literacy
│   │   ├── models.py
│   │   ├── tracker.py
│   │   └── views.py
│   └── analytics/          # NPC dashboards
│       ├── admin.py
│       ├── charts.py
│       └── reports.py
│
├── bot/                    # Telegram bot layer
│   ├── main.py             # Entry point
│   ├── handlers/           # Conversation flows
│   │   ├── onboarding.py
│   │   ├── resumes.py
│   │   ├── jobs.py
│   │   ├── bursaries.py
│   │   ├── skills.py
│   │   ├── finance.py
│   │   └── tracker.py
│   └── utils/              # Helpers
│       ├── api_client.py   # Connects to Django backend
│       ├── claude_client.py
│       └── keyboards.py
│
├── scripts/                # Cron jobs
│   ├── scrape_jobs.sh
│   ├── scrape_bursaries.sh
│   └── daily_digest.sh
│
├── requirements.txt
├── Procfile                # Railway deployment
├── .env                    # Secrets (Telegram token, Claude API key, DB creds)
└── README.md


