from enum import StrEnum

class Platform(StrEnum):
    TWITCH = "twitch"
    YOUTUBE = "youtube"
    UNSUPPORTED = "unsupported"

    @classmethod
    def _missing_(cls, value):
        return cls.UNSUPPORTED

    
