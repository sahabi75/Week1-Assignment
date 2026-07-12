# Simple Flask API

The smallest possible backend server — two endpoints, plain JSON responses.
Built as a beginner exercise to understand the request → response loop.

## What it does

- `GET /` → returns a hello message
- `GET /api/status` → returns server status and the current time

## How to run it

1. **Install Python** (3.8 or newer) if you don't have it already.

2. **Create a virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate      # on Mac/Linux
   venv\Scripts\activate         # on Windows
   ```

3. **Install the dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the server**:
   ```bash
   python app.py
   ```

   You should see something like:
   ```
   * Running on http://127.0.0.1:3000
   ```

5. **Test it**:

   - In your browser, visit:
     - http://127.0.0.1:3000/
     - http://127.0.0.1:3000/api/status

   - Or with `curl` in a terminal:
     ```bash
     curl http://127.0.0.1:3000/
     curl http://127.0.0.1:3000/api/status
     ```

## Example responses

`GET /`
```json
{ "message": "Hello, world!" }
```

`GET /api/status`
```json
{ "status": "ok", "time": "2026-07-12T10:30:00.123456" }
```