import os
import json
import urllib.request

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

req = urllib.request.Request(url, data=body, headers=headers, method="POST")
with urllib.request.urlopen(req, timeout=30) as resp:
    print("status:", resp.status)
    text = resp.read().decode("utf-8")
    print(text[:500])
    result = json.loads(text)
    print(list(result))
    print(type(result["rows"]))
    print(len(result["rows"]))
    print(list(result["rows"][0]))

    row = result["rows"][0]
    print(row["title"])
    print(row["channel"], row["length_s"], row["views"])
    print(row["description"][:300])
    print(len(row["text"]))
    print(type(row["segments"]), len(row["segments"])) 
    print(row["segments"][0])




