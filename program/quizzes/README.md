# Quizzes: Importing Into Google Forms

**Teacher-only.** Every quiz CSV in this repo uses the same columns, so one Apps Script builds the Form:

`standard, outcome, dok, scenario_id, scenario, question, option_a, option_b, option_c, option_d, answer`

- `option_a` is always the correct answer and `answer` is `A`, so the CSV is its own answer key
- The script shuffles the choices in the Form, so the correct one is not always first
- 3-choice questions (UAS) leave `option_d` blank. The script skips blank options

## This week's quizzes (20 questions each)

| Course | CSV | Readable copy with key |
|---|---|---|
| Unmanned Aircraft Systems | `courses/aviation-uas/planning/week-17/quiz.csv` | `quiz.md` in the same folder |
| Video & Sound | `courses/video-and-sound/planning/week-17/quiz.csv` | `quiz.md` |
| Middle School CS | `courses/middle-school-cs/planning/week-17/quiz.csv` | `quiz.md` |

## The script

`first-two-weeks/_shared/pretests/apps-script/Code.gs` (and `appsscript.json`). Its header comment has the
full setup. Short version:

1. In your quiz spreadsheet, add a tab (for example `uas-week17`). File > Import > Upload the CSV >
   Replace current sheet. Leave "Convert text to numbers, dates, and formulas" off
2. Extensions > Apps Script. Paste `Code.gs` (first time only)
3. In `CONFIG`, set `SHEET_NAME` to the tab name, and `TARGET_FORM_ID` to an existing Form's ID, or leave it
   blank to make a new Form. Change `FORM_TITLE` and `FORM_DESCRIPTION` (they still say pretest)
4. Run `buildPretest`. The log shows the Form link
5. After students take it, `analyzeResults` writes per-standard and per-student tabs

## Making a new CSV from a quiz.md

`program/quizzes/tools/quiz_md_to_csv.py quiz.md quiz.csv meta.py`, where `meta.py` maps each question
number to its standard, outcome, and dok. It also flags any question where the correct answer is the longest
choice.
