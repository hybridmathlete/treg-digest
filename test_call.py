import os
import json
import urllib.request
import urllib.error

token = os.environ["TREG_TOKEN"]
if not token:
    raise SystemExit("TREG_TOKEN is empty")    
tool_id = "crawl4ai.youtube.video.captions:free"
url = f"https://treg.to/call/{tool_id}"
headers = {
    "X-Treg-Token": token,
    "Content-Type": "application/json"
}

def get_transcript(video_id):
    payload = {"video": video_id}
    json_text = json.dumps(payload)
    body = json_text.encode("utf-8")
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try: 
        with urllib.request.urlopen(req, timeout=30) as resp:
            text = resp.read().decode("utf-8")
            result = json.loads(text)
            state = resp.headers.get("X-Treg-Result-State")
            rows = result["rows"]
            if state == "empty" or not rows:
                return None
            return rows[0]
    except urllib.error.HTTPError as e:
        print(e.code)
        print(e.read().decode("utf-8")[:500])
        raise

video_ids = ["-SsAwIkW9rI", "dQw4w9WgXcQ", "NtSmRm-zjrg"]
for video_id in video_ids:
    try:
        row = get_transcript(video_id)
        if row is None:
            print(video_id, "no transcript")
        else:
            print(row["channel"], "-", row["title"])
    except urllib.error.HTTPError:
        print(video_id, "failed")
