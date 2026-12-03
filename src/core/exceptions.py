class AppError(Exception):
    def __init__(
            self, 
            message: str, 
            message_code: str
        ):
        self.message = message
        self.code = message_code
        super().__init__(self.message)
