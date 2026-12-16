# SWYNEX Task 1 - Validation Report

## 1. Input Details

- Input file: practice-data.csv
- Total records: 24
- Total fields: 5
- Programming language: Python 3.14.6

## 2. Validation Results

| Test Case | Expected Result | Observed Result | Status |
|---|---|---|---|
| Valid data | Accept valid records | 1 valid record, 0 errors | PASS |
| Duplicate Run ID | Reject duplicate ID | Duplicate run_id detected | PASS |
| Negative duration | Reject negative duration | Negative duration detected | PASS |
| Empty input | Reject empty CSV file | Empty input detected | PASS |

## 3. Original and Output Files

- Original input: data/original/practice-data.csv
- Validated output: data/output/validated-output.csv

The original input file is preserved. Valid records are written to a separate output file.

## 4. Test Execution Evidence

Command:

`python -m unittest discover -s tests -v`

Result:

- Ran 4 tests.
- All 4 tests passed.
- Final result: OK

## 5. Main Dataset Validation

Command:

`python src/validate_data.py`

Result:

- Total valid records: 24
- Total validation errors: 0
- Final status: VALIDATION SUCCESSFUL!

## 6. Conclusion

The Python validation script successfully processed all 24 practice records. All four unit tests passed, covering valid data, duplicate run_id, negative duration, and empty input validation.