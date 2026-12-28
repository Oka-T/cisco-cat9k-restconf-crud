import os

HOST = os.getenv("CAT9K_HOST", "devnetsandboxiosxec9k.cisco.com")
USER = os.getenv("CAT9K_USER", "okamotom")
PASS = os.getenv("CAT9K_PASS", "LH7wp32#fn%1Wga")

VERIFY_SSL = os.getenv("CAT9K_VERIFY_SSL", "false").lower() == "true"
TIMEOUT = int(os.getenv("CAT9K_TIMEOUT", "60"))

BASE_URL = f"https://{HOST}"
RESTCONF_BASE = f"{BASE_URL}/restconf/data"

RESTCONF_HEADERS = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json",
}