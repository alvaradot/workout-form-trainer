# Workout Form Troubleshooting Trainer
Rule-based multimedia expert system for diagnosing exercise form faults and providing corrective visual guidance.

## Setup & Run Locally
1. Clone the repository:
   ```bash
   git clone https://github.com/alvaradot/workout-form-trainer.git
   cd workout-form-trainer
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python app.py
   ```
4. Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Project Structure
```text
workout-form-trainer/
├── app.py                  # Flask server and API endpoints
├── data/rules.json         # Exercise questions, rules, and media mappings
├── engine/                 # Core OOP inference engine, models, and session logic
├── static/
│   ├── css/style.css       # Frontend styling
│   ├── js/app.js           # Client-side state and API calls
│   └── media/<exercise>/   # Proper form vs. common mistake images/MP4s
└── templates/index.html    # Main single-page UI
```

## Remaining Tasks
- **Vincent Zvolsky:** Add Plank, Deadlift, Bench Press, and Pull-ups to `data/rules.json` (using the Squat/Push-up format), and write Report Sections 2.3 & 4.1.
- **Thomas Speer:** Polish the layout, colors, and comparison card styling in `templates/index.html` and `static/css/style.css`, and add UI screenshots to Report Section 2.2.
- **Kayla Pena:** Add "correct" and "incorrect" form images/MP4s to `static/media/<exercise>/` matching the filenames in `data/rules.json`, and write Report Section 1.4.
- **Guilherme Carvalheira:** Run end-to-end tests across all exercise and safety paths, and write Report Sections 3.1-3.3 & 4.2.
- **Thomas Alvarado:** Report Sections 1.1–1.3 & 2.1, GitHub merges, and recording the final demo video.