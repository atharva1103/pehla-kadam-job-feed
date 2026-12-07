import pytest
from jobfeed.feed import search, min_years

@pytest.fixture
def sample_jobs():
    return [
        {
            "id": "J001",
            "title": "Junior Data Analyst",
            "company": "ABC Tech",
            "city": "Pune",
            "experience": "0-2 yrs",
            "posted_on": "2026-12-01",
            "url": "https://example.com/1"
        },
        {
            "id": "J002",
            "title": "Senior Software Engineer",
            "company": "XYZ Tech",
            "city": "Pune",
            "experience": "3-5 years",
            "posted_on": "2026-12-03",
            "url": "https://example.com/2"
        },
        {
            "id": "J003",
            "title": "Frontend Developer",
            "company": "Tech Labs",
            "city": "bangalore",
            "experience": "Fresher",
            "posted_on": "2026-12-02",
            "url": "https://example.com/3"
        },
        {
            "id": "J004",
            "title": "Python Developer",
            "company": "Code Works",
            "city": "Mumbai",
            "experience": "1-3 years",
            "posted_on": "2026-11-28",
            "url": "https://example.com/4"
        }
    ]





def test_search_returns_freshers_by_default(sample_jobs):
    results = search(sample_jobs)

    assert len(results) == 3
    assert all(
        min_years(job["experience"]) <= 1
        for job in results
    )


def test_search_filters_by_city(sample_jobs):
    results = search(sample_jobs, city="PUNE")

    assert len(results) == 1
    assert results[0]["city"] == "Pune"


def test_search_supports_city_aliases(sample_jobs):
    results = search(sample_jobs, city="Bangalore")

    assert len(results) == 1
    assert results[0]["city"] == "Bengaluru"


def test_search_filters_by_role(sample_jobs):
    results = search(sample_jobs, role_contains="analyst")

    assert len(results) == 1
    assert results[0]["title"] == "Junior Data Analyst"


def test_search_includes_experienced_jobs_when_requested(sample_jobs):
    results = search(sample_jobs, fresher_only=False)

    assert len(results) == 4


def test_search_sorts_newest_first(sample_jobs):
    results = search(sample_jobs, fresher_only=False)

    dates = [job["posted_on"] for job in results]

    assert dates == sorted(dates, reverse=True)


def test_search_combines_filters(sample_jobs):
    results = search(
        sample_jobs,
        city="Pune",
        role_contains="analyst"
    )

    assert len(results) == 1
    assert results[0]["id"] == "J001"
