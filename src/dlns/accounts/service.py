import sqlite3
from datetime import UTC, datetime

from dlns.db import accounts_repo

from . import codes
from .errors import AlreadyLinked, AlreadySignedUp, CodeExpired, CodeUsed, InvalidCode, AccountAlreadyHasDifferentLink
from .models import Account, LinkCode, Platform, PlatformLink

#Arbitrary idk what this should be!
STARTING_POINTS = 100

def signup(conn: sqlite3.Connection, discord_id: int, discord_name: str, now: datetime | None = None) -> Account:
    if now is None:
        now = datetime.now(UTC)

    if accounts_repo.get_account_by_discord_id(conn, discord_id) is not None:
        raise AlreadySignedUp

    #with handles the SQL commit automatically
    #As well as handling any exceptions that are raised gracefully!
    with conn:
        return accounts_repo.insert_account(conn, discord_id, discord_name, STARTING_POINTS, now)


def create_link_code(conn: sqlite3.Connection, account_id: int, now: datetime | None = None) -> LinkCode:
    if not now: now = datetime.now(UTC)
    new_code = LinkCode(codes.new_code(), account_id, now, now + codes.LINK_CODE_TTL, None)
    with conn:
        accounts_repo.insert_link_code(conn, new_code)
    return new_code

#Im going to stop putting conn: sqlite3 blah blah blah
def redeem_link_code(conn, code: str, platform: Platform, platform_user_id: str, platform_username: str, now: datetime | None = None) -> tuple[Account, PlatformLink]:
    if not now: now = datetime.now(UTC)
    code = codes.normalise(code)
    if not codes.is_valid_format(code): raise InvalidCode
    link_code = accounts_repo.get_link_code(conn, code)
    if not link_code: raise InvalidCode
    if link_code.used_at: raise CodeUsed
    if codes.is_expired(link_code.expires_at, now): raise CodeExpired
    if accounts_repo.get_link(conn, platform, platform_user_id): raise AlreadyLinked
    platform_link = PlatformLink(link_code.account_id, platform, platform_user_id, platform_username, now)
    if not accounts_repo.get_link_for_account(conn, platform_link.account_id, platform): raise AccountAlreadyHasDifferentLink

    with conn:
        if not accounts_repo.mark_code_used(conn, code, now): raise CodeUsed
        accounts_repo.insert_link(conn, platform_link)

    account = accounts_repo.get_account_by_id(conn, link_code.account_id)

    return account, platform_link

#Imma start adding return types to functions because its getting confusing when I'm looking back.
#This function specifically is a helper so i dont have to keep importing database files. Just account.
def get_account_by_discord(conn, discord_id: int) -> Account | None:
    return accounts_repo.get_account_by_discord_id(conn, discord_id)

def get_account_by_platform(conn, platform: Platform, platform_user_id: str) -> Account | None:
    link = accounts_repo.get_link(conn, platform, platform_user_id)
    if not link: return None
    return accounts_repo.get_account_by_id(conn, link.account_id)
