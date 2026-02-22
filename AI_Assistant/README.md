# Agentic AI-Based Personalized Assistant for Important Emails, Task Display, and Automated Reminders

## Project Overview
This project is a **final-year level** Python assistant that:
- Detects **important emails** (sender, keywords, unread status).
- Manages **tasks** with a SQLite database.
- Runs **automated reminders** every minute.
- Uses a **lightweight agent** style workflow to call the correct tool for each user action.

This version is now a **Streamlit web app** (runs in your browser on localhost).

## Architecture
```
AI_Assistant/
├── app.py             # Streamlit web app entry point
├── main.py            # Optional CLI entry point
├── email_agent.py     # Email fetching + important detection
├── task_manager.py    # Task CRUD with SQLite
├── reminder_agent.py  # Background scheduler and reminders
├── agent_controller.py# Rule-based agentic controller (CLI side)
├── database.py        # SQLite connection + schema
├── display.py         # Console output formatting
├── config.py          # Config and keywords
├── requirements.txt   # Dependencies
└── README.md          # Documentation
```

## How the Agentic Behavior Works
The project uses lightweight, understandable planning:
1. Detect the requested action (check emails, add/display tasks, run reminders).
2. Select the correct tool/module.
3. Execute and return output to the user.

No heavy framework (AutoGPT, LangGraph, etc.) is required.

## Email Notes
By default, the project uses **dummy emails** for a smooth demo. To use IMAP:
- Update `config.py` with real credentials.
- Set `use_dummy_emails = False` in `APP_CONFIG`.
- Use an app password if using Gmail.

## Run Locally (Web App)
1. Open terminal in project root and move into app folder:
   ```bash
   cd AI_Assistant
   ```
2. Create virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate environment:
   - Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run Streamlit app:
   ```bash
   streamlit run app.py
   ```
6. Open shown local URL in browser (usually `http://localhost:8501`).

## Features in Web UI
- **Important Email Detection**: button-based check and visual highlight.
- **Task Management**: add task form with date/time/priority.
- **Task Display**: today vs upcoming task tables.
- **Automated Reminders**: start/stop background checker + manual check button.

## Optional CLI Mode
You can still run the old terminal interface:
```bash
python main.py
```

## Sample Commands (CLI)
```
check email
add task title=ProjectDemo date=2025-01-10 time=14:00 priority=High
show tasks
start reminders
```
