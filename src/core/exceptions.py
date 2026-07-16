"""
Custom domain exceptions for the ETL pipeline.
"""


class ETLError(Exception):
    """Base exception for ETL errors."""

    pass


class HeaderDetectionError(ETLError):
    """Raised when the header row cannot be automatically detected."""

    pass


class ValidationError(ETLError):
    """Raised when data fails validation rules."""

    pass


class DatabaseError(ETLError):
    """Raised when a database operation fails."""

    pass


class ConfigurationError(ETLError):
    """Raised when there is a configuration issue."""

    pass


class ReportGenerationError(ETLError):
    """Raised when reporting generation fails."""

    pass
