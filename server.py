import json
import os
import random
import urllib.request
import urllib.error
from pathlib import Path
from http.server import HTTPServer, SimpleHTTPRequestHandler

# Load .env.local
env_path = Path(__file__).parent / ".env.local"
if env_path.exists():
    for line in env_path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip())

SUPABASE_URL = os.environ.get("SUPABASE_URL", "")
SUPABASE_ANON_KEY = os.environ.get("SUPABASE_ANON_KEY", "")

PORT = 3000
PUBLIC_DIR = Path(__file__).parent / "public"


def supabase_insert(table, data):
    if not SUPABASE_URL or not SUPABASE_ANON_KEY:
        print(f"[warn] Supabase not configured, skipping {table} insert")
        return
    payload = json.dumps(data).encode("utf-8")
    req = urllib.request.Request(
        f"{SUPABASE_URL}/rest/v1/{table}",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "apikey": SUPABASE_ANON_KEY,
            "Authorization": f"Bearer {SUPABASE_ANON_KEY}",
            "Prefer": "return=minimal",
        },
        method="POST",
    )
    try:
        urllib.request.urlopen(req)
        print(f"[server] Saved to {table}")
    except urllib.error.URLError as e:
        print(f"[warn] Failed to save to {table}: {e}")


def save_lead(email, gym_type, brand_vibes, location):
    supabase_insert("leads", {
        "email": email,
        "gym_type": gym_type,
        "preferred_style": ", ".join(brand_vibes) if brand_vibes else "",
        "location": location,
    })


# ─── CURATED WORD BANKS ───────────────────────────────────────────────

MINIMAL_BRANDABLE = [
    "Kore", "Vanta", "Forma", "Axon", "Volta", "Nuro", "Pyra", "Onyx",
    "Zenra", "Halo", "Revo", "Luxe", "Aero", "Veda", "Mova", "Nova",
    "Prism", "Apex", "Orba", "Zyne", "Voss", "Kyra", "Flux", "Brio",
    "Thrive", "Crux", "Spire", "Pique", "Verve", "Drift",
]

BOLD_WORDS = [
    "Forge", "Summit", "Grind", "Reign", "Titan", "Surge", "Blitz",
    "Rampage", "Fury", "Atlas", "Havoc", "Ironside", "Valor", "Savage",
    "Brute", "Torque", "Warpath", "Colossus", "Grit",
    "Revolt", "Mayhem", "Venom", "Thunder", "Clash",
]

BOXING_WORDS = [
    "Southpaw", "Ringside", "Knockout", "Jab", "Corner", "Canvas",
    "Round", "Stance", "Guard", "Legacy", "Contender", "Uppercut",
    "Impact", "Brawl", "Rival", "Sparring", "Hitzone", "Rumble",
    "Bout", "Glovework",
]

CHEER_WORDS = [
    "Elevate", "Rally", "Spirit", "Soar", "Unity", "Spark", "Shine",
    "Motion", "Fly", "Rise", "Momentum", "Velocity", "Radiant",
    "Chroma", "Ignite", "Dynamo", "Bounce", "Skyward", "Flash",
    "Cascade",
]

WOMEN_WORDS = [
    "Glow", "Luna", "Femme", "Barre", "Bloom", "Grace", "Athena",
    "Sculpt", "Aura", "Ember", "Fierce", "Venus", "Soleil", "Vita",
    "Blush", "Pearl", "Ivy", "Muse", "Lumina", "Dahlia",
]

ONLINE_WORDS = [
    "Pixel", "Stream", "Cloud", "Signal", "Pulse", "Upload", "Sync",
    "Loop", "Grid", "Core", "Link", "Stack", "Dash", "Edge", "Wire",
    "Beam", "Node", "Shift", "Wave", "Bolt",
]

LUXURY_WORDS = [
    "Maison", "Atelier", "Noir", "Blanc", "Meridian", "Riviera",
    "Sovereign", "Prestige", "Elysian", "Crest", "Sterling", "Vault",
    "Opus", "Haven", "Parlour", "Guild", "Estate", "Lustre", "Echelon",
]

FUNNY_WORDS = [
    "Leg Day", "No Excuses", "Sore Tomorrow", "Gym & Tonic",
    "Curl Power", "Rep Happens", "Gains Factory", "Sweat Equity",
    "Flex Appeal", "Reps & Rec", "The Pump Room", "Iron Therapy",
    "Swole Mates", "The Daily Grind", "Muscle Memory", "Fit Happens",
]

COMMUNITY_WORDS = [
    "Collective", "Pack", "Tribe", "Circle", "Crew", "Hub",
    "Union", "Base", "Camp", "Squad", "House", "Grounds",
    "Quarter", "Lodge", "Commons", "Den", "Outpost", "Anchor",
]

YOUTH_WORDS = [
    "Hype", "Blaze", "Rush", "Volt", "Neon", "Turbo", "Riot",
    "Flash", "Boom", "Zone", "Kick", "Fire", "Storm", "Buzz",
    "Snap", "Pop", "Dash", "Strike", "Nitro", "Frenzy",
]

ELITE_WORDS = [
    "Apex", "Pinnacle", "Prime", "Summit", "Catalyst", "Zenith",
    "Vanguard", "Precision", "Caliber", "Paramount", "Edge",
    "Threshold", "Protocol", "Standard", "Benchmark",
]

MODIFIERS = [
    "Lab", "Works", "Co", "Club", "Method", "Project", "Studio",
    "House", "HQ", "Supply", "Standard", "Protocol", "Republic",
    "Social", "District",
]

PERFORMANCE_MODIFIERS = [
    "Performance", "Athletics", "Training", "Movement", "Barbell",
    "Strength", "Conditioning",
]

# ─── GYM TYPE → WORD POOL MAPPING ─────────────────────────────────────

GYM_TYPE_POOLS = {
    "General Fitness": BOLD_WORDS,
    "Boutique Studio": LUXURY_WORDS,
    "Strength & Conditioning": BOLD_WORDS,
    "Boxing Gym": BOXING_WORDS,
    "Cheer Gym": CHEER_WORDS,
    "Women-Only Gym": WOMEN_WORDS,
    "Performance Training": ELITE_WORDS,
    "Online Fitness Brand": ONLINE_WORDS,
}

# ─── VIBE → WORD POOL MAPPING ─────────────────────────────────────────

VIBE_POOLS = {
    "Modern & Minimal": MINIMAL_BRANDABLE,
    "Bold & Hardcore": BOLD_WORDS,
    "Luxury & Premium": LUXURY_WORDS,
    "Fun & Playful": FUNNY_WORDS,
    "Community-Driven": COMMUNITY_WORDS,
    "Youthful & Energetic": YOUTH_WORDS,
    "Elite Athlete Focus": ELITE_WORDS,
    "Combat & Grit": BOXING_WORDS,
}

# ─── BRANDING INSIGHTS ────────────────────────────────────────────────

INSIGHTS = {
    "General Fitness": "Names that balance approachability with aspiration, designed to stand out in a crowded market.",
    "Boutique Studio": "Curated and distinctive names matching a premium, specialized fitness experience.",
    "Strength & Conditioning": "Names that convey raw power and serious training for performance-driven athletes.",
    "Boxing Gym": "Names channeling the raw energy, discipline, and legacy of combat sports.",
    "Cheer Gym": "Names capturing electric energy and team spirit — vibrant, uplifting, and built for momentum.",
    "Women-Only Gym": "Names reflecting empowerment, elegance, and strength — inviting and bold.",
    "Performance Training": "Names signaling elite-level commitment and measurable results.",
    "Online Fitness Brand": "Names that translate seamlessly to digital platforms and social media handles.",
}

VIBE_INSIGHTS = {
    "Modern & Minimal": "Minimal naming creates instant brand recognition across digital platforms.",
    "Bold & Hardcore": "Bold choices command attention and attract driven individuals.",
    "Luxury & Premium": "Refined vocabulary signals exclusivity and premium positioning.",
    "Fun & Playful": "Clever humor makes the brand instantly memorable and shareable.",
    "Community-Driven": "Community-focused naming builds belonging from the first impression.",
    "Youthful & Energetic": "High-energy naming resonates with younger, trend-forward audiences.",
    "Elite Athlete Focus": "Performance-coded naming attracts serious competitors and goal-driven clients.",
    "Combat & Grit": "Fight-inspired vocabulary conveys toughness, discipline, and resilience.",
}


def generate_names(gym_type, brand_vibes, location):
    names = []
    used = set()

    def add_name(name):
        if name not in used and len(names) < 12:
            used.add(name)
            names.append(name)

    # 2-3 minimal brandable names
    pool = list(MINIMAL_BRANDABLE)
    random.shuffle(pool)
    for word in pool[:2]:
        add_name(word)

    # Gym-type specific names
    type_pool = list(GYM_TYPE_POOLS.get(gym_type, BOLD_WORDS))
    random.shuffle(type_pool)

    for word in type_pool[:2]:
        add_name(word)

    # Type + modifier combos
    mods = list(MODIFIERS)
    random.shuffle(mods)
    for i, word in enumerate(type_pool[2:4]):
        add_name(f"{word} {mods[i % len(mods)]}")

    # Vibe-specific names
    for vibe in brand_vibes:
        vibe_pool = list(VIBE_POOLS.get(vibe, BOLD_WORDS))
        random.shuffle(vibe_pool)

        if vibe in ("Fun & Playful",):
            for word in vibe_pool[:2]:
                add_name(word)
        elif vibe == "Community-Driven":
            type_words = list(type_pool)
            random.shuffle(type_words)
            for i in range(2):
                add_name(f"{type_words[i]} {vibe_pool[i]}")
        elif vibe in ("Luxury & Premium",):
            for word in vibe_pool[:2]:
                add_name(word)
            add_name(f"{pool[2]} {vibe_pool[2]}")
        elif vibe in ("Bold & Hardcore", "Combat & Grit"):
            for word in vibe_pool[:2]:
                add_name(word)
            perf = list(PERFORMANCE_MODIFIERS)
            random.shuffle(perf)
            add_name(f"{vibe_pool[2]} {perf[0]}")
        else:
            for word in vibe_pool[:2]:
                add_name(word)

    # Location-flavored name
    if location:
        loc_short = location.split(",")[0].strip()
        base = random.choice(type_pool[:5])
        add_name(f"{loc_short} {base}")

    # Fill to 10
    all_extras = list(MINIMAL_BRANDABLE) + list(type_pool)
    random.shuffle(all_extras)
    extra_mods = list(MODIFIERS)
    random.shuffle(extra_mods)
    idx = 0
    while len(names) < 10:
        candidate = all_extras[idx % len(all_extras)]
        mod = extra_mods[idx % len(extra_mods)]
        if random.random() > 0.5:
            add_name(candidate)
        else:
            add_name(f"{candidate} {mod}")
        idx += 1

    names = names[:10]

    # Build insight
    base_insight = INSIGHTS.get(gym_type, INSIGHTS["General Fitness"])
    vibe_additions = [VIBE_INSIGHTS[v] for v in brand_vibes if v in VIBE_INSIGHTS]
    extra = f" {vibe_additions[0]}" if vibe_additions else ""
    insight = f"{base_insight}{extra}"

    # Build output
    lines = ["Gym Name Ideas", ""]
    for i, name in enumerate(names, 1):
        lines.append(f"{i}. {name}")
    lines.append("")
    lines.append("Branding Insight")
    lines.append("")
    lines.append(insight)

    return "\n".join(lines)


# ─── HTTP SERVER ───────────────────────────────────────────────────────

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PUBLIC_DIR), **kwargs)

    def do_POST(self):
        if self.path == "/api/generate":
            self.handle_generate()
        elif self.path == "/api/save-email":
            self.handle_save_email()
        else:
            self.send_error(404)

    def handle_generate(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(content_length))

        gym_type = body.get("gymType", "General Fitness")
        brand_vibes = body.get("brandVibes", ["Modern & Minimal"])
        location = body.get("location", "")
        email = body.get("email", "")

        # Save lead if email is provided
        if email:
            save_lead(email, gym_type, brand_vibes, location)

        result = generate_names(gym_type, brand_vibes, location)
        self.send_json(200, {"result": result})

    def handle_save_email(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(content_length))
        email = body.get("email", "")
        if email:
            supabase_insert("leads", {"email": email})
        self.send_json(200, {"ok": True})

    def send_json(self, status, data):
        response = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(response)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def log_message(self, format, *args):
        print(f"[server] {args[0]}")


if __name__ == "__main__":
    server = HTTPServer(("", PORT), Handler)
    print(f"Gym Name Generator running at http://localhost:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down.")
        server.server_close()
