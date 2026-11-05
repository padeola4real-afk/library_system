class LibraryError(Exception):
    """Raised when a library operation cannot be completed."""

class StorageError(Exception):
    """Raised when Storage Operation cannot be completed"""

class CorruptedStorageError(StorageError):
    """Raised when stored library data is invalid or corrupted."""

