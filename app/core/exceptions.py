from fastapi import HTTPException

class ExternalServiceException(HTTPException):
    def __init__(self, detail="External service error"):
        super().__init__(status_code=503, detail=detail)

class ResourceNotFoundException(HTTPException):
    def __init__(self, detail="Resource not found"):
        super().__init__(status_code=404, detail=detail)
