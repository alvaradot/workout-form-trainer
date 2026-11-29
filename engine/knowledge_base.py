import json
from typing import Dict, List, Optional, Any
from .models import Exercise, Rule


class KnowledgeBase:
    def __init__(self, filePath: str = "data/rules.json"):
        self.exercises: Dict[str, Exercise] = {}
        self.rules: List[Rule] = []
        self.loadRules(filePath)

    def loadRules(self, filePath: str) -> bool:
        try:
            with open(filePath, "r", encoding="utf-8") as f:
                raw_data = json.load(f)

            self.exercises = {
                ex["exercise_id"]: Exercise(ex)
                for ex in raw_data.get("exercises", [])
            }
            self.rules = [Rule(r) for r in raw_data.get("rules", [])]
            return True
        except Exception as e:
            print(f"[KnowledgeBase Error] Failed to load {filePath}: {e}")
            return False

    def getExercise(self, exerciseID: str) -> Optional[Exercise]:
        return self.exercises.get(exerciseID)

    def getAllExercises(self) -> List[Dict[str, Any]]:
        return [ex.to_dict() for ex in self.exercises.values()]

    def getQuestions(self, exerciseID: str, include_followup: bool = False) -> List[Dict[str, Any]]:
        ex = self.getExercise(exerciseID)
        if not ex:
            return []
        if include_followup:
            return ex.questions
        return [q for q in ex.questions if not q.get("is_followup", False)]

    def getRulesForExercise(self, exerciseID: str) -> List[Rule]:
        return [r for r in self.rules if r.exercise_id == exerciseID]