
# Assumptions and Limitations

## Assumptions

1. The supplied practice-data.csv file is used as the original input.
2. The dataset contains 24 records and 5 fields.
3. The required fields are run_id, stage, status, duration_seconds, and version.
4. Each run_id should be unique.
5. Duration must be a valid non-negative integer.
6. Original input data must remain unchanged.
7. Valid records are saved in a separate output CSV file.

## Tools Used

- Python 3.14.6
- Visual Studio Code
- Git
- GitHub
- GitHub Actions

## Limitations

1. Validation is performed only on the supplied practice dataset.
2. The project does not connect to real production systems.
3. Automated validation checks only the rules implemented in the Python script.
4. No real customer or confidential information is used.

## Safety

Only synthetic practice data is used. No passwords, API keys, or personal information are included.
