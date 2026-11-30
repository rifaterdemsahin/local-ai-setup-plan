"""One-time: authorise a YouTube token for the RIGHT channel and store it in Azure Key Vault. Run it yourself:

  ! uv run --with google-auth-oauthlib python3 scripts/youtube_auth.py

A Google consent page opens in your browser: choose info@pexabo.com, then the **rifaterdemsahin** channel
(brand account) when asked "Choose an account or brand account". The script checks which channel the token
belongs to and only stores it if the title matches, as Key Vault secret `youtube-token-rifaterdemsahin`.
Uses the OAuth desktop client stored in the Key Vault as `youtube-client-secret` (falls back to
~/.config/youtube-upload/client_secret.json). Neither the client nor the token is printed or written to disk.
"""
import json, os, pathlib, subprocess, sys, urllib.request
from google_auth_oauthlib.flow import InstalledAppFlow

KV = os.environ.get("KEYVAULT", "dp-kv-deliverypilot")
NAME = os.environ.get("YT_TOKEN_SECRET", "youtube-token-rifaterdemsahin")
EXPECT = os.environ.get("YT_EXPECT_CHANNEL", "rifaterdemsahin").lower()
CLIENT = pathlib.Path.home() / ".config/youtube-upload/client_secret.json"
SCOPES = ["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube.force-ssl", "https://www.googleapis.com/auth/youtube.readonly"]

_r = subprocess.run(["az", "keyvault", "secret", "show", "--vault-name", KV, "--name", "youtube-client-secret", "--query", "value", "-o", "tsv"], capture_output=True, text=True)
if _r.returncode == 0 and _r.stdout.strip():
    flow = InstalledAppFlow.from_client_config(json.loads(_r.stdout), SCOPES)
else:
    flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT), SCOPES)
print("A Google consent page is opening: choose info@pexabo.com, then the 'rifaterdemsahin' channel.", flush=True)
creds = flow.run_local_server(port=0, prompt="select_account consent", open_browser=True,
                              authorization_prompt_message="If no browser opened, visit: {url}")
req = urllib.request.Request("https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true", headers={"Authorization": f"Bearer {creds.token}"})
title = json.loads(urllib.request.urlopen(req).read())["items"][0]["snippet"]["title"]
print("authorised channel:", title)
if EXPECT not in title.lower().replace(" ", ""):
    sys.exit(f'Not stored: this is "{title}", not "{EXPECT}". Run again and pick the rifaterdemsahin brand account.')
value = json.dumps({"client_id": creds.client_id, "client_secret": creds.client_secret, "refresh_token": creds.refresh_token, "token_uri": creds.token_uri})
r = subprocess.run(["az", "keyvault", "secret", "set", "--vault-name", KV, "-n", NAME, "--value", value, "-o", "none"], capture_output=True, text=True)
print(f"stored as Key Vault secret {NAME}" if r.returncode == 0 else f"az error: {r.stderr[:300]}")
