import random
import os
from datetime import datetime
from tools.seo_strategy import generate_seo_metadata

# ── Target Intelligence Database ──────────────────────────────────────────────
LEADS = [
    {
        "name": "Sheikh Tahnoon bin Zayed Al Nahyan",
        "entity": "G42 / ADIA",
        "title": "National Security Advisor & Chairman",
        "focus": "Sovereign AI Infrastructure",
        "aum": "$850B+",
        "trigger_keywords": ["G42", "ADIA", "Abu Dhabi", "sovereign AI"],
        "intel": "Leading UAE's national AI strategy. G42 recently partnered with Microsoft for $1.5B AI data center expansion.",
        "angle": "Sovereign intelligence architecture that complements national AI strategy without dependency on Western cloud providers.",
    },
    {
        "name": "Khaldoon Al Mubarak",
        "entity": "Mubadala / MGX",
        "title": "CEO, Mubadala Investment Company",
        "focus": "Global Semiconductor & AI Investment",
        "aum": "$276B",
        "trigger_keywords": ["Mubadala", "MGX", "semiconductor", "AI investment"],
        "intel": "Mubadala's AI vertical accelerating. MGX targeting $100B AI infrastructure deployment by 2027.",
        "angle": "AI development stack that turns capital deployment into operational intelligence — not just infrastructure, but cognition.",
    },
    {
        "name": "Peng Xiao",
        "entity": "G42",
        "title": "CEO, Group 42",
        "focus": "Applied AI Research & Deployment",
        "aum": "$20B+",
        "trigger_keywords": ["G42", "applied AI", "healthcare AI", "Peng Xiao"],
        "intel": "G42 expanding beyond UAE — active in Kenya, Indonesia, Czech Republic. Looking for AI development partners.",
        "angle": "B.L.A.S.T protocol adapts to any sovereign jurisdiction — no re-engineering for each market expansion.",
    },
    {
        "name": "H.E. Omar Sultan Al Olama",
        "entity": "Ministry of AI, UAE",
        "title": "Minister of State for AI",
        "focus": "National AI Strategy & Policy",
        "aum": "N/A — Policy Influence",
        "trigger_keywords": ["UAE AI", "national strategy", "Omar Al Olama", "ministry"],
        "intel": "Driving UAE AI Strategy 2031. Actively creating regulatory frameworks that favor AI-native companies.",
        "angle": "Kings Driven can serve as a sovereign AI development partner that operates within UAE's regulatory vision.",
    },
]

# ── Pitch Templates ────────────────────────────────────────────────────────────
PITCH_TEMPLATES = [
    """SUBJECT: Strategic Intelligence Partnership | Kings Driven × {entity}

Dear {name},

We have been tracking {entity}'s moves in {focus}. {intel}

Kings Driven is not an AI vendor. We build the intelligence infrastructure that others simply rent.

Our B.L.A.S.T protocol — a six-tier autonomous intelligence architecture — is purpose-built for entities operating at your scale. {angle}

I would like to propose a confidential 20-minute briefing to outline a proprietary system tailored to {entity}'s specific objectives.

No decks. No proposals. Just intelligence.

Regards,
Kings Driven""",

    """SUBJECT: For {name}'s Eyes Only — {entity} AI Opportunity

{name},

{intel}

This is the opening Kings Driven was designed for.

Our systems don't optimize campaigns. They build the cognitive infrastructure that makes optimization irrelevant.

For {entity}'s {focus} mandate, we've identified three strategic leverage points your current stack is missing. I'd share them privately — no strings attached.

One conversation. No obligation.

Kings Driven""",

    """SUBJECT: {entity} × Kings Driven — Confidential

{name},

Most AI agencies will pitch you automation.
We pitch dominance.

{intel}

{angle}

Kings Driven has been retained by principals across the GCC to build proprietary AI systems that do not appear on any vendor list. We operate with discretion.

If {entity}'s {focus} roadmap has gaps our architecture could fill, I'd welcome a private dialogue.

Kings Driven Intelligence Division""",
]


def hunt_billionaires(query: str, location: str = "Dubai", force_lead: str = None) -> dict:
    """
    Identifies elite targets and generates personalized high-ticket pitches.

    Args:
        query: The trigger query from the agent loop
        location: Geographic focus (default: Dubai)
        force_lead: Force a specific entity name for testing
    """
    # ── Select Lead ────────────────────────────────────────────────
    if force_lead:
        lead = next((l for l in LEADS if force_lead.lower() in l["entity"].lower()), None)
        if not lead:
            lead = random.choice(LEADS)
    else:
        # Keyword-matched selection
        matched = [
            l for l in LEADS
            if any(kw.lower() in query.lower() for kw in l["trigger_keywords"])
        ]
        lead = random.choice(matched) if matched else random.choice(LEADS)

    # ── Generate Pitch ─────────────────────────────────────────────
    template = random.choice(PITCH_TEMPLATES)
    pitch = template.format(
        name=lead["name"],
        entity=lead["entity"],
        focus=lead["focus"],
        intel=lead["intel"],
        angle=lead["angle"],
    )

    # ── Pull SEO Hook ──────────────────────────────────────────────
    seo_data = generate_seo_metadata("AI Development Agency", location)
    outreach_hook = seo_data["outreach_hooks"].get(lead["entity"].split("/")[0].strip(), "")

    # ── Build Full Payload ─────────────────────────────────────────
    return {
        "lead": {
            "name": lead["name"],
            "entity": lead["entity"],
            "title": lead["title"],
            "focus": lead["focus"],
            "aum": lead["aum"],
            "intel": lead["intel"],
        },
        "pitch": pitch,
        "outreach_hook": outreach_hook,
        "seo_context": seo_data["title"],
        "generated_at": datetime.now().isoformat(),
        "status": "success",
        "action": "Lead Identified & Pitch Generated",
        "dispatch_ready": True,
    }


def get_all_leads() -> list:
    """Returns the full lead intelligence database."""
    return LEADS


if __name__ == "__main__":
    result = hunt_billionaires("Analyze MGX Fund recent AI data center investments")
    print(f"\n[HUNTER] Target: {result['lead']['name']} ({result['lead']['entity']})")
    print(f"[HUNTER] AUM: {result['lead']['aum']}")
    print(f"[HUNTER] Focus: {result['lead']['focus']}")
    print(f"\n[PITCH PREVIEW]\n{result['pitch'][:300]}...")
    print(f"\n[HUNTER] Dispatch ready: {result['dispatch_ready']}")
