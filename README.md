# Poker (local development)

This repository uses a virtual environment in `./venv` to isolate dependencies.

Quick start (PowerShell):

```powershell
# Create venv if missing (uses your default `python` on PATH)
python -m venv venv

# Activate
.\venv\Scripts\Activate.ps1

# (Optional) allow script execution for this session if blocked
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process

# Install requirements
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt

# Run the bot
python main.py
```

Run with the provided helper scripts:

- PowerShell: `.




If you accidentally run the system Python (e.g. `C:\Python312\python.exe main.py`) the script will fail to import project dependencies. Always use the venv's `python` or activate the venv first.- CMD: `run.bat`un.ps1` (activates venv and runs `main.py`)