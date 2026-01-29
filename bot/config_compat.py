"""Compatibility layer to map HexUpload environment variables to the
ffmpeg module expected variables without changing main config.

Usage:
    from bot.config_compat import cfg
    cfg.get('API_ID') or cfg.API_ID
"""

import os
from types import SimpleNamespace

_env = os.environ

# Map HexUpload names to ffmpeg names
API_ID = int(_env.get('API_ID') or _env.get('TELEGRAM_API') or 0)
API_HASH = _env.get('API_HASH') or _env.get('TELEGRAM_HASH') or ''
BOT_TOKEN = _env.get('BOT_TOKEN') or _env.get('BOT_TOKEN') or ''
OWNER_ID = int(_env.get('OWNER_ID') or _env.get('OWNER_ID') or 0)

# Database
MONGO_URI = _env.get('MONGO_URI') or _env.get('DATABASE_URL') or _env.get('DATABASE') or ''

# Google Drive
GDRIVE_ENABLED = _env.get('GDRIVE_ENABLED', 'False')
GDRIVE_CREDENTIALS = _env.get('GDRIVE_CREDENTIALS')
GDRIVE_FOLDER_ID = _env.get('GDRIVE_FOLDER_ID')

# Limits
MAX_FILE_SIZE = int(_env.get('MAX_FILE_SIZE') or _env.get('TG_MAX_FILE_SIZE') or 2000)
TG_MAX_FILE_SIZE = int(_env.get('TG_MAX_FILE_SIZE') or _env.get('TG_MAX_FILE_SIZE') or 2000)
MAX_DURATION = int(_env.get('MAX_DURATION') or 7200)

cfg = SimpleNamespace(
    API_ID=API_ID,
    API_HASH=API_HASH,
    BOT_TOKEN=BOT_TOKEN,
    OWNER_ID=OWNER_ID,
    MONGO_URI=MONGO_URI,
    GDRIVE_ENABLED=GDRIVE_ENABLED,
    GDRIVE_CREDENTIALS=GDRIVE_CREDENTIALS,
    GDRIVE_FOLDER_ID=GDRIVE_FOLDER_ID,
    MAX_FILE_SIZE=MAX_FILE_SIZE,
    TG_MAX_FILE_SIZE=TG_MAX_FILE_SIZE,
    MAX_DURATION=MAX_DURATION
)

# Also export for direct import
API_ID = cfg.API_ID
API_HASH = cfg.API_HASH
BOT_TOKEN = cfg.BOT_TOKEN
OWNER_ID = cfg.OWNER_ID
MONGO_URI = cfg.MONGO_URI
