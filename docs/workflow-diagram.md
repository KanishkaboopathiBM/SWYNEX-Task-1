
# SWYNEX Task 1 - Repository Workflow Diagram

## Workflow

```text
Developer
    |
    v
Create Feature Branch
(feature/data-validation)
    |
    v
Write Python Validation Code
    |
    v
Run Validation Tests
    |
    v
All Tests Passed?
    |
    +---- No ----> Fix Errors
    |                 |
    |                 v
    |            Run Tests Again
    |
    +---- Yes ---> Create Pull Request
                       |
                       v
                 Code Review
                       |
                       v
                 Merge into Main
                       |
                       v
                 Protected Release
```

## Workflow Explanation

1. Developer creates a separate feature branch.
2. Python validation code is developed in that branch.
3. Validation tests are executed.
4. If tests fail, errors are fixed and tests are repeated.
5. If tests pass, a pull request is created.
6. Changes are reviewed before merging.
7. Approved changes are merged into the protected main branch.
8. The main branch acts as the release path.
