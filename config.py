import re
import sys

from os import getenv
from pyrogram import filters
from dotenv import load_dotenv

load_dotenv()

API_ID = 25161939
API_HASH = "286938a24896ad6063dbe8c0bfaad607"

BOT_TOKEN = "7001992976:AAFI-LTzvA3M4KSPQhd1VE27COmc_ONaQc4"

MONGO_DB_URI = "mongodb+srv://Kivimusic:Kivimusic@kivi.ncxpnzh.mongodb.net/?retryWrites=true&w=majority"

DB_NAME = getenv("DB_NAME", "RiruruMusic")

DURATION_LIMIT_MIN = int(getenv("DURATION_LIMIT", "100"))

SONG_DOWNLOAD_DURATION = int(getenv("SONG_DOWNLOAD_DURATION_LIMIT", "60"))

LOG_GROUP_ID = -1002091728147

OWNER_ID = 5730814680

UPSTREAM_REPO = getenv("UPSTREAM_REPO", "https://github.com/ShauryaTeam/Levena")
UPSTREAM_BRANCH = getenv("UPSTREAM_BRANCH", "main")

GIT_TOKEN = getenv("GIT_TOKEN", "cutepagal")

SUPPORT_GROUP = getenv("SUPPORT_GROUP", "Hey_Villa")

if SUPPORT_GROUP.startswith("@"):
    SUPPORT_GROUP = SUPPORT_GROUP[1:]
elif "t.me/" in SUPPORT_GROUP:
    try:
        SUPPORT_GROUP = SUPPORT_GROUP.split("t.me/")[1]
    except:
        SUPPORT_GROUP = "Hey_Villa"

AUTO_LEAVING_ASSISTANT = getenv("AUTO_LEAVING_ASSISTANT", "True")

AUTO_LEAVE_ASSISTANT_TIME = int(getenv("ASSISTANT_LEAVE_TIME", "46800"))

AUTO_DOWNLOADS_CLEAR = getenv("AUTO_DOWNLOADS_CLEAR", "True")

YOUTUBE_DOWNLOAD_EDIT_SLEEP = int(getenv("YOUTUBE_EDIT_SLEEP", "5"))

TELEGRAM_DOWNLOAD_EDIT_SLEEP = int(getenv("TELEGRAM_EDIT_SLEEP", "6"))

SPOTIFY_CLIENT_ID = getenv("SPOTIFY_CLIENT_ID", "a6a6b3e1e87f4ecba5812546a2e7823c")
SPOTIFY_CLIENT_SECRET = getenv("SPOTIFY_CLIENT_SECRET", "f9cfe99001804cbfa63d66833a7eba43")

VIDEO_STREAM_LIMIT = int(getenv("VIDEO_STREAM_LIMIT", "15"))

SERVER_PLAYLIST_LIMIT = int(getenv("SERVER_PLAYLIST_LIMIT", "50"))

PLAYLIST_FETCH_LIMIT = int(getenv("PLAYLIST_FETCH_LIMIT", "50"))

CLEANMODE_DELETE_MINS = int(getenv("CLEANMODE_MINS", "13"))

# https://www.gbmb.org/mb-to-bytes
TG_AUDIO_FILESIZE_LIMIT = int(getenv("TG_AUDIO_FILESIZE_LIMIT", "104857600"))
TG_VIDEO_FILESIZE_LIMIT = int(getenv("TG_VIDEO_FILESIZE_LIMIT", "1073741824"))

STRING1 = "BQGnYxwAVTyLDzk3V4C-SPb6IpIFAHN0rw-E4qCzFiKwrDqJ_mlH9qFie7DRUoZxy3a1BzgLjzhZn4o_C8oaI1Cq-Go4JIjRDvaL6G9x5zJYFGnR33TLntXV5ys_po6l4uFqUEwLxcQLUitGx7XZB_h0chSc4wBQq7PYE7-HzPCnxZkjl5aRCNHv3j8YSvQZEtFbfCADJJwEVU8FQMB-P1cBjHLdV1q2S89JYevh0__s7sWX5DZpNA49EpW4jHjvt_bOQYSrnX9b3UALCIqcBJIpzIh2hT4MqmQgIXCnFbQGmzhIzbsa4DA92aUboTGqtWAXy9ArIj9o-utRQjQMgrIXYvApwgAAAAGouwz2AA"
STRING2 = getenv("STRING_SESSION2", None)
STRING3 = getenv("STRING_SESSION3", None)
STRING4 = getenv("STRING_SESSION4", None)
STRING5 = getenv("STRING_SESSION5", None)

BANNED_USERS = filters.user()
YTDOWNLOADER = 1
LOG = 2
DEV = 5730814680
LOG_FILE_NAME = "AltLogs.txt"

adminlist = {}
lyrical = {}
chatstats = {}
userstats = {}
clean = {}
autoclean = []
db = {}

START_IMG_URL = getenv("START_IMG_URL", "https://graph.org/file/3cdec83d82065a323d6fb.jpg")

PLAYLIST_IMG_URL = getenv("PLAYLIST_IMG_URL", "https://graph.org/file/3cdec83d82065a323d6fb.jpg")

STATS_IMG_URL = getenv("STATS_IMG_URL", "https://graph.org/file/3cdec83d82065a323d6fb.jpg")

TELEGRAM_AUDIO_URL = getenv("TELEGRAM_AUDIO_URL", "https://te.legra.ph/file/a44ac871100a1aabb360f.jpg")

TELEGRAM_VIDEO_URL = getenv("TELEGRAM_VIDEO_URL", "https://te.legra.ph/file/a44ac871100a1aabb360f.jpg")

STREAM_IMG_URL = getenv("STREAM_IMG_URL", "https://te.legra.ph/file/a44ac871100a1aabb360f.jpg")

YOUTUBE_IMG_URL = getenv("YOUTUBE_IMG_URL", "https://te.legra.ph/file/a44ac871100a1aabb360f.jpg")

SPOTIFY_ARTIST_IMG_URL = getenv("SPOTIFY_ARTIST_IMG_URL", "https://te.legra.ph/file/a44ac871100a1aabb360f.jpg")

SPOTIFY_ALBUM_IMG_URL = getenv("SPOTIFY_ALBUM_IMG_URL", "https://te.legra.ph/file/a44ac871100a1aabb360f.jpg")

def time_to_seconds(time):
    return sum(
        int(x) * 60**i
        for i, x in enumerate(reversed(str(time).split(":")))
    )

DURATION_LIMIT = int(time_to_seconds(f"{DURATION_LIMIT_MIN}:00"))
SONG_DOWNLOAD_DURATION_LIMIT = int(time_to_seconds(f"{SONG_DOWNLOAD_DURATION}:00"))

if UPSTREAM_REPO:
    if not re.match("(?:http|https)://", UPSTREAM_REPO):
        print("[ERROR] - Your UPSTREAM_REPO url is wrong. Please ensure that it starts with https://")
        sys.exit()

if PLAYLIST_IMG_URL:
    if PLAYLIST_IMG_URL != "RiruruMusic/assets/Playlist.jpeg":
        if not re.match("(?:http|https)://", PLAYLIST_IMG_URL):
            print("[ERROR] - Your PLAYLIST_IMG_URL url is wrong. Please ensure that it starts with https://")
            sys.exit()

if STATS_IMG_URL:
    if STATS_IMG_URL != "RiruruMusic/assets/Stats.jpeg":
        if not re.match("(?:http|https)://", STATS_IMG_URL):
            print("[ERROR] - Your STATS_IMG_URL url is wrong. Please ensure that it starts with https://")
            sys.exit()

if TELEGRAM_AUDIO_URL:
    if TELEGRAM_AUDIO_URL != "RiruruMusic/assets/Audio.jpeg":
        if not re.match("(?:http|https)://", TELEGRAM_AUDIO_URL):
            print("[ERROR] - Your TELEGRAM_AUDIO_URL url is wrong. Please ensure that it starts with https://")
            sys.exit()

if STREAM_IMG_URL:
    if STREAM_IMG_URL != "RiruruMusic/assets/Stream.jpeg":
        if not re.match("(?:http|https)://", STREAM_IMG_URL):
            print("[ERROR] - Your STREAM_IMG_URL url is wrong. Please ensure that it starts with https://")
            sys.exit()

if YOUTUBE_IMG_URL:
    if YOUTUBE_IMG_URL != "RiruruMusic/assets/Youtube.jpeg":
        if not re.match("(?:http|https)://", YOUTUBE_IMG_URL):
            print("[ERROR] - Your YOUTUBE_IMG_URL url is wrong. Please ensure that it starts with https://")
            sys.exit()

if TELEGRAM_VIDEO_URL:
    if TELEGRAM_VIDEO_URL != "RiruruMusic/assets/Video.jpeg":
        if not re.match("(?:http|https)://", TELEGRAM_VIDEO_URL):
            print("[ERROR] - Your TELEGRAM_VIDEO_URL url is wrong. Please ensure that it starts with https://")
            sys.exit()
