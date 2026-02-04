import requests
import time
import json
from datetime import datetime, timezone

# ================= CONFIG =================
SYMBOL = "BTCUSD"
RESOLUTION = "5m"
SECONDS = 300            # 5 minutes
MAX_CANDLES = 200
URL = "https://api.india.delta.exchange/v2/history/candles"

HEADERS = {
    "Accept": "application/json"
}
# =========================================


def wait_for_candle_close():
    """
    Sleep until the next candle close
    """
    now = int(time.time())
    sleep_time = SECONDS - (now % SECONDS)
    time.sleep(sleep_time + 1)


def fetch_candles(start, end):
    """
    Fetch candles from Delta Exchange REST API
    """
    r = requests.get(
        URL,
        params={
            "symbol": SYMBOL,
            "resolution": RESOLUTION,
            "start": int(start),
            "end": int(end)
        },
        headers=HEADERS,
        timeout=10
    )
    r.raise_for_status()
    return r.json().get("result", [])


def save_to_json(candles):
    """
    Save candles to candles.json
    """
    with open("candles.json", "w") as f:
        json.dump({"result": candles}, f, indent=2)


# ================= INITIAL LOAD =================
print("📥 Loading last 200 candles...")

end_time = int(time.time())
start_time = end_time - (MAX_CANDLES * SECONDS)

candles = fetch_candles(start_time, end_time)
candles = candles[-MAX_CANDLES:]

save_to_json(candles)

print(
    "✅ Loaded candles:",
    len(candles)
)

print(
    "Last candle:",
    datetime.fromtimestamp(candles[-1]["time"], tz=timezone.utc)
)

# ================= LIVE UPDATE LOOP =================
print("🔁 Waiting for new candle closes...")

while True:
    wait_for_candle_close()

    last_time = candles[-1]["time"]
    now = int(time.time())

    new_candles = fetch_candles(last_time + SECONDS, now)

    if not new_candles:
        print("⏳ No new candle yet")
        continue

    existing_times = {c["time"] for c in candles}
    added = 0

    for c in new_candles:
        if c["time"] not in existing_times:
            candles.append(c)
            added += 1

    if added > 0:
        candles = candles[-MAX_CANDLES:]
        save_to_json(candles)

        print(
            f"🕯️ New candle @ "
            f"{datetime.fromtimestamp(candles[-1]['time'], tz=timezone.utc)} | "
            f"Total candles: {len(candles)}"
        )
