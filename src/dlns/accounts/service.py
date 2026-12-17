import sqlite3
from datetime import UTC, datetime

from dlns.db import accounts_repo

from . import codes
from .errors import AlreadyLinked, AlreadySignedUp, CodeExpired, CodeUsed, InvalidCode
from .models import Account, LinkCode, Platform, PlatformLink

#Arbitrary idk what this should be!
STARTING_POINTS = 100

def signup(conn: sqlite3.Connection, discord_id: int, discord_name: str, now: datetime | None = None):
    if now is None:
        now = datetime.now(UTC)

    if accounts_repo.get_account_by_discord_id(conn, discord_id) is not None:
        raise AlreadySignedUp

    #with handles the SQL commit automatically
    #As well as handling any exceptions that are raised gracefully!
    with conn:
        return accounts_repo.insert_account(conn, discord_id, discord_name, STARTING_POINTS, now)