python -m venv .venv
. .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env -ErrorAction SilentlyContinue
Write-Host "Entorno listo. Edita .env si deseas usar OpenAI." -ForegroundColor Green
