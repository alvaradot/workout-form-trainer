# Workout Form Troubleshooting Trainer
Rule-based multimedia expert system for diagnosing exercise form faults and providing corrective visual guidance.

## Team Members
* **Thomas Alvarado** (Group Leader)
* **Guilherme Beltrao Carvalheira**
* **Kayla Pena**
* **Thomas Speer**
* **Vincent Zvolsky**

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