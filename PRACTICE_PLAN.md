# Practice plan: Python from scratch

Aim for **45 to 60 minutes a day, 5 or 6 days a week**. Steady daily practice beats long weekend sessions. At that pace the whole path takes about 12 weeks; going slower is fine, skipping topics is not.

## The daily routine

Open Git Bash in Windows Terminal and go to the repo:

```bash
cd ~/OneDrive/Desktop/"Github Repositories"/python_programs
git pull
```

Then, every day:

1. **Read (10 min).** Open the topic's `README.md` and one program in its `examples/` folder. Read it line by line and guess what it prints.
2. **Run and tinker (10 min).** Run the example and compare with your guess. Change a number or a word, run it again.

   ```bash
   python 1_beginner/01_basics/examples/fizzbuzz.py
   ```

3. **Exercise (20 to 30 min).** Work in the topic's `exercises/` folder. Each topic has a starter file (`ex01_basics.py`, `ex02_strings.py`, ...): replace each `pass` with your code and run it until every line says `PASS`.

   ```bash
   python 1_beginner/01_basics/exercises/ex01_basics.py
   ```

   When the starter file is all PASS, make your own: rewrite an example from memory, or invent a small variation, in a new file such as `exercises/my_basics_1.py`.
4. **Check nothing broke (1 min).** From the repo root:

   ```bash
   python -m unittest discover tests
   ```

   It should end with `OK`.
5. **Save your progress to GitHub (2 min).**

   ```bash
   git status                          # see what changed
   git add .                           # stage everything
   git commit -m "Day 3: finished ex01 basics"
   git push                            # upload to GitHub
   ```

   One commit per day gives you a visible streak on your GitHub profile and a history you can look back at.

**Rules that help:** type the code yourself (no copy and paste), try for 15 minutes before looking anything up, and when you are stuck, add `print()` lines to see what your variables hold.

## Week by week

| Week | Folder | Goal by the end of the week |
|---|---|---|
| 1 | `1_beginner/01_basics` | Write loops and if/else without looking. All of `ex01_basics.py` passes. |
| 2 | `1_beginner/02_strings` | Slice and transform text. All of `ex02_strings.py` passes. |
| 3 | `1_beginner/03_collections` | Choose between a list, dict and set. All of `ex03_collections.py` passes. |
| 4 | Review + `3_advanced/11_projects` | Build project 1 (number guessing game). |
| 5 | `2_intermediate/04_functions` | Split a problem into small functions. All of `ex04_functions.py` passes. |
| 6 | `2_intermediate/05_algorithms` | Write a search and a sort yourself. All of `ex05_algorithms.py` passes. |
| 7 | `2_intermediate/06_oop` | Design a class with methods. All of `ex06_oop.py` passes. |
| 8 | `2_intermediate/07_files` | Save and load data. All of `ex07_files.py` passes. Build project 2 (to-do list). |
| 9 | `2_intermediate/08_errors_and_modules` | Handle bad input without crashing. All of `ex08_errors_and_modules.py` passes. |
| 10 | `3_advanced/09_automation` | Write a script that does a real chore for you. All of `ex09_automation.py` passes. |
| 11 | `3_advanced/10_testing` | Write tests for your own code. Finish `ex10_testing.py`. |
| 12+ | `3_advanced/11_projects` | Build projects 3 to 7, each with a test file. |

Every Sunday, re-solve one exercise from an earlier week in a new file without looking at your old answer. If it is hard, spend the next week's first day reviewing that topic.

## Moving on

Move to the next topic when you can solve the starter exercise and one exercise of your own without help. After week 12, good next steps are: virtual environments and `pip`, `pytest`, working with web APIs (`requests`), and one area you care about, such as web apps (Flask), data (pandas) or automation.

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
