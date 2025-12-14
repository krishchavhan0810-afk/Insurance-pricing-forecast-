<#
PowerShell helper to run the Flask application in development.
    .\run.ps1
#>
Set-Item -Path Env:FLASK_DEBUG -Value 1
Set-Item -Path Env:MODEL_PATH -Value "models/rf_tuned.pkl"
python -m pip install -r requirements.txt
python app.py
