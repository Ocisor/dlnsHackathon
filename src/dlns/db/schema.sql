CREATE TABLE IF NOT EXISTS accounts (
    id              INTEGER PRIMARY KEY,
    discord_id      INTEGER NOT NULL UNIQUE,
    discord_name    TEXT    NOT NULL,
    points          INTEGER NOT NULL CHECK (points >= 0),
    created_at      TEXT    NOT NULL
) STRICT;

CREATE TABLE IF NOT EXISTS link_codes (
    code        TEXT PRIMARY KEY,
    account_id  INTEGER NOT NULL REFERENCES accounts(id),
    created_at  TEXT NOT NULL,
    expires_at  TEXT NOT NULL,
    used_at     TEXT
) STRICT;

CREATE TABLE IF NOT EXISTS platform_links (
    account_id          INTEGER NOT NULL REFERENCES accounts(id),
    platform            TEXT NOT NULL CHECK (platform IN ('twitch', 'youtube')),
    platform_user_id    TEXT NOT NULL,
    platform_username   TEXT NOT NULL,
    linked_at           TEXT NOT NULL,

    PRIMARY KEY (platform, platform_user_id),
    UNIQUE (account_id, platform)
) STRICT;

