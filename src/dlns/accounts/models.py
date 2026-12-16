from enum import StrEnum
from datetime import datetime

class Platform(StrEnum):
    TWITCH = "twitch"
    YOUTUBE = "youtube"

#I've put in the datatypes for each parameter so we can easily keep up with each other's implementations!
#Ik its not strictly necessary :D
#Here the discord_id is the "Discord Snowflake"
#From Google: 
#A Discord snowflake ID is a unique 64-bit number used to identify users, messages, channels, servers, roles, and other Discord resources.
class Account():
    def __init__(self, id: int, discord_id: int, discord_name: str, points: int, created_at: datetime):
        self.id = id
        self.discord_id = discord_id
        self.discord_name = discord_name
        self.points = points
        self.created_at = created_at

class PlatformLink():
    def __init__(self, account_id: int, platform: Platform, platform_user_id: str, platform_username: str, linked_at: datetime):
        self.account_id = account_id
        self.platform = platform
        self.platform_user_id = platform_user_id
        self.platform_username = platform_username
        self.linked_at = linked_at