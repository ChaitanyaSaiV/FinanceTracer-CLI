class FinanceTrackerError(Exception):
    """Base class for all finance-tracker errors.
 
    Callers who want to catch ANY error from this library
    can do: except FinanceTrackerError:
    """
    pass
 
 
class InvalidAmountError(FinanceTrackerError):
    """Raised when an expense amount is invalid (negative, zero, or non-numeric)."""
    pass
 
 
class InvalidCategoryError(FinanceTrackerError):
    """Raised when a category string doesn't match any valid Category."""
    pass
 
 
class ExpenseNotFoundError(FinanceTrackerError):
    """Raised when a lookup for a specific expense finds nothing."""
    pass
 
 
class RepositoryError(FinanceTrackerError):
    """Raised when the repository (storage layer) fails.
 
    Wraps underlying IOError, JSONDecodeError, etc. so callers
    only need to catch RepositoryError.
    """
    pass