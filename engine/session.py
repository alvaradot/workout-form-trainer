from typing import Dict, Any, Optional


class UserSession:
    def __init__(self):
        self.selected_exercise: Optional[str] = None
        self.answers: Dict[str, Any] = {}

    def setExercise(self, exerciseID: str) -> None:
        self.resetSession()
        self.selected_exercise = exerciseID

    def addResponse(self, questionID: str, answer: Any) -> None:
        self.answers[questionID] = answer

    def getSessionAnswers(self) -> Dict[str, Any]:
        return dict(self.answers)

    def resetSession(self) -> None:
        self.selected_exercise = None
        self.answers.clear()