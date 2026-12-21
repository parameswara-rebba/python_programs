# 11 · Testing

Proving your code works: assert, unittest, mocking, doctest, pytest and test-driven development.

## How to work through this topic

Do the small topics in order. For each one:

1. **Read and run the lesson** (`lessons/`). Guess the output before you run it, then change something and run it again.
2. **Solve the exercise** (`exercises/`). Replace each `pass` with your code and run it until every line says PASS.
3. **Compare with the solution** (`solutions/`), but only after you have tried for at least 15 minutes.

```bash
python 3_advanced/11_testing/lessons/01_assert_statements.py
python 3_advanced/11_testing/exercises/01_assert_statements.py
```

## Small topics

| # | Topic | Lesson | Exercise | Solution |
|---|---|---|---|---|
| 01 | Assert statements | [lesson](lessons/01_assert_statements.py) | [exercise](exercises/01_assert_statements.py) | [solution](solutions/01_assert_statements.py) |
| 02 | Unittest basics | [lesson](lessons/02_unittest_basics.py) | [exercise](exercises/02_unittest_basics.py) | [solution](solutions/02_unittest_basics.py) |
| 03 | Assertion methods | [lesson](lessons/03_assertion_methods.py) | [exercise](exercises/03_assertion_methods.py) | [solution](solutions/03_assertion_methods.py) |
| 04 | Testing exceptions | [lesson](lessons/04_testing_exceptions.py) | [exercise](exercises/04_testing_exceptions.py) | [solution](solutions/04_testing_exceptions.py) |
| 05 | Setup and teardown | [lesson](lessons/05_setup_and_teardown.py) | [exercise](exercises/05_setup_and_teardown.py) | [solution](solutions/05_setup_and_teardown.py) |
| 06 | Testing with temp files | [lesson](lessons/06_testing_with_temp_files.py) | [exercise](exercises/06_testing_with_temp_files.py) | [solution](solutions/06_testing_with_temp_files.py) |
| 07 | Mocking | [lesson](lessons/07_mocking.py) | [exercise](exercises/07_mocking.py) | [solution](solutions/07_mocking.py) |
| 08 | Doctest | [lesson](lessons/08_doctest.py) | [exercise](exercises/08_doctest.py) | [solution](solutions/08_doctest.py) |
| 09 | pytest intro | [lesson](lessons/09_pytest_intro.py) | [exercise](exercises/09_pytest_intro.py) | [solution](solutions/09_pytest_intro.py) |
| 10 | Test driven development | [lesson](lessons/10_test_driven_development.py) | [exercise](exercises/10_test_driven_development.py) | [solution](solutions/10_test_driven_development.py) |

## When you have finished every small topic

- Do the review exercise [exercises/review_testing.py](exercises/review_testing.py), which mixes everything from this topic.
- Read [tests/test_programs.py](../../tests/test_programs.py), which tests every example program, and run `python -m unittest discover tests`.
- Write tests for one of your earlier exercise solutions in [exercises/my_first_test.py](exercises/my_first_test.py).
- Save your work: `git add .`, `git commit -m "Finished testing"`, `git push`.

Your own extra practice files go in `exercises/` too, for example `exercises/my_testing_1.py`.
