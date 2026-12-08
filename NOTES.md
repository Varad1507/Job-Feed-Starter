# Implementation Notes

- Fixed case-sensitive city alias normalization.
- Fixed experience parsing to select the minimum accepted years.
- Improved duplicate detection using normalized company, title, city and URL.
- Removed URL tracking parameters during duplicate comparison.
- Added search filtering by city and job title.
- Added optional fresher-only filtering.
- Added a GET /jobs HTTP API with newest-first sorting.
- Used Python's built-in HTTP server; no external framework required.
