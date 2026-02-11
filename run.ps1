# Activate virtualenv and run main.py
$activate = Join-Path $PSScriptRoot "venv\Scripts\Activate.ps1"
if (-Not (Test-Path $activate)) {
  Write-Error "Virtual environment not found at $activate. Create with: python -m venv venv"
  exit 1
}

# Allow script execution for this process and dot-source activation script
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process -Force
. $activate

# Run the main script using the venv python
python .\main.py
