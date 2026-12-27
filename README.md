# DataCheck

A Python tool that inspects any CSV file to find data-quality problems, such as missing values, duplicate rows, invalid ages and inconsistent spellings. It previews suggested fixes and saves a cleaned copy to a new file without changing the original.

**Status:** Version 1.0, working and live

## How to run

1. Install Python 3.
2. Install the requirements: `python -m pip install -r requirements.txt`
3. Open a terminal in the project folder.
4. Run `python main.py`
5. Type the path of your CSV file, or press Enter to use the sample file.
6. Type the number of the column you want to check for inconsistent spellings.
7. Choose an option from the menu: show the report, preview suggested fixes, save a cleaned copy, or save a quality report. Saved files go in the `output` folder, named after your input file.

## How to run the tests

In the project folder, run these three commands:

`python test_datacheck.py`
`python test_pandas_checks.py`
`python test_app.py`

## Dashboard

DataCheck also has a web dashboard built with Streamlit. Upload a CSV file to see its quality score, duplicate rows, invalid ages and inconsistent spellings, preview the suggested fixes, and download a cleaned copy. The uploaded file is never changed.

Run it with `python -m streamlit run app.py`

## Live demo

Try the dashboard here: https://datacheck-aish.streamlit.app/

Please do not upload private or sensitive data. The app is public, and uploaded files are processed on Streamlit's servers. Use the sample files in the `sample_data` folder instead.

## Screenshots

**1. Choose a sample file or upload your own**

![Choosing a sample file](screenshots/01-choose-sample.png)

**2. See the quality score and missing values**

![Quality score and missing values chart](screenshots/02-quality-score.png)

**3. Problems found, with line numbers that match the file**

![Duplicates and invalid ages](screenshots/03-problems-found.png)

**4. Spot the same value written in different ways**

![Inconsistent spellings](screenshots/04-inconsistent-spellings.png)

**5. Preview the fixes, then download the cleaned file**

![Suggested fixes and preview](screenshots/05-fixes-preview.png)

## How it works

DataCheck reads a CSV file as text, trims extra spaces, and runs these checks:

- **Missing values:** counts empty cells in each column, including cells that contain only spaces.
- **Duplicate rows:** finds rows that repeat, ignoring spaces and capital letters.
- **Invalid ages:** flags ages that are not whole numbers or fall outside 0 to 120.
- **Inconsistent spellings:** finds the same value written in different ways, such as Mumbai, MUMBAI and mumbai.

It then suggests the most common spelling as the fix, previews every change with its line number, and saves a cleaned copy. The original file is never changed.

## Project structure

- `main.py`: the text menu version, written with plain Python functions
- `pandas_checks.py`: the same checks rebuilt with Pandas
- `app.py`: the Streamlit dashboard
- `test_datacheck.py`, `test_pandas_checks.py` and `test_app.py`: automatic tests. The second checks that the Pandas versions give the same answers as the plain Python ones, and the third checks that the dashboard page opens and shows the right scores for the sample files.
- `sample_data/`: sample files with deliberate problems
- `output/`: examples of cleaned files and reports

## What I learned

I built DataCheck while learning Python, so most of what I learned came from bugs.

- **Returning the right thing.** A function that builds a list should return that list, not a helper variable. I once returned a counter by mistake and my loop crashed with `'int' object is not iterable`.
- **Small mix-ups cause big errors.** `.append()` adds an item and returns nothing, while `.index()` finds a position. Mixing them up gave me a `None` where I expected a number. A loop variable also keeps its last value after the loop ends, which put counts under the wrong column.
- **Tests can be wrong too.** When a test failed, I learned to ask whether the code or my expected answer was wrong. I also wrote comparison tests that run my own functions and the Pandas versions on the same file, which showed that plain Pandas counted a space-only cell as a value until I trimmed the data.
- **Test with data you did not design for.** Running DataCheck on a second file exposed assumptions in my code: the cleaned file always had the same name, and it overwrote the first one.
- **Git needs saved files.** I once committed a README that I had not saved, so only its first line reached GitHub. Now I save, run the tests, and check `git status` before every commit.
- **Design for someone who has never seen the code.** Someone opening the dashboard may not know Python, CSV files or data cleaning, and may have no files to try. So it opens with built-in sample files, uses plain messages like "No duplicate rows found," shows readable tables instead of raw code-like dictionaries, and gives line numbers that match the file. The goal is that anyone can open it, understand what it found, and use it without help.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.