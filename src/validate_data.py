
import csv
import sys
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Input and output file paths
INPUT_FILE = BASE_DIR / "data" / "original" / "practice-data.csv"
OUTPUT_FILE = BASE_DIR / "data" / "output" / "validated-output.csv"

# Required CSV columns
REQUIRED_FIELDS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version"
]


def validate_data(input_file, output_file):

    valid_records = []
    errors = []
    seen_run_ids = set()

    try:
        with open(input_file, "r", newline="", encoding="utf-8-sig") as file:

            reader = csv.DictReader(file)

            # Check CSV headers
            if reader.fieldnames is None:
                raise ValueError("Input file is empty or has no header.")

            missing_fields = [
                field for field in REQUIRED_FIELDS
                if field not in reader.fieldnames
            ]

            if missing_fields:
                raise ValueError(
                    f"Missing required columns: {missing_fields}"
                )

            for row_number, row in enumerate(reader, start=2):

                row_errors = []

                # Check missing values
                for field in REQUIRED_FIELDS:
                    if not row.get(field) or not row[field].strip():
                        row_errors.append(f"{field} is missing")

                # Check unique run_id
                run_id = row.get("run_id", "").strip()

                if run_id:
                    if run_id in seen_run_ids:
                        row_errors.append("Duplicate run_id")
                    else:
                        seen_run_ids.add(run_id)

                # Check duration
                duration = row.get("duration_seconds", "").strip()

                if duration:
                    try:
                        duration_value = int(duration)

                        if duration_value < 0:
                            row_errors.append(
                                "Duration cannot be negative"
                            )

                    except ValueError:
                        row_errors.append(
                            "Duration must be a valid integer"
                        )

                if row_errors:
                    errors.append(
                        f"Row {row_number}: {', '.join(row_errors)}"
                    )
                else:
                    valid_records.append(row)

        # Save valid records
        OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

        with open(
            output_file, "w", newline="", encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file, fieldnames=REQUIRED_FIELDS
            )

            writer.writeheader()
            writer.writerows(valid_records)

        print(f"Total valid records: {len(valid_records)}")
        print(f"Total validation errors: {len(errors)}")

        for error in errors:
            print("ERROR:", error)

        print(f"Output saved to: {output_file}")

        return len(errors) == 0

    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"VALIDATION FAILED: {error}")
        return False


if __name__ == "__main__":

    success = validate_data(INPUT_FILE, OUTPUT_FILE)

    if not success:
        sys.exit(1)

    print("VALIDATION SUCCESSFUL!")
