# """Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
# import json, re

# CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

# def load(path="data/jobs.json"):
#     with open(path) as f:
#         return json.load(f)

# def normalize_city(city):
#     c = city.strip()
#     return CITY_ALIASES.get(c, c.title())

# def min_years(experience):
#     """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
#     e = experience.lower()
#     if "fresher" in e or "intern" in e:
#         return 0
#     nums = re.findall(r"\d+", e)
#     return int(nums[-1]) if nums else None

# def is_fresher(job):
#     """A post is for freshers if it accepts 0 or 1 years."""
#     y = min_years(job["experience"])
#     return y is not None and y <= 1

# def dedupe(jobs):
#     """Remove the same post listed twice (same company + title + city)."""
#     seen, out = set(), []
#     for j in jobs:
#         k = (j["company"], j["title"], j["city"])
#         if k not in seen:
#             seen.add(k)
#             out.append(j)
#     return out

# def fresher_feed(jobs):
#     return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    if not city:
        return ""

    c = " ".join(city.strip().split())
    return CITY_ALIASES.get(c.casefold(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    if not experience:
        return None

    e = str(experience).casefold()

    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+(?:\.\d+)?", e)
    return min((float(n) for n in nums), default=None)


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience", ""))
    return y is not None and y <= 1


def _clean_url(url):
    """Remove tracking parameters before comparing URLs."""
    if not url:
        return ""

    parts = urlsplit(url.strip())

    ignored = {
        "fbclid", "gclid", "ref", "source",
    }

    query = [
        (key, value)
        for key, value in parse_qsl(parts.query, keep_blank_values=True)
        if not key.casefold().startswith("utm_")
        and key.casefold() not in ignored
    ]

    return urlunsplit((
        parts.scheme.casefold(),
        parts.netloc.casefold(),
        parts.path.rstrip("/"),
        urlencode(sorted(query)),
        ""
    ))



def dedupe(jobs):
    """Remove duplicate jobs using normalized details and canonical URLs."""
    seen_details = set()
    seen_urls = set()
    out = []

    for j in jobs:
        company = " ".join(str(j.get("company", "")).split()).casefold()
        title = " ".join(str(j.get("title", "")).split()).casefold()
        city = normalize_city(j.get("city", "")).casefold()

        details_key = (company, title, city)
        url_key = _clean_url(j.get("url", ""))

        # A duplicate is identified by matching job details OR URL.
        if details_key in seen_details:
            continue

        if url_key and url_key in seen_urls:
            continue

        seen_details.add(details_key)

        if url_key:
            seen_urls.add(url_key)

        out.append(j)

    return out



def fresher_feed(jobs):
    return [
        dict(j, city=normalize_city(j.get("city", "")))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """
    Search jobs by city and role.

    By default, only fresher-friendly jobs are returned.
    Results are sorted newest first using posted_on.
    """
    if fresher_only:
        results = fresher_feed(jobs)
    else:
        results = [
            dict(j, city=normalize_city(j.get("city", "")))
            for j in dedupe(jobs)
        ]

    if city:
        target_city = normalize_city(city).casefold()
        results = [
            j for j in results
            if normalize_city(j.get("city", "")).casefold() == target_city
        ]

    if role_contains:
        query = role_contains.strip().casefold()
        results = [
            j for j in results
            if query in str(j.get("title", "")).casefold()
        ]

    # ISO-format dates (YYYY-MM-DD) sort correctly as strings.
    results.sort(
        key=lambda j: str(j.get("posted_on") or ""),
        reverse=True
    )

    return results
