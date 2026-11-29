from typing import Dict, List, Any


class Exercise:
    def __init__(self, data: Dict[str, Any]):
        self.exercise_id: str = data["exercise_id"]
        self.name: str = data["name"]
        self.primary_muscles: List[str] = data.get("primary_muscles", [])
        self.description: str = data.get("description", "")
        self.common_faults: List[str] = data.get("common_faults", [])
        self.questions: List[Dict[str, Any]] = data.get("questions", [])

    def getCommonFaults(self) -> List[str]:
        return self.common_faults

    def to_dict(self) -> Dict[str, Any]:
        return {
            "exercise_id": self.exercise_id,
            "name": self.name,
            "primary_muscles": self.primary_muscles,
            "description": self.description,
            "common_faults": self.common_faults,
        }


class Rule:
    def __init__(self, data: Dict[str, Any]):
        self.rule_id: str = data["rule_id"]
        self.exercise_id: str = data["exercise_id"]
        self.severity: int = data.get("severity", 1)
        self.conditions: Dict[str, Any] = data.get("conditions", {})
        self.fault: str = data["fault"]
        self.cause: str = data["cause"]
        self.correction: str = data["correction"]
        self.correct_media: str = data.get("correct_media", "")
        self.incorrect_media: str = data.get("incorrect_media", "")

    def evaluate(self, userAnswers: Dict[str, Any]) -> bool:
        """Returns True only if all rule conditions match userAnswers."""
        if not self.conditions:
            return False
        for key, expected_val in self.conditions.items():
            if userAnswers.get(key) != expected_val:
                return False
        return True

    def getCorrectionDetails(self) -> Dict[str, Any]:
        return {
            "rule_id": self.rule_id,
            "fault": self.fault,
            "cause": self.cause,
            "correction": self.correction,
            "severity": self.severity,
            "correct_media": self.correct_media,
            "incorrect_media": self.incorrect_media,
        }