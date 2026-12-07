# Notes

- Fixed city matching so names like `bangalore` and `Bangalore` are handled correctly.
- Fixed experience parsing to pick the minimum years required.
- Updated duplicate checking to handle differences in letter case and tracking parameters in URLs.
- Added search filters for city and job title.
- Added an option to include jobs that are not meant for freshers.
- Sorted results by posting date, newest first.
- Connected the search function to a FastAPI `/jobs` endpoint.
- Added tests for the search filters and sorting.
- Kept the provided test cases unchanged.