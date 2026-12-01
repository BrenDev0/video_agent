class AppError(Exception):
    def __init__(
            self, 
            message: str, 
            message_code: str
        ):
        self.message = message
        self.code = message_code
        super().__init__(self.message)



class InternalServerError(AppError):
    def __init__(
        self, 
        message: str = "Unable to process request at this time",
        message_code: str = "internal_server_error"
    ):
        super().__init__(
            message=message,
            message_code=message_code
        )