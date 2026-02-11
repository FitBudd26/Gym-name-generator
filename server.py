import json
import random
from pathlib import Path
from http.server import HTTPServer, SimpleHTTPRequestHandler

PORT = 3000
PUBLIC_DIR = Path(__file__).parent / "public"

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
    "Apex", "Brute", "Torque", "Warpath", "Colossus", "Grit",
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

YOGA_WORDS = [
    "Stillness", "Flow", "Breath", "Root", "Balance", "Bloom",
    "Sage", "Lotus", "Calm", "Align", "Solace", "Ember", "Dawn",
    "Drift", "Grace", "Noor", "Sana", "Aura", "Serene", "Mantra",
]

LUXURY_WORDS = [
    "Maison", "Atelier", "Noir", "Blanc", "Meridian", "Riviera",
    "Sovereign", "Prestige", "Elysian", "Crest", "Sterling", "Vault",
    "Opus", "Haven", "Parlour", "Guild", "Estate", "Élan", "Lustre",
    "Echelon",
]

FUNNY_WORDS = [
    "Leg Day", "No Excuses", "Sore Tomorrow", "Gym & Tonic",
    "Curl Power", "Rep Happens", "Gains Factory", "Sweat Equity",
    "Flex Appeal", "Reps & Rec", "The Pump Room", "Iron Therapy",
    "Swole Mates", "Bench Press Club", "Heavy Petting Zoo",
    "Cardio Confessional", "The Daily Grind", "Abs of Steel",
    "Muscle Memory", "Fit Happens",
]

COMMUNITY_WORDS = [
    "Collective", "Pack", "Tribe", "Circle", "Crew", "Hub",
    "Union", "Base", "Camp", "Squad", "House", "Grounds",
    "Quarter", "Lodge", "Commons", "Den", "Outpost", "Anchor",
    "Roots", "Block",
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

# ─── BRANDING INSIGHTS ────────────────────────────────────────────────

INSIGHTS = {
    "General Fitness": "These names balance approachability with aspiration, designed to appeal to a broad fitness audience while standing out in a crowded market.",
    "Boxing Gym": "These names channel the raw energy, discipline, and legacy of combat sports — built to feel powerful when spoken and iconic on a marquee.",
    "Cheer Gym": "These names capture the electric energy and team spirit of cheer athletics — vibrant, uplifting, and built for a community that thrives on momentum.",
    "Yoga / Pilates Studio": "These names reflect mindfulness, balance, and intentional movement — designed to feel calm yet compelling, inviting both beginners and devoted practitioners.",
    "CrossFit Box": "These names lean into the intensity and camaraderie that define functional fitness — bold enough for competition day, grounded enough for daily training.",
    "Boutique Studio": "These names feel curated and distinctive, matching the premium, specialized experience of a boutique fitness concept.",
}

STYLE_INSIGHTS = {
    "Modern & Minimal": "The minimal naming approach creates instant brand recognition and works seamlessly across digital platforms.",
    "Bold & Aggressive": "Bold naming choices command attention and attract driven individuals looking for serious training environments.",
    "Luxury / Premium": "Refined vocabulary signals exclusivity and attracts clients seeking a premium fitness experience.",
    "Funny Gym Names": "Clever humor makes the brand instantly memorable and shareable, lowering the barrier to entry for newcomers.",
    "Community-Driven": "Community-focused naming builds belonging from the first impression, signaling that this is more than just a gym.",
}


def generate_names(gym_type, brand_styles, target_audience, location, business_vision):
    names = []
    used = set()

    def add_name(name):
        if name not in used and len(names) < 14:
            used.add(name)
            names.append(name)

    # Always include 2-3 minimal brandable names
    pool = list(MINIMAL_BRANDABLE)
    random.shuffle(pool)
    for word in pool[:3]:
        add_name(word)

    # Gym-type specific names
    if gym_type == "Boxing Gym":
        type_pool = list(BOXING_WORDS)
    elif gym_type == "Cheer Gym":
        type_pool = list(CHEER_WORDS)
    elif gym_type == "Yoga / Pilates Studio":
        type_pool = list(YOGA_WORDS)
    else:
        type_pool = list(BOLD_WORDS)

    random.shuffle(type_pool)

    # Add 2 standalone type words
    for word in type_pool[:2]:
        add_name(word)

    # Add 2 type + modifier combos
    mods = list(MODIFIERS)
    random.shuffle(mods)
    for i, word in enumerate(type_pool[2:4]):
        add_name(f"{word} {mods[i % len(mods)]}")

    # Style-specific names
    for style in brand_styles:
        if style == "Bold & Aggressive":
            bold_pool = list(BOLD_WORDS)
            random.shuffle(bold_pool)
            for word in bold_pool[:2]:
                add_name(word)
            perf = list(PERFORMANCE_MODIFIERS)
            random.shuffle(perf)
            add_name(f"{bold_pool[2]} {perf[0]}")

        elif style == "Luxury / Premium":
            lux_pool = list(LUXURY_WORDS)
            random.shuffle(lux_pool)
            for word in lux_pool[:2]:
                add_name(word)
            minimal = list(MINIMAL_BRANDABLE)
            random.shuffle(minimal)
            add_name(f"{minimal[0]} {lux_pool[2]}")

        elif style == "Funny Gym Names":
            funny_pool = list(FUNNY_WORDS)
            random.shuffle(funny_pool)
            for word in funny_pool[:3]:
                add_name(word)

        elif style == "Community-Driven":
            comm_pool = list(COMMUNITY_WORDS)
            random.shuffle(comm_pool)
            type_words = list(type_pool)
            random.shuffle(type_words)
            for i in range(2):
                add_name(f"{type_words[i]} {comm_pool[i]}")

    # If location provided, add 1 location-flavored name
    if location:
        loc_short = location.split(",")[0].strip()
        base = random.choice(type_pool[:5])
        add_name(f"{loc_short} {base}")

    # Fill remaining to reach at least 10
    all_extras = list(MINIMAL_BRANDABLE) + list(type_pool) + list(MODIFIERS)
    random.shuffle(all_extras)
    extra_mods = list(MODIFIERS)
    random.shuffle(extra_mods)
    idx = 0
    while len(names) < 10:
        candidate = all_extras[idx % len(all_extras)]
        mod = extra_mods[idx % len(extra_mods)]
        combo = f"{candidate} {mod}"
        if random.random() > 0.5:
            add_name(candidate)
        else:
            add_name(combo)
        idx += 1

    # Trim to 12 max
    names = names[:12]

    # Build insight
    base_insight = INSIGHTS.get(gym_type, INSIGHTS["General Fitness"])
    style_additions = []
    for s in brand_styles:
        if s in STYLE_INSIGHTS:
            style_additions.append(STYLE_INSIGHTS[s])
    extra_insight = f" {style_additions[0]}" if style_additions else ""

    vision_note = ""
    if business_vision == "Scalable Brand":
        vision_note = " Each name is designed to scale nationally without geographic limitations."
    elif business_vision == "Multi-Location":
        vision_note = " These names work as umbrella brands across multiple locations."
    elif business_vision == "Hybrid (In-Person + Online)":
        vision_note = " These names translate well to both physical spaces and digital platforms."

    insight = f"{base_insight}{extra_insight}{vision_note}"

    # Build output
    lines = ["Gym Name Ideas", ""]
    for i, name in enumerate(names, 1):
        lines.append(f"{i}. {name}")
    lines.append("")
    lines.append("Branding Insight")
    lines.append("")
    lines.append(insight)
    lines.append("")
    lines.append("Handle Tip")
    lines.append("")
    lines.append("Grab your favorite name as an Instagram handle and .com domain before someone else does — check availability now!")

    return "\n".join(lines)


# ─── HTTP SERVER ───────────────────────────────────────────────────────

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PUBLIC_DIR), **kwargs)

    def do_POST(self):
        if self.path == "/api/generate":
            self.handle_generate()
        else:
            self.send_error(404)

    def handle_generate(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(content_length))

        gym_type = body.get("gymType", "General Fitness")
        brand_styles = body.get("brandStyles", ["Modern & Minimal"])
        target_audience = body.get("targetAudience", "")
        location = body.get("location", "")
        business_vision = body.get("businessVision", "Small Studio")

        result = generate_names(gym_type, brand_styles, target_audience, location, business_vision)
        self.send_json(200, {"result": result})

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
