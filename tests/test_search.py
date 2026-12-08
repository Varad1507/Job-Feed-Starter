from jobfeed.feed import search

def sample_jobs():
    return [
        {
            "id": "1",
            "title": "Data Analyst",
            "company": "Acme",
            "city": "PUNE",
            "experience": "0-2 yrs",
            "posted_on": "2026-11-13",
            "url": "https://example.com/1"
        },
        {
            "id": "2",
            "title": "Senior Analyst",
            "company": "Beta",
            "city": "Pune",
            "experience": "5 years",
            "posted_on": "2026-11-20",
            "url": "https://example.com/2"
        },
        {
            "id": "3",
            "title": "Python Developer",
            "company": "Gamma",
            "city": "Mumbai",
            "experience": "Fresher",
            "posted_on": "2026-11-25",
            "url": "https://example.com/3"
        }
    ]


def test_search_by_city():
    result = search(sample_jobs(), city="pune")
    assert len(result) == 1
    assert result[0]["city"] == "Pune"


def test_search_by_role():
    result = search(sample_jobs(), role_contains="analyst")
    assert len(result) == 1
    assert result[0]["title"] == "Data Analyst"


def test_search_includes_experienced_jobs_when_requested():
    result = search(sample_jobs(), fresher_only=False)
    assert len(result) == 3


def test_search_sorts_newest_first():
    result = search(sample_jobs(), fresher_only=False)
    dates = [job["posted_on"] for job in result]
    assert dates == sorted(dates, reverse=True)
