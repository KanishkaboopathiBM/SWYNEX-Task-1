# SWYNEX Technologies – Internship Task 1

## Set Up Repository Workflow with Python Data Validation

### Project Overview

This project demonstrates a basic repository workflow using Git, GitHub, Python data validation, and GitHub Actions.

The objective is to validate a practice CSV dataset, maintain a feature-branch workflow, and automate validation using a CI workflow.

### Technologies Used

- Python
- Git
- GitHub
- GitHub Actions
- Visual Studio Code
- CSV

### Project Structure

```text
SWYNEX-Task-1/
├── .github/
│   └── workflows/
│       └── validation.yml
├── data/
│   ├── original/
│   │   ├── practice-data.csv
│   │   ├── data-dictionary.csv
│   │   ├── mock-input.json
│   │   └── validation-template.csv
│   └── output/
│       └── validated-output.csv
├── docs/
│   ├── workflow-diagram.md
│   ├── assumptions.md
│   └── validation-report.md
├── src/
│   └── validate_data.py
├── tests/
│   └── test_validation.py
├── .gitignore
└── README.md
```

### Validation Process

The Python validation script checks the practice dataset for:

- Required CSV columns.
- Missing values.
- Duplicate run IDs.
- Non-negative integer values in `duration_seconds`.

Valid records are written to:

`data/output/validated-output.csv`

### How to Run the Project

**1. Clone the repository**

```bash
git clone https://github.com/KanishkaboopathiBM/SWYNEX-Task-1.git
```

**2. Open the project folder**

```bash
cd SWYNEX-Task-1
```

**3. Run data validation**

```bash
python src/validate_data.py
```

**4. Run unit tests**

```bash
python -m unittest discover -s tests -v
```

### Git Branch Workflow

The project follows a feature-branch workflow:

1. `main` – Main project branch.
2. `feature/data-validation` – Development branch.
3. Changes are pushed to the feature branch.
4. A Pull Request is created to merge changes into `main`.
5. GitHub Actions runs the validation workflow.

The `main` branch is protected using a GitHub ruleset.

### GitHub Actions – CI Workflow

The workflow is configured in:

`.github/workflows/validation.yml`

It runs on pushes to `main` and feature branches, and on Pull Requests targeting `main`.

The workflow:

1. Checks out the repository.
2. Sets up Python.
3. Runs unit tests.
4. Validates the practice dataset.

### Validation Results

- Dataset records validated: 24
- Validation errors: 0
- Unit tests executed: 3
- Unit test status: Passed
- GitHub Actions latest workflow: Passed

### Assumptions and Limitations

- The project uses the supplied practice CSV dataset.
- The original input file is preserved separately from the validated output.
- The validation logic checks only the rules implemented in the Python script.
- This is a local practice project and does not connect to production systems.
- The current unit tests cover valid data, duplicate run IDs, and negative duration values.

### Project Documentation

Additional details are available in the `docs/` folder:

- `workflow-diagram.md` – Repository workflow.
- `assumptions.md` – Assumptions, tools, and limitations.
- `validation-report.md` – Validation cases and results.

### Author

GitHub: https://github.com/KanishkaboopathiBM