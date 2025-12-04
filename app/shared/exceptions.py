"""Custom exceptions for the application.

This module defines custom exception classes that can be used throughout
the application for consistent error handling.
"""


class BaseAppException(Exception):
    """Base exception class for application-specific errors."""
    
    def __init__(self, message: str = "An error occurred"):
        self.message = message
        super().__init__(self.message)


class ValidationException(BaseAppException):
    """Exception raised for validation errors."""
    pass


class NotFoundError(BaseAppException):
    """Exception raised when a resource is not found."""
    pass


class ConflictError(BaseAppException):
    """Exception raised when there's a conflict with existing data."""
    pass


class AuthenticationException(BaseAppException):
    """Exception raised for authentication failures."""
    pass


class AuthorizationException(BaseAppException):
    """Exception raised for authorization failures."""
    pass
