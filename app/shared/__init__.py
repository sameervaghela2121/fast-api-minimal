"""Shared utilities package.

This package contains shared utilities and components that can be used
across different parts of the application.
"""

from .exceptions import (
    BaseAppException,
    ValidationException,
    NotFoundError,
    ConflictError,
    AuthenticationException,
    AuthorizationException,
)

__all__ = [
    "BaseAppException",
    "ValidationException",
    "NotFoundError",
    "ConflictError",
    "AuthenticationException",
    "AuthorizationException",
]
