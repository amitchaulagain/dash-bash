class SeekBotError(Exception):
    """Base exception for Seek Bot errors"""
    pass

class BrowserError(SeekBotError):
    """Browser-related errors"""
    pass

class ConfigurationError(SeekBotError):
    """Configuration-related errors"""
    pass

class ApplicationError(SeekBotError):
    """Job application-related errors"""
    pass 