# DataCheck

A Python tool that inspects any CSV file to find data-quality problems, such as missing values, duplicate rows, invalid ages and inconsistent spellings. It previews suggested fixes and saves a cleaned copy to a new file without changing the original.

**Status:** work in progress

## How to run

1. Install Python 3.
2. Install the requirements: `python -m pip install -r requirements.txt`
3. Open a terminal in the project folder.
4. Run `python main.py`
5. Type the path of your CSV file, or press Enter to use the sample file.
6. Type the number of the column you want to check for inconsistent spellings.
7. Choose an option from the menu: show the report, preview suggested fixes, save a cleaned copy, or save a quality report. Saved files go in the `output` folder, named after your input file.

## How to run the tests

In the project folder, run `python test_datacheck.py`

## Dashboard

DataCheck also has a web dashboard built with Streamlit. Upload a CSV file to see its quality score, duplicate rows, invalid ages and inconsistent spellings, preview the suggested fixes, and download a cleaned copy. The uploaded file is never changed.

Run it with `python -m streamlit run app.py`

## Live demo

Try the dashboard here: https://datacheck-aish.streamlit.app/

Please do not upload private or sensitive data. The app is public, and uploaded files are processed on Streamlit's servers. Use the sample files in the `sample_data` folder instead.