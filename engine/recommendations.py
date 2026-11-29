from typing import List, Dict, Any
from .models import Rule
from .multimedia import MultimediaManager
from .knowledge_base import KnowledgeBase


class Recommendations:
    def __init__(self, kb: KnowledgeBase, media_mgr: MultimediaManager):
        self.kb = kb
        self.media_mgr = media_mgr

    def buildReport(self, exerciseID: str, matchedRules: List[Rule]) -> Dict[str, Any]:
        exercise = self.kb.getExercise(exerciseID)
        ex_name = exercise.name if exercise else exerciseID

        if not matchedRules:
            return {
                "exercise_name": ex_name,
                "status": "NO_FAULTS_DETECTED",
                "summary": "No major form issues were detected based on your answers. Keep maintaining controlled tempo and solid bracing!",
                "diagnoses": [],
            }

        diagnoses = []
        for idx, rule in enumerate(matchedRules):
            details = rule.getCorrectionDetails()
            details["priority_rank"] = idx + 1
            details["comparison_media"] = self.media_mgr.formatComparisonView(
                rule.correct_media, rule.incorrect_media
            )
            diagnoses.append(details)

        return {
            "exercise_name": ex_name,
            "status": "FAULTS_FOUND",
            "summary": f"Identified {len(diagnoses)} form issue(s) for {ex_name}, ordered by priority.",
            "diagnoses": diagnoses,
        }

    def getFollowUpQuestions(self, exerciseID: str, unresolvedRules: List[Rule]) -> List[Dict[str, Any]]:
        """Returns follow-up questions if multiple rules fired simultaneously."""
        if len(unresolvedRules) <= 1:
            return []
        all_qs = self.kb.getQuestions(exerciseID, include_followup=True)
        return [q for q in all_qs if q.get("is_followup", False)]