# Practice plan: Python from scratch

The course has 109 small topics. Aim for **45 to 60 minutes a day, 5 or 6 days a week**, which is usually **one or two small topics a day**. At that pace you finish in about 20 weeks. Going slower is fine; skipping topics is not.

## The daily routine

Open Git Bash in Windows Terminal and go to the repo:

```bash
cd ~/OneDrive/Desktop/"Github Repositories"/python_programs
git pull
```

Then for each small topic (example: `1_beginner/01_basics`, topic `02_variables`):

1. **Read the lesson (10 min).** Open `lessons/02_variables.py`. Read it line by line and guess what each `print` will show.
2. **Run and tinker (10 min).** Run it and compare with your guess. Change a value, run it again.

   ```bash
   python 1_beginner/01_basics/lessons/02_variables.py
   ```

3. **Solve the exercise (20 to 30 min).** Open `exercises/02_variables.py`, replace each `pass` with your own code, and run it until every line says `PASS`.

   ```bash
   python 1_beginner/01_basics/exercises/02_variables.py
   ```

4. **Compare with the solution (5 min).** Only after you have a PASS, or after 15 honest minutes of being stuck, open `solutions/02_variables.py`. If it did something differently, try to understand why.
5. **Save your progress to GitHub (2 min).**

   ```bash
   git status
   git add .
   git commit -m "Basics 02: variables"
   git push
   ```

When you finish all the small topics in a folder, do its `exercises/review_<topic>.py`, read the complete programs in its `examples/` folder, and run all the repo's tests (they should end with `OK`):

```bash
python -m unittest discover tests
```

**Rules that help:** type the code yourself (no copy and paste), try for 15 minutes before looking anything up, and when you are stuck, add `print()` lines to see what your variables hold. Extra practice files you invent go in the same `exercises/` folder, for example `exercises/my_loops_1.py`.

## Week by week

| Week | What to do |
|---|---|
| 1 | `1_beginner/01_basics` topics 01 to 06 |
| 2 | `01_basics` topics 07 to 12, then `review_basics.py` |
| 3 | `1_beginner/02_strings` topics 01 to 08, then `review_strings.py` |
| 4 | `1_beginner/03_collections` topics 01 to 05 |
| 5 | `03_collections` topics 06 to 10, `review_collections.py`, then project 1 in `3_advanced/12_projects` |
| 6 | `2_intermediate/04_functions` topics 01 to 05 |
| 7 | `04_functions` topics 06 to 10, then `review_functions.py` |
| 8 | `2_intermediate/05_algorithms` topics 01 to 05 |
| 9 | `05_algorithms` topics 06 to 10, then `review_algorithms.py` |
| 10 | `2_intermediate/06_oop` topics 01 to 06 |
| 11 | `06_oop` topics 07 to 12, then `review_oop.py` |
| 12 | `2_intermediate/07_files` topics 01 to 07, `review_files.py`, then project 2 |
| 13 | `2_intermediate/08_errors_and_modules` topics 01 to 05 |
| 14 | `08_errors_and_modules` topics 06 to 10, then `review_errors_and_modules.py` |
| 15 | `3_advanced/09_advanced_python` topics 01 to 05 |
| 16 | `09_advanced_python` topics 06 to 10 |
| 17 | `3_advanced/10_automation` topics 01 to 05 |
| 18 | `10_automation` topics 06 to 10, then `review_automation.py` |
| 19 | `3_advanced/11_testing` topics 01 to 05 |
| 20 | `11_testing` topics 06 to 10, `review_testing.py`, and write tests in `my_first_test.py` |
| 21+ | Projects 3 to 7 in `3_advanced/12_projects`, each with its own test file |

Every Sunday, re-solve one exercise from an earlier week in a new file without looking at your old answer. If it feels hard, spend the next day reviewing that topic.

## Moving on

Move to the next small topic when your exercise passes and you could explain the solution to a friend. After the course, good next steps are one area you care about: web apps (Flask or Django), data (pandas), automation with web APIs (`requests`), or contributing to open-source projects on GitHub.

## Git cheat sheet

| Command | What it does |
|---|---|
| `git status` | Shows which files you changed |
| `git add .` | Stages all changes for the next commit |
| `git commit -m "message"` | Saves a snapshot with a message |
| `git push` | Uploads your commits to GitHub |
| `git pull` | Downloads changes from GitHub (do this first each day) |
| `git log --oneline` | Lists your past commits |
| `git restore <file>` | Throws away your uncommitted changes to one file |
