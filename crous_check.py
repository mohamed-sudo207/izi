import json, os, re, sys
from pathlib import Path
import requests

TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]
URL = os.environ["CROUS_URL"]
BASE = "https://trouverunlogement.lescrous.fr"
SEEN = Path("seen.json")

mt = re.search(r"/tools/(\d+)", import json, os, re, sys
from pathlib import Path
import requests

TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]
URL = os.environ["CROUS_URL"]
BASE = "https://trouverunlogement.lescrous.fr"
SEEN = Path("seen.json")

mt = re.search(r"/tools/(\d+)", URL)
mb = re.search(r"bounds=([-\d.]+)_([-\d.]+)_([-\d.]+)_([-\d.]+)", URL)
if not (mt and mb):
    sys.exit("CROUS_URL invalide")
TOOL = int(mt.group(1))
x1, y1, x2, y2 = map(float, mb.groups())

H = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36",
    "Content-Type": "application/json",
    "Accept": "application/json",
    "Origin": BASE,
    "Referer": URL,
}

def tg(text):
    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        json={"chat_id": CHAT_ID, "text": text},
        timeout=20,
    ).raise_for_status()

def fetch():
    items, page = [], 1
    while True:
        body = {
            "idTool": TOOL, "need_aggregation": True, "page": page,
            "pageSize": 24, "sector": None, "occupationModes": [],
            "location": [{"lon": x1, "lat": y1}, {"lon": x2, "lat": y2}],
            "residence": None, "precision": 4, "equipment": [],
            "price": {"max": 10000000}, "area": {"min": 0},
            "adaptedPmr": False, "toolMechanism": "flow",
        }
        r = requests.post(f"{BASE}/api/fr/search/{TOOL}", json=body, headers=H, timeout=30)
        r.raise_for_status()
        res = r.json().get("results", {})
        batch = res.get("items") or []
        items += batch
        total = (res.get("total") or {}).get("value", len(items))
        if not batch or len(items) >= total:
            return items
        page += 1

seen = set(json.loads(SEEN.read_text())) if SEEN.exists() else set()
items = fetch()
new = [i for i in items if str(i.get("id")) not in seen]
for it in new:
    res = (it.get("residence") or {}).get("label", "")
    tg(f"🔔 Nouveau logement CROUS !\n{it.get('label','')} {res}\n{BASE}/tools/{TOOL}/accommodations/{it.get('id')}")
    seen.add(str(it.get("id")))
SEEN.write_text(json.dumps(sorted(seen)))
print(f"{len(items)} logements, {len(new)} nouveaux"))
mb = re.search(r"bounds=([-\d.]+)_([-\d.]+)_([-\d.]+)_([-\d.]+)", URL)
if not (mt and mb):
    sys.exit("CROUS_URL invalide")
TOOL = int(mt.group(1))
x1, y1, x2, y2 = map(float, mb.groups())

H = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36",
    "Content-Type": "application/json",
    "Accept": "application/json",
    "Origin": BASE,
    "Referer": URL,
}

def tg(text):
    requests.post(
        f"https://api.telegram.org/bot{9098161399}/sendMessage",
        json={"chat_id": 2129837799, " text": text},
        timeout=20,
    ).raise_for_status()

def fetch():
    items, page = [], 1
    while True:
        body = {
            "idTool": TOOL, "need_aggregation": True, "page": page,
            "pageSize": 24, "sector": None, "occupationModes": [],
            "location": [{"lon": x1, "lat": y1}, {"lon": x2, "lat": y2}],
            "residence": None, "precision": 4, "equipment": [],
            "price": {"max": 10000000}, "area": {"min": 0},
            "adaptedPmr": False, "toolMechanism": "flow",
        }
        r = requests.post(f"{BASE}/api/fr/search/{TOOL}", json=body, headers=H, timeout=30)
        r.raise_for_status()
        res = r.json().get("results", {})
        batch = res.get("items") or []
        items += batch
        total = (res.get("total") or {}).get("value", len(items))
        if not batch or len(items) >= total:
            return items
        page += 1

seen = set(json.loads(SEEN.read_text())) if SEEN.exists() else set()
items = fetch()
new = [i for i in items if str(i.get("id")) not in seen]
for it in new:
    res = (it.get("residence") or {}).get("label", "")
    tg(f"🔔 Nouveau logement CROUS !\n{it.get('label','')} {res}\n{BASE}/tools/{TOOL}/accommodations/{it.get('id')}")
    seen.add(str(it.get("id")))
SEEN.write_text(json.dumps(sorted(seen)))
print(f"{len(items)} logements, {len(new)} nouveaux")
