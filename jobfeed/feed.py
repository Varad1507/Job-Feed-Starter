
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
    with open(path) as f:
        return json.load(f)


def normalize_city(city):
    c = city.strip().lower()
    return CITY_ALIASES.get(c, c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()

    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def normalize_url(url):
    """Remove common tracking parameters from a job URL."""
    if not url:
        return ""

    parts = urlsplit(url.strip())

    tracking_params = {"fbclid", "gclid", "mc_cid", "mc_eid"}
    query_params = [
        (key, value)
        for key, value in parse_qsl(parts.query, keep_blank_values=True)
        if not key.lower().startswith("utm_")
        and key.lower() not in tracking_params
    ]

    query_params.sort()

    return urlunsplit((
        parts.scheme.lower(),
        parts.netloc.lower(),
        parts.path,
        urlencode(query_params),
        ""
    ))


def dedupe(jobs):
    """Remove duplicate posts using normalized company, title, city and URL."""
    seen, out = set(), []

    for j in jobs:
        k = (
            j["company"].strip().lower(),
            j["title"].strip().lower(),
            normalize_city(j["city"]).lower(),
            normalize_url(j.get("url", "")),
        )

        if k not in seen:
            seen.add(k)
            out.append(j)

    return out


def fresher_feed(jobs):
    return [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and role, then return newest posts first."""

    results = dedupe(jobs)

    results = [
        dict(job, city=normalize_city(job["city"]))
        for job in results
    ]

    if city:
        target_city = normalize_city(city).lower()
        results = [
            job for job in results
            if job["city"].lower() == target_city
        ]

    if role_contains:
        query = role_contains.strip().lower()
        results = [
            job for job in results
            if query in job["title"].lower()
        ]

    if fresher_only:
        results = [
            job for job in results
            if is_fresher(job)
        ]

    # Newest jobs first.
    results.sort(
        key=lambda job: job.get("posted_on", ""),
        reverse=True
    )

    return results
