class InternalServerError(Exception):
    def __init__(self, message: str = "Unable to process request at this time"):
        super().__init__(message)