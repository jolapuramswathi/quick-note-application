# Quick Note Application

A simple one-page note-taking app built with **Python, Flask, SQLite, HTML, CSS and JavaScript**. Notes are stored in a local SQLite database, so they remain available after the Flask server restarts.

## Features

- Create notes without reloading the page.
- View all notes, newest first.
- Flask JSON API: `GET /notes` and `POST /notes`.
- Server-side validation rejects empty or whitespace-only notes.
- SQLite database persists notes between server restarts.
- Notes are rendered as text (not HTML) to avoid interpreting user input as markup.

## Requirements

- Python 3.9 or newer
- pip

## Setup and run

1. **Clone the repository**

   ```bash
   git clone https://github.com/YOUR-USERNAME/quick-note-app.git
   cd quick-note-app
   ```

2. **Create and activate a virtual environment** (recommended)

   Windows PowerShell:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   macOS / Linux:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Flask**

   ```bash
   pip install -r requirements.txt
   ```

4. **Start the application**

   ```bash
   python app.py
   ```

5. Open **http://127.0.0.1:5000** in your browser.

The `notes.db` SQLite database and its `notes` table are created automatically the first time the app starts. Keep `notes.db` in the project directory; do not delete it if you want to keep your notes.

## API

### `GET /notes`

Returns all notes as a JSON array, newest first.

### `POST /notes`

Send JSON with a non-empty `text` value:

```bash
curl -X POST http://127.0.0.1:5000/notes \
  -H "Content-Type: application/json" \
  -d '{"text":"Remember to finish my project"}'
```

An empty or whitespace-only note receives HTTP `400` with a JSON error message.

## Quick checks

- **Persistence:** save a note, stop the server with `Ctrl+C`, run `python app.py` again, and confirm the note is still visible.
- **Empty-note validation:** run the following command. It should return HTTP `400` and `{"error":"Note cannot be empty."}`.

  ```bash
  curl -i -X POST http://127.0.0.1:5000/notes \
    -H "Content-Type: application/json" \
    -d '{"text":"   "}'
  ```

- **Fresh install:** follow the setup steps above in a new folder or on another computer.

## Screenshot

![Quick Notes application screenshot](screenshot.png)

## Project structure

```text
quick-note-app/
├── app.py
├── requirements.txt
├── README.md
├── screenshot.png
├── .gitignore
├── templates/
│   └── index.html
└── static/
    ├── app.js
    └── style.css
```

## License

This project is available under the MIT License. Add a `LICENSE` file if you want to distribute it under that license.
