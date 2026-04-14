import os
import json
from datetime import datetime

def generate_seo_metadata(niche: str, location: str) -> dict:
    """
    Generates a full elite SEO strategy with structured data,
    Open Graph, Twitter Card, and long-tail keyword clusters
    for the Kings Driven high-ticket AI niche.
    """
    timestamp = datetime.now().isoformat()

    # ── Keyword clusters ──────────────────────────────────────────
    primary_keywords = [
        f"AI development agency {location}",
        f"elite AI consulting {location}",
        f"bespoke LLM development {location}",
        f"sovereign AI infrastructure {location}",
        f"AI strategy consulting UAE",
    ]
    long_tail_keywords = [
        f"proprietary {niche} for sovereign wealth funds",
        f"billionaire-grade AI automation {location}",
        f"UHNWI AI development agency {location}",
        f"MGX AI partner {location}",
        f"G42 AI development services {location}",
        f"family office AI automation {location}",
        f"high-ticket {niche} results",
        f"B.L.A.S.T AI protocol {location}",
    ]
    semantic_keywords = [
        "sovereign intelligence systems",
        "AI-driven performance marketing",
        "autonomous agent swarms",
        "RAG pipeline development",
        "enterprise LLM deployment",
        "AI infrastructure consulting",
        "state fund AI strategy",
    ]

    # ── Titles & Descriptions ─────────────────────────────────────
    title = f"Kings Driven | Elite {niche} in {location} | Sovereign AI Systems"
    og_title = f"Kings Driven | {location}'s Elite AI Development Agency"
    description = (
        f"Kings Driven builds sovereign intelligence systems and hyper-scale "
        f"marketing machines for the top 0.1%. Bespoke {niche}, proprietary RAG "
        f"pipelines, and autonomous agent swarms — tailored for UHNWIs, family "
        f"offices, and state funds in {location}."
    )

    # ── JSON-LD Structured Data ───────────────────────────────────
    structured_data = {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "name": "Kings Driven",
        "description": description,
        "url": "https://kingsdrippingswag.io",
        "areaServed": [
            {"@type": "City", "name": "Dubai"},
            {"@type": "Country", "name": "UAE"},
            {"@type": "AdministrativeArea", "name": "Gulf Cooperation Council"},
        ],
        "serviceType": [niche, "Performance Marketing", "AI Strategy Consulting"],
        "priceRange": "$$$$$",
        "audience": {
            "@type": "Audience",
            "audienceType": "Ultra-High-Net-Worth Individuals, Family Offices, Sovereign Wealth Funds",
        },
        "knowsAbout": [
            "Artificial Intelligence",
            "Large Language Models",
            "Autonomous Agents",
            "Performance Marketing",
            "Sovereign AI Infrastructure",
        ],
        "sameAs": ["https://kingsdrippingswag.io"],
    }

    # ── Outreach Hooks (used by billionaire_hunter.py) ────────────
    outreach_hooks = {
        "MGX": f"MGX's recent AI data center expansion aligns with Kings Driven's {niche} capabilities.",
        "G42": f"G42's applied AI research focus mirrors our sovereign intelligence architecture.",
        "ADIA": f"ADIA's infrastructure mandate creates a direct opening for our {niche} offering.",
        "Mubadala": f"Mubadala's semiconductor investments complement Kings Driven's LLM stack expertise.",
    }

    return {
        "title": title,
        "og_title": og_title,
        "description": description,
        "keywords": {
            "primary": primary_keywords,
            "long_tail": long_tail_keywords,
            "semantic": semantic_keywords,
        },
        "structured_data": structured_data,
        "outreach_hooks": outreach_hooks,
        "status": "success",
        "generated_at": timestamp,
        "niche": niche,
        "location": location,
    }


def export_next_metadata(niche: str, location: str, output_path: str = None) -> str:
    """
    Exports SEO metadata as a Next.js-compatible metadata object string.
    Paste directly into layout.tsx or page.tsx.
    """
    data = generate_seo_metadata(niche, location)
    keywords_flat = data["keywords"]["primary"] + data["keywords"]["long_tail"]

    next_metadata = f"""export const metadata = {{
  title: "{data['title']}",
  description: "{data['description']}",
  keywords: {json.dumps(keywords_flat, indent=4)},
  openGraph: {{
    title: "{data['og_title']}",
    description: "{data['description']}",
    type: "website",
    locale: "en_US",
    siteName: "Kings Driven",
  }},
  twitter: {{
    card: "summary_large_image",
    title: "{data['og_title']}",
    description: "{data['description']}",
  }},
  robots: {{ index: true, follow: true }},
  alternates: {{ canonical: "https://kingsdrippingswag.io" }},
}};"""

    if output_path:
        with open(output_path, "w") as f:
            f.write(next_metadata)
        print(f"[SEO] Metadata exported to {output_path}")

    return next_metadata


if __name__ == "__main__":
    result = generate_seo_metadata("AI Development Agency", "Dubai")
    print(f"[SEO] Title: {result['title']}")
    print(f"[SEO] Primary keywords: {result['keywords']['primary']}")
    print(f"[SEO] Structured data type: {result['structured_data']['@type']}")
    print(f"[SEO] Outreach hooks: {list(result['outreach_hooks'].keys())}")
    print("[SEO] Strategy generation complete.")
