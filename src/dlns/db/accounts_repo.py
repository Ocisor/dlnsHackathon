#Not in use yet cause im only implementing stubs
import sqlite3
from datetime import datetime

from dlns.accounts.models import Account, LinkCode, Platform, PlatformLink

def get_account_by_id(conn: sqlite3.Connection, account_id: int) -> Account | None:
    """Looks up the account (type Account) by id"""
    raise NotImplementedError

def get_account_by_discord_id(conn: sqlite3.Connection, discord_id: int) -> Account | None:
    """Looks up the accounr (type Account) by discord snowflake"""
    raise NotImplementedError

def insert_account(conn: sqlite3.Connection, discord_id: int, discord_name: str, points: int, created_at: datetime) -> Account:
    """insert the account and returns an Account with the new id"""
    raise NotImplementedError

def insert_link_code(conn: sqlite3.Connection, link_code: LinkCode) -> None:
    """store a new link code"""
    raise NotImplementedError

def get_link_code(conn: sqlite3.Connection, code: str) -> LinkCode | None:
    """returns LinkCode or None depending on the code lookup success"""
    raise NotImplementedError

def mark_code_used(conn: sqlite3.Connection, code: str, used_at: datetime) -> bool:
    """sets used_at only if the code is still unused"""
    raise NotImplementedError

def get_link(conn: sqlite3.Connection, platform: Platform, platform_user_id: str) -> PlatformLink | None:
    """find the PlatformLink for a specific chat user"""
    raise NotImplementedError

def insert_link(conn: sqlite3.Connection, link: PlatformLink) -> None:
    """Stores a new PlatformLink"""
    raise NotImplementedError

def get_link_for_account(conn, account_id: int, platform: Platform) -> PlatformLink | None:
    """Does this discord account already have a platfrom link?"""
    raise NotImplementedError
