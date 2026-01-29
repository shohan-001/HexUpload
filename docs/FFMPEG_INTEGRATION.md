# FFmpeg Integration (ffmpeg-integration branch)

This branch adds the FFmpeg-powered video processing features from the `ffmpeg-video-bot` project into HexUpload under a non-invasive integration. The integration provides a reusable `bot/ffmpeg` package and a small `bot/handlers/ffmpeg_bridge.py` which exposes a `register_handlers(client)` function.

Important notes
- This branch does not modify the existing HexUpload startup flow. To enable ffmpeg handlers, edit your bot startup (for example in `bot/__init__.py` or your main entrypoint) and call:

```python
from bot.handlers.ffmpeg_bridge import register_handlers
register_handlers(app)  # where `app` is your pyrogram Client instance
```

- Config compatibility is provided by `bot/config_compat.py`. The ffmpeg modules will try to read environment variables commonly used by HexUpload (e.g., `TELEGRAM_API`, `TELEGRAM_HASH`, `DATABASE_URL`) and expose them under the names expected by the ffmpeg modules.

- Google Drive and MongoDB usage will reuse your existing configuration. No credentials are committed.

Testing locally
1. Checkout branch:
   git fetch origin
   git checkout ffmpeg-integration

2. Install dependencies (merge into your environment):
   pip3 install -r requirements.txt

3. Run bot locally with a test config.env and a test bot token (or mock). After start, the `vinfo` command will be available once you call `register_handlers(app)` in the bot startup.

Heroku deployment (safe approach)
- Create a separate Heroku app for testing and deploy branch `ffmpeg-integration` there. Do not deploy to production app.

Next steps (I will perform after your review):
- Add more ffmpeg features into a registerable handlers module (encode/convert/trim/merge/metadata/extract). Currently the bridge provides the foundational pieces and `get_video_info` usage example.
- Add smoke tests and CI if desired.
