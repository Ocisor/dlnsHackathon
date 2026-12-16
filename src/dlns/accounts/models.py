from enum import StrEnum
from datetime import datetime, timedelta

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

#For Account linking i think the best approach is as follows:
#User signs up on the discord, creating a discord account under their name. 
#Then they ask the signup bot for a link code.
#The bot returns a unique code of N random characters
#The user then types a command into the chat of the account they want to link
#E.g. !link K7QM2X
#The chat scraper catches this and links the user who sent the message to the discord acc
#Using PlatformLink() above.
#Probably responds in discord what the linked account was or something idk
class LinkCode():
    def __init__(self, code: str, account_id: int, created_at: datetime, expires_at: datetime, used_at: datetime | None = None):
        self.code = code
        self.account_id = account_id
        #When the link is created and expired not the account btw
        self.created_at = created_at
        self.expires_at = expires_at
        self.used_at = used_at

