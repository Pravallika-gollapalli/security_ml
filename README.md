### Network security projects for phishing data 

## Run the API

From the project root in PowerShell:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8001
```

Open `http://127.0.0.1:8001/docs` to access the API. Set the `PORT` environment variable to use a different port when running `app.py` directly.