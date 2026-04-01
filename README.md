
# Candidate Management API

A simple API to help recruiters add candidates, track their progress, and update their status — all without needing a database.

---

## Getting Started

**1. (Optional but recommended) Set up a virtual environment:**

```bash
python -m venv venv

# macOS/Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

**2. Install dependencies:**

```bash
pip install -r requirements.txt
```

**3. Start the server:**

```bash
python main.py
```

That's it! The API will be live at `http://localhost:8000`. If you want to explore and test the endpoints visually, head over to `http://localhost:8000/docs` — FastAPI generates an interactive UI for you automatically.

---

## What can you do with it?

### ➕ Add a new candidate
`POST /candidates`

```bash
curl -X POST http://localhost:8000/candidates \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe", "email": "john@example.com", "skill": "Python", "status": "applied"}'
```

The API will assign the candidate an ID and hand it back to you:

```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "skill": "Python",
  "status": "applied"
}
```

> **Note:** Status must be one of: `applied`, `interview`, `selected`, or `rejected`. Duplicate emails are not allowed.

---

### 📋 View all candidates
`GET /candidates`

```bash
curl http://localhost:8000/candidates
```

Want to narrow it down? Filter by status:

```bash
curl http://localhost:8000/candidates?status=interview
```

Returns a list (or an empty list if nothing matches — no errors, just `[]`).

---

### ✏️ Move a candidate to the next stage
`PUT /candidates/{id}/status`

```bash
curl -X PUT http://localhost:8000/candidates/1/status \
  -H "Content-Type: application/json" \
  -d '{"status": "interview"}'
```

Returns the full updated candidate record. If the ID doesn't exist, you'll get a clear `404` back.

---

## A few things worth knowing

- **No database** — everything lives in memory, so data resets when you restart the server. This is intentional for simplicity.
- **Validation is built in** — invalid emails, unknown statuses, and missing fields are all caught automatically.
