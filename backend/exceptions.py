"""Custom exceptions."""


class IdeaForgeException(Exception):
    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class AIServiceException(IdeaForgeException):
    def __init__(self, message: str = "AI service unavailable"):
        super().__init__(message, status_code=503)


class ValidationException(IdeaForgeException):
    def __init__(self, message: str = "Validation failed"):
        super().__init__(message, status_code=400)
