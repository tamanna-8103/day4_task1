
## Design Choices
- Why pytest? Simple syntax, clear failure reports.
- Why separate app.py and test_app.py? Production code aur test code alag rakhne se readability badhti hai.
- Input Checks: Har function me TypeError / ValueError check kiya hai taaki galat input pe app crash na ho.
- Edge Cases Covered: Zero division, negative numbers, empty string, None, boundary values (90, 75, 50), float inputs.
- Coverage: >85% - pytest-cov se verify kiya.

## How to Run
pip install pytest pytest-cov
pytest -v
pytest --cov=app --cov-report=term-missing

## Test Summary
Total 30 tests - add: 5, divide: 4, is_even: 5, validate_email: 6, get_grade: 10