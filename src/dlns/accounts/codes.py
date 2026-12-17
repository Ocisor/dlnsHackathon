from datetime import datetime, timedelta
import secrets

LINK_CODE_TTL = timedelta(minutes = 10)
CODE_LENGTH = 6

#Removed characters like O and 0 that you could mix up.
ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"

def new_code() -> str:
    return ''.join(secrets.choice(ALPHABET) for i in range(CODE_LENGTH))

def normalise(rawString: str) -> str:
    return rawString.strip().upper()

#Assume code is already normalised
def is_valid_format(code: str) -> bool:
    if len(code) != CODE_LENGTH: return False
    for char in code:
        if char not in ALPHABET:
            return False
    return True

def is_expired(expires_at: datetime, now: datetime) -> bool:
    if now >= expires_at:
        return True
    return False

