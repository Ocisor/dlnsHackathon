from datetime import datetime, timedelta
import secrets

LINK_CODE_TTL = timedelta(minutes = 10)
CODE_LENGTH = 6

#Removed characters like O and 0 that you could mix up.
ALPHABET = "abcdefghjkmnpqrstuvwxyzABCDEFGHJKMNPQRSTUVWXYZ23456789"

def new_code()