from typing import Dict, List, Any, Optional
from .models import Rule
from .knowledge_base import KnowledgeBase


class InferenceEngine:
    def __init__(self, kb: KnowledgeBase):
        self.kb = kb
        self.working_memory: Dict[str, Any] = {}

    def recordAnswer(self, questionID: str, value: Any) -> None:
        self.working_memory[questionID] = value

    def checkSafety(self, userAnswers: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Immediately halts normal troubleshooting for severe pain or cramps."""
        if userAnswers.get("sharp_pain") is True:
            return {
                "alert_type": "CRITICAL_PAIN",
                "title": "STOP WORKOUT IMMEDIATELY — Safety Warning",
                "message": (
                    "You reported sharp, severe, or sudden pain. Stop the exercise immediately, "
                    "do not attempt to push through discomfort, and consult a qualified medical "
                    "professional or physical therapist for evaluation."
                ),
            }
        if userAnswers.get("muscle_cramps") is True:
            return {
                "alert_type": "MUSCLE_CRAMP",
                "title": "Pause Workout — Muscle Cramp & Hydration Protocol",
                "message": (
                    "Muscle cramps often indicate fatigue or an electrolyte/hydration imbalance. "
                    "Take a break, drink water along with an electrolyte beverage, and perform a "
                    "gentle, light stretching session before resuming training."
                ),
            }
        return None

    def evaluateRules(self, exerciseID: str, userAnswers: Dict[str, Any]) -> List[Rule]:
        self.working_memory.update(userAnswers)
        candidate_rules = self.kb.getRulesForExercise(exerciseID)
        matched = [rule for rule in candidate_rules if rule.evaluate(self.working_memory)]
        return self.resolveConflicts(matched)

    def resolveConflicts(self, matchedRules: List[Rule]) -> List[Rule]:
        """Prioritizes triggered form faults by severity descending (highest risk first)."""
        return sorted(matchedRules, key=lambda r: r.severity, reverse=True)