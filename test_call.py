import os
import json

token = os.environ["TREG_TOKEN"]
if not token:
    raise SystemExit("TREG_TOKEN is empty")    
tool_id = "crawl4ai.youtube.video.captions:free"
url = f"https://treg.to/call/{tool_id}"
print(url)