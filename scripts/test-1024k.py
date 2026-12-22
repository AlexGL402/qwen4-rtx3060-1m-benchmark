import json
import time
import urllib.request
from pathlib import Path

URL = "http://127.0.0.1:8081"

def post(endpoint, data, timeout):
    req = urllib.request.Request(
        URL + endpoint,
        data=json.dumps(data).encode(),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)

filler = (
    "The automated content production pipeline includes "
    "creative direction, scripting, storyboarding, asset "
    "generation, animation, voice synthesis, rendering "
    "and quality control.\n"
)

prompt = (
    "Project Alpha identifier: AX-72941.\n"
    + filler * 18500
    + "\nProject Beta identifier: BK-58316.\n"
    + filler * 18500
    + "\nProject Gamma identifier: GM-94627.\n"
    + "\nReturn the identifiers of projects Alpha, Beta "
      "and Gamma. Return only the three identifiers."
)

count = len(post("/tokenize", {"content": prompt}, 120)["tokens"])
print("Input tokens:", count, flush=True)

if count + 128 > 1048576:
    raise SystemExit("Context limit exceeded")

start = time.monotonic()

d = post("/completion", {
    "prompt": prompt,
    "n_predict": 128,
    "temperature": 0,
    "cache_prompt": False,
    "stream": False
}, 7200)

answer = d.get("content", "")
keys = ["AX-72941", "BK-58316", "GM-94627"]

result = {
    "input_tokens": count,
    "answer": answer,
    "recall": sum(k in answer for k in keys),
    "recall_total": 3,
    "truncated": d.get("truncated"),
    "wall_time_seconds": time.monotonic() - start,
    "timings": d.get("timings")
}

Path("1024k-reproduction.json").write_text(
    json.dumps(result, indent=2)
)
print(json.dumps(result, indent=2))
