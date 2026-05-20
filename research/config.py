"""Listening configuration. Edit freely between runs."""

# Horizontal subreddits — broad professional / business-owner communities
HORIZONTAL_SUBREDDITS = [
    "Entrepreneur",
    "smallbusiness",
    "SaaS",
    "sales",
    "marketing",
    "consulting",
    "freelance",
    "sidehustle",
    "digitalmarketing",
    "EntrepreneurRideAlong",
    "agency",
    "PPC",
    "SEO",
    "AskMarketing",
    "Sales",
    "indiehackers",
]

# Vertical subreddits — specific professions / business types
VERTICAL_SUBREDDITS = [
    "Dentistry",
    "LawFirm",
    "Lawyertalk",
    "medicine",
    "PrivatePractice",
    "RealEstate",
    "realtors",
    "Accounting",
    "CPA",
    "financialadvisors",
    "AgencyOwners",
    "Plumbing",
    "HVAC",
    "Construction",
    "Etsy",
    "Shopify",
    "ecommerce",
    "restaurateur",
    "AiForSmallBusiness",
    "AIforEntrepreneurs",
    "CommercialRealEstate",
    "RealEstateWholesaling",
    "automation",
    "AI_India",
    "b2b_sales",
]

SUBREDDITS = HORIZONTAL_SUBREDDITS + VERTICAL_SUBREDDITS

# Course-platform-specific communities (for negative-review hunt)
COURSE_SUBREDDITS = [
    "Udemy",
    "coursera",
    "Coursera",
    "edX",
    "LinkedInLearning",
    "OnlineLearning",
    "learnprogramming",
    "learnmachinelearning",
    "cscareerquestions",
    "AskComputerScience",
]

# Course-specific queries — name the platform, surface the complaint
COURSE_QUERIES = [
    "Coursera review",
    "Coursera outdated",
    "Coursera AI course",
    "Coursera waste",
    "Coursera refund",
    "Udemy review",
    "Udemy outdated",
    "Udemy AI course",
    "Udemy refund",
    "edX waste",
    "edX outdated",
    "LinkedIn Learning review",
    "DataCamp review",
    "DeepLearning.AI review",
    "Maven cohort review",
    "Maven outdated",
    "course was outdated",
    "course didn't help me",
    "couldn't apply the course",
    "AI course refund",
    "AI course waste of money",
    "1 star course",
]

# Search queries — the phrases real people use when they're stuck
SEARCH_QUERIES = [
    "apply AI",
    "applying AI to my business",
    "ChatGPT for my business",
    "ChatGPT didn't work",
    "learn AI",
    "AI course waste",
    "AI mentor",
    "AI coach",
    "AI consultant",
    "wasted on AI course",
    "AI for lead generation",
    "AI marketing failed",
    "falling behind AI",
    "imposter AI",
    "AI overwhelm",
    "where to start AI",
]

# Hacker News — wider, more technical
HN_QUERIES = [
    "AI mentorship",
    "applying AI to small business",
    "AI consulting waste",
    "AI course refund",
    "ChatGPT not enough",
    "AI for solopreneurs",
    "AI guru scam",
]

# Knobs
LIMIT_PER_QUERY = 50      # posts to pull per (subreddit, query) pair (filtered after)
TIME_FILTER = "year"      # Reddit's coarse filter ('year'|'month'|'week'|'all') — we post-filter with LOOKBACK_DAYS
SORT = "new"              # 'new' = freshest first, 'relevance' = topic match. 'new' + post-filter = best for recency.
LOOKBACK_DAYS = 90        # HARD CAP — drop posts older than this in both scrapers
RATE_LIMIT_SECONDS = 5    # politeness delay — Reddit anon limit is ~60/min, 5s = 12/min, safe headroom
USER_AGENT = "IlluminAIry-Research/0.1 (founder research, contact: zajicek.brianna@gmail.com)"

# Claude analyzer
ANALYZER_MODEL = "claude-haiku-4-5-20251001"
ANALYZER_MAX_TOKENS = 800
