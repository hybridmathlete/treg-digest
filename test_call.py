import os
import json

token = os.environ["TREG_TOKEN"]

if not token:
    raise SystemExit("TREG_TOKEN is empty")    
tool_id = "crawl4ai.youtube.video.captions:free"
url = f"https://treg.to/call/{tool_id}"
print(url)

payload = {"video": "-SsAwIkW9rI"}
print(payload)
json_text = json.dumps(payload)
print(json_text)
body = json_text.encode("utf-8")
print(body)

headers = {
"X-Treg-Token": token,
"Content-Type": "application/json"
}
print(list(headers))
