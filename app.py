from flask import Flask, render_template, request, jsonify
from engine.knowledge_base import KnowledgeBase
from engine.inference import InferenceEngine
from engine.session import UserSession
from engine.multimedia import MultimediaManager
from engine.recommendations import Recommendations

app = Flask(__name__)

kb = KnowledgeBase("data/rules.json")
engine = InferenceEngine(kb)
session_mgr = UserSession()
media_mgr = MultimediaManager("static/media")
recommender = Recommendations(kb, media_mgr)


@app.route("/")
def index():
    return render_template("index.html", exercises=kb.getAllExercises())


@app.route("/api/questions/<exercise_id>", methods=["GET"])
def get_questions(exercise_id):
    session_mgr.setExercise(exercise_id)
    exercise = kb.getExercise(exercise_id)
    if not exercise:
        return jsonify({"error": "Exercise not found"}), 404
    questions = kb.getQuestions(exercise_id, include_followup=False)
    return jsonify({
        "exercise": exercise.to_dict(),
        "questions": questions
    })


@app.route("/api/evaluate", methods=["POST"])
def evaluate():
    payload = request.get_json(force=True)
    exercise_id = payload.get("exercise_id")
    answers = payload.get("answers", {})
    followup_submitted = payload.get("followup_submitted", False)

    for q_id, val in answers.items():
        session_mgr.addResponse(q_id, val)
        engine.recordAnswer(q_id, val)

    # 1. Safety override check
    safety_alert = engine.checkSafety(session_mgr.getSessionAnswers())
    if safety_alert:
        return jsonify({"safety_alert": safety_alert})

    # 2. Evaluate rules and prioritize conflicts
    matched_rules = engine.evaluateRules(exercise_id, session_mgr.getSessionAnswers())

    # 3. Check if follow-up questions should be presented when multiple issues trigger
    if not followup_submitted and len(matched_rules) > 1:
        followups = recommender.getFollowUpQuestions(exercise_id, matched_rules)
        if followups:
            return jsonify({"needs_followup": True, "followup_questions": followups})

    # 4. Build final troubleshooting report
    report = recommender.buildReport(exercise_id, matched_rules)
    return jsonify({"report": report})


if __name__ == "__main__":
    app.run(debug=True, port=5000)