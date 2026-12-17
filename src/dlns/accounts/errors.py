#General file for custom exceptions
#Side note I keep typing // for comments and it is frustrating. I hate Python

#Used to categorise these errors as Account based errors.
class AccountError(Exception):
    """Base class for each account error!"""

class AlreadySignedUp(AccountError):
    """This account has already signed up."""
class InvalidCode(AccountError):
    """The code entered is not valid."""
class CodeExpired(AccountError):
    """The code was found, but has expired."""
class CodeUsed(AccountError):
    """The code was found, but has already been used."""
class AlreadyLinked(AccountError):
    """This platform user is already linked to a discord account."""
class AccountAlreadyHasDifferentLink(AccountError):
    """This discord account already has a different platform link established."""
    