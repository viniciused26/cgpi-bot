import vecs
import google.generativeai as genai

genai.configure(api_key="")

DB_CONN = ""
vx = vecs.create_client(DB_CONN)

rules_db = vx.get_or_create_collection(name="test_rules", dimension=768)

rules = [
    "Any diplomatic summit held on the Moon must be conducted in total silence for the first 60 minutes to honor the vacuum of space.",
    "When presenting a gift to a Head of State, the value must not exceed 500 Credits, and it must be biodegradable.",
    "All visiting envoys from Water-based nations must wear a blue silk scarf on their left wrist to signify peaceful intent.",
    "During active negotiations, all participating nations must disable their state-sponsored AI firewalls for a 10-mile radius around the summit.",
    "Formal dinners must begin at exactly 12:00 AM local time to symbolize a 'new day' of cooperation.",
    "In the event of a border dispute, the Republic of Mars shall serve as the sole neutral arbitrator.",
    "If a diplomat raises their right hand with a closed fist, it signifies a request for a 15-minute recess.",
    "No diplomat may bring foreign plant seeds across international borders without a Level 5 Bio-Clearance.",
    "All hostile trade tariffs are automatically suspended during the 48 hours surrounding a total solar eclipse.",
    "Nations with over 1,000 years of history must provide free library access to citizens of nations less than 100 years old.",
    "If a leader cannot attend in person, their holographic representation must be rendered at 1:1 scale—no larger, no smaller.",
    "Visiting spacecraft are charged a 2% 'Atmosphere Recovery Fee' based on the volume of oxygen they consume while docked.",
    "Treaties are only legally binding if signed with ink made from crushed volcanic ash from the neutral zone.",
    "On June 12th (Unity Day), all commercial and private flight paths must be cleared for 24 hours to promote 'Sky Peace.'",
    "In cases of extreme planetary emergency, the standard 30-day waiting period for visa approvals is reduced to 30 minutes."
]

records = []
for i, rule in enumerate(rules):
    result = genai.embed_content(
        model="models/text-embedding-004",
        content=rule,
        output_dimensionality=768
    )
    records.append((f"rule_{i}", result['embedding'], {"text": rule}))

rules_db.upsert(records=records)
rules_db.create_index()