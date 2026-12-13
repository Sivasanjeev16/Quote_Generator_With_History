# Quote Generator with History

A Flask application that fetches random quotes from DummyJSON, displays the latest quote, and stores unique quotes in SQLite history.

## Features
- Fetches quotes from `https://dummyjson.com/quotes/random` through the Flask backend.
- Uses Python `requests` with an 8-second timeout.
- Saves quote text, author, and fetched timestamp in SQLite.
- Displays the latest 10 saved quotes.
- Prevents duplicate quote text using a database `UNIQUE` constraint and `INSERT OR IGNORE`.
- Shows a friendly message if the API fails; the page and saved history remain available.
- Includes automated tests.

## Requirements
Python 3.9+ and an internet connection to fetch quotes.

## Setup and run (Windows PowerShell)
```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
py app.py
```
Open http://127.0.0.1:5000.

## Run tests
```powershell
py -m unittest discover -s tests -v
```

## Database
`quotes.db` is created automatically. It persists history after restart and is excluded from GitHub. The quote text is unique, so duplicate quotes are not inserted.

## Screenshot
Run the app, open it in your browser, take a screenshot, and save it in this folder as `screenshot.png`. Then add this Markdown to show it on GitHub:
```markdown
![Quote Generator screenshot](screenshot.png)
```

## GitHub upload
Create a **public** repository named `Quote_Generator_With_History`, then run:
```powershell
git init
git add .
git commit -m "Complete Quote Generator with History"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/Quote_Generator_With_History.git
git push -u origin main
```
Replace `YOUR_USERNAME` with your GitHub username.
