# AutoSchedule — Automated College Timetable Generator
### CS-251 Design and Analysis of Algorithms
**Team:** Abdullah Ahmed (503939) · Abdul Basit Nikray (534531) · Farhan Sajid (504286)

---

## Project Overview

A full-stack web app that automatically generates conflict-free college timetables using **Graph Coloring** and the **DSatur heuristic**.

### Algorithm
- Each class session → node in conflict graph
- Shared teacher/room/student group → conflict edge
- Time slots → graph colors
- DSatur (Degree of Saturation) ordering assigns time slots greedily
- Labs and double periods scheduled first (hard constraint priority)

### Complexity
| Phase | Complexity |
|---|---|
| Graph construction | O(n²) |
| DSatur ordering | O(V log V) |
| Greedy coloring | O(V + E) |
| **Overall** | **O(n²)** |

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React 18, React Router v6 |
| Backend | Python Flask |
| Algorithm | Pure Python (no external graph lib needed) |
| Styling | Custom CSS (dark theme) |

---

## How to Run

> You need **Python 3.8+** and **Node.js 16+** installed.

### Terminal 1 — Backend (Flask)

```bash
cd timetable-app/backend
pip install -r requirements.txt
python app.py
```

Flask will start on → **http://localhost:5000**

### Terminal 2 — Frontend (React)

```bash
cd timetable-app/frontend
npm install
npm start
```

React will open automatically → **http://localhost:3000**

> The React app proxies `/api/*` requests to Flask on port 5000 automatically.

---

## Project Structure

```
timetable-app/
├── backend/
│   ├── app.py                      # Flask entry point
│   ├── requirements.txt
│   ├── algorithms/
│   │   └── graph_coloring.py       # Core DSatur algorithm
│   └── routes/
│       ├── timetable.py            # /api/timetable/generate, /validate
│       └── data.py                 # /api/data/defaults
│
└── frontend/
    ├── package.json
    ├── public/index.html
    └── src/
        ├── App.js                  # Layout + routing
        ├── index.js
        ├── index.css
        ├── context/
        │   └── TimetableContext.js # Global state
        └── pages/
            ├── HomePage.js         # Landing + overview
            ├── ConfigurePage.js    # Data input form
            ├── TimetablePage.js    # Visual timetable grid
            └── AlgorithmPage.js    # Algorithm trace + complexity
```

---

## API Endpoints

### `POST /api/timetable/generate`
Generate a conflict-free timetable.

**Body:**
```json
{
  "courses": [
    { "name": "Data Structures", "teacher": "Dr. Ahmed",
      "student_group": "SE-15A", "lectures_per_week": 3, "has_lab": true }
  ],
  "rooms": [{ "name": "Room-101", "capacity": 40, "type": "Lecture" }],
  "time_slots": ["Mon-08:00", "Mon-09:00", ...],
  "student_groups": ["SE-15A"]
}
```

**Response:** Timetable grid + algorithm stats + DSatur step trace.

### `POST /api/timetable/validate`
Validate any timetable for conflicts.

### `GET /api/data/defaults`
Load sample college dataset (8 courses, 5 teachers, 5 rooms).

---

## Usage

1. Open **http://localhost:3000**
2. Click **Configure** in the sidebar
3. Click **Load Sample Data** to auto-fill with a realistic dataset OR enter your own
4. Click **Generate Timetable**
5. View the color-coded weekly grid on the **Timetable** page
6. See the DSatur execution trace on the **Algorithm** page
7. Export to JSON using the **Export** button
