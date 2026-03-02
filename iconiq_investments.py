#!/usr/bin/env python3
"""
ICONIQ Growth Investment Tracker
Displays ICONIQ Growth's investments from the last 2 years (2024-2026),
organized by stage, round size, and ICONIQ's estimated ownership/check size.

Data sourced from: press releases, TechCrunch, Crunchbase, Fortune, PitchBook,
SEC filings, and ICONIQ's own published insights (iconiq.com/growth).
Note: Exact ownership % is rarely disclosed; estimates derived from round size,
lead/participant status, and typical VC check sizing.
"""

from datetime import date, datetime
from typing import Optional
import sys

# ── Data ──────────────────────────────────────────────────────────────────────
# Each entry reflects a publicly reported funding round in which ICONIQ Growth
# participated. Fields:
#   company        – portfolio company
#   date           – closing / announcement date (YYYY-MM-DD)
#   stage          – funding stage
#   round_size_m   – total round size in $M
#   iconiq_role    – Lead | Co-lead | Major participant | Participant
#   iconiq_check_m – ICONIQ's estimated check size in $M (None = undisclosed)
#   est_ownership  – estimated ownership % acquired in this round (None = undisclosed)
#   valuation_m    – post-money valuation in $M (None = undisclosed)
#   sector         – broad sector classification
#   description    – one-line business description

INVESTMENTS = [
    # ── 2024 ──────────────────────────────────────────────────────────────────
    {
        "company":        "Pigment",
        "date":           "2024-04-04",
        "stage":          "Series D",
        "round_size_m":   145,
        "iconiq_role":    "Lead",
        "iconiq_check_m": 80,       # estimated as lead with ~55% of round
        "est_ownership":  None,     # undisclosed
        "valuation_m":    None,     # undisclosed
        "sector":         "Enterprise SaaS / Planning",
        "description":    "Business planning & FP&A platform for modern enterprises",
    },
    {
        "company":        "DeepL",
        "date":           "2024-05-01",
        "stage":          "Series C",
        "round_size_m":   300,
        "iconiq_role":    "Participant",
        "iconiq_check_m": None,
        "est_ownership":  None,
        "valuation_m":    2_000,
        "sector":         "AI / Language",
        "description":    "AI-powered language translation and writing platform",
    },
    {
        "company":        "Glean",
        "date":           "2024-06-01",
        "stage":          "Series D",
        "round_size_m":   200,
        "iconiq_role":    "Major participant",
        "iconiq_check_m": None,
        "est_ownership":  None,
        "valuation_m":    2_200,
        "sector":         "AI / Enterprise Search",
        "description":    "AI-powered enterprise search and knowledge management",
    },
    {
        "company":        "Sierra",
        "date":           "2024-10-01",
        "stage":          "Series B",
        "round_size_m":   175,
        "iconiq_role":    "Participant",
        "iconiq_check_m": None,
        "est_ownership":  None,
        "valuation_m":    4_500,
        "sector":         "AI / Conversational Agents",
        "description":    "Conversational AI agent platform for enterprise customer experience",
    },
    {
        "company":        "Writer",
        "date":           "2024-11-12",
        "stage":          "Series C",
        "round_size_m":   200,
        "iconiq_role":    "Co-lead",
        "iconiq_check_m": 60,       # estimated as one of three co-leads
        "est_ownership":  None,
        "valuation_m":    1_900,
        "sector":         "AI / Enterprise GenAI",
        "description":    "Full-stack generative AI platform for enterprise applications",
    },
    # ── 2025 ──────────────────────────────────────────────────────────────────
    {
        "company":        "ElevenLabs",
        "date":           "2025-01-01",
        "stage":          "Series C",
        "round_size_m":   250,
        "iconiq_role":    "Participant",
        "iconiq_check_m": None,
        "est_ownership":  None,
        "valuation_m":    None,
        "sector":         "AI / Voice & Audio",
        "description":    "AI voice synthesis and audio generation platform",
    },
    {
        "company":        "Hightouch",
        "date":           "2025-02-18",
        "stage":          "Series C",
        "round_size_m":   80,
        "iconiq_role":    "Participant",
        "iconiq_check_m": None,
        "est_ownership":  None,
        "valuation_m":    1_200,
        "sector":         "Data / AI Marketing",
        "description":    "AI-powered data activation and audience syncing platform",
    },
    {
        "company":        "NinjaOne",
        "date":           "2025-02-24",
        "stage":          "Series C (extension)",
        "round_size_m":   500,
        "iconiq_role":    "Co-lead",
        "iconiq_check_m": 150,      # estimated: co-led with CapitalG, ~30% of round
        "est_ownership":  None,
        "valuation_m":    5_000,
        "sector":         "IT / Endpoint Management",
        "description":    "Automated IT endpoint management and security platform",
    },
    {
        "company":        "Pinecone",
        "date":           "2025-04-01",   # approximate — exact date undisclosed
        "stage":          "Series B",
        "round_size_m":   100,
        "iconiq_role":    "Participant",
        "iconiq_check_m": None,
        "est_ownership":  None,
        "valuation_m":    None,
        "sector":         "AI Infrastructure / Vector DB",
        "description":    "Vector database providing long-term memory for AI applications",
    },
    {
        "company":        "Ramp",
        "date":           "2025-07-30",
        "stage":          "Series E-2",
        "round_size_m":   500,
        "iconiq_role":    "Lead",
        "iconiq_check_m": 200,      # estimated as sole lead, ~40% of round
        "est_ownership":  None,
        "valuation_m":    22_500,
        "sector":         "FinTech / Corporate Finance",
        "description":    "AI-powered corporate spend management and financial operations platform",
    },
    {
        "company":        "Sierra",
        "date":           "2025-09-04",
        "stage":          "Series C",
        "round_size_m":   350,
        "iconiq_role":    "Participant",
        "iconiq_check_m": None,
        "est_ownership":  None,
        "valuation_m":    10_000,
        "sector":         "AI / Conversational Agents",
        "description":    "Conversational AI agent platform for enterprise customer experience",
    },
    {
        "company":        "Anthropic",
        "date":           "2025-09-02",
        "stage":          "Series F",
        "round_size_m":   13_000,
        "iconiq_role":    "Lead",
        "iconiq_check_m": 2_000,    # estimated: ICONIQ led but shared leadership; check undisclosed
        "est_ownership":  None,
        "valuation_m":    183_000,
        "sector":         "AI / Foundation Models",
        "description":    "Safety-focused AI research company and developer of the Claude model family",
    },
    # ── 2026 ──────────────────────────────────────────────────────────────────
    {
        "company":        "Kojo",
        "date":           "2026-02-05",
        "stage":          "Series C (extension)",
        "round_size_m":   None,     # amount undisclosed
        "iconiq_role":    "Participant",
        "iconiq_check_m": None,
        "est_ownership":  None,
        "valuation_m":    None,
        "sector":         "Construction Tech / Procurement",
        "description":    "Materials and inventory management platform for construction contractors",
    },
]

# ── Helpers ───────────────────────────────────────────────────────────────────

ROLE_ORDER = {
    "Lead": 1,
    "Co-lead": 2,
    "Major participant": 3,
    "Participant": 4,
}

STAGE_ORDER = {
    "Seed":                 0,
    "Series A":             1,
    "Series B":             2,
    "Series C":             3,
    "Series C (extension)": 3,
    "Series D":             4,
    "Series E":             5,
    "Series E-2":           5,
    "Series F":             6,
    "Growth":               7,
}

def fmt_m(val: Optional[float], suffix: str = "M") -> str:
    if val is None:
        return "N/A"
    if val >= 1_000:
        return f"${val/1_000:.1f}B"
    return f"${val:.0f}{suffix}"

def fmt_pct(val: Optional[float]) -> str:
    if val is None:
        return "N/A"
    return f"{val:.1f}%"

def parse_date(d: str) -> date:
    return datetime.strptime(d, "%Y-%m-%d").date()

def stage_sort_key(stage: str) -> int:
    return STAGE_ORDER.get(stage, 99)

def role_label(role: str) -> str:
    icons = {
        "Lead":             "★ Lead",
        "Co-lead":          "◆ Co-lead",
        "Major participant": "● Major",
        "Participant":      "○ Participant",
    }
    return icons.get(role, role)

# ── Display functions ─────────────────────────────────────────────────────────

def divider(char: str = "─", width: int = 110) -> str:
    return char * width

def header(text: str, width: int = 110) -> str:
    return f"\n{'═' * width}\n  {text}\n{'═' * width}"

def print_table(rows: list[dict]) -> None:
    """Print investments as an aligned table."""
    col_widths = {
        "company":    20,
        "date":       11,
        "stage":      22,
        "round":      10,
        "valuation":  12,
        "role":       16,
        "check":      12,
        "sector":     28,
    }

    # Header row
    h = (
        f"{'Company':<{col_widths['company']}}"
        f"{'Date':<{col_widths['date']}}"
        f"{'Stage':<{col_widths['stage']}}"
        f"{'Round':<{col_widths['round']}}"
        f"{'Valuation':<{col_widths['valuation']}}"
        f"{'ICONIQ Role':<{col_widths['role']}}"
        f"{'Est. Check':<{col_widths['check']}}"
        f"{'Sector':<{col_widths['sector']}}"
    )
    print(divider("─", len(h)))
    print(h)
    print(divider("─", len(h)))

    for inv in rows:
        d = parse_date(inv["date"])
        line = (
            f"{inv['company']:<{col_widths['company']}}"
            f"{d.strftime('%b %Y'):<{col_widths['date']}}"
            f"{inv['stage']:<{col_widths['stage']}}"
            f"{fmt_m(inv['round_size_m']):<{col_widths['round']}}"
            f"{fmt_m(inv['valuation_m']):<{col_widths['valuation']}}"
            f"{role_label(inv['iconiq_role']):<{col_widths['role']}}"
            f"{fmt_m(inv['iconiq_check_m']):<{col_widths['check']}}"
            f"{inv['sector']:<{col_widths['sector']}}"
        )
        print(line)

    print(divider("─", len(h)))

# ── Views ─────────────────────────────────────────────────────────────────────

def view_by_stage(investments: list[dict]) -> None:
    print(header("VIEW 1: BY STAGE  (earliest → latest stage, then by date)"))
    sorted_inv = sorted(
        investments,
        key=lambda x: (stage_sort_key(x["stage"]), parse_date(x["date"])),
    )
    groups: dict[str, list] = {}
    for inv in sorted_inv:
        base_stage = inv["stage"].replace(" (extension)", "").strip()
        groups.setdefault(base_stage, []).append(inv)

    for stage, items in groups.items():
        total = sum(i["round_size_m"] for i in items if i["round_size_m"])
        print(f"\n  ▸ {stage}  [{len(items)} deals, ${total:,.0f}M total round capital]")
        print_table(items)

def view_by_size(investments: list[dict]) -> None:
    print(header("VIEW 2: BY ROUND SIZE  (largest → smallest)"))
    sorted_inv = sorted(
        investments,
        key=lambda x: (-(x["round_size_m"] or 0), parse_date(x["date"])),
    )
    print_table(sorted_inv)

def view_by_iconiq_role(investments: list[dict]) -> None:
    print(header("VIEW 3: BY ICONIQ INVOLVEMENT  (lead → participant)"))
    sorted_inv = sorted(
        investments,
        key=lambda x: (ROLE_ORDER.get(x["iconiq_role"], 99), -(x["round_size_m"] or 0)),
    )
    groups: dict[str, list] = {}
    for inv in sorted_inv:
        groups.setdefault(inv["iconiq_role"], []).append(inv)

    for role, items in groups.items():
        total_round = sum(i["round_size_m"] for i in items if i["round_size_m"])
        total_check = sum(i["iconiq_check_m"] for i in items if i["iconiq_check_m"])
        check_note = f", est. ${total_check:,.0f}M ICONIQ capital" if total_check else ""
        print(f"\n  {role_label(role)}  [{len(items)} deals, ${total_round:,.0f}M total round capital{check_note}]")
        print_table(items)

def view_by_sector(investments: list[dict]) -> None:
    print(header("VIEW 4: BY SECTOR"))
    groups: dict[str, list] = {}
    for inv in sorted(investments, key=lambda x: parse_date(x["date"])):
        top_sector = inv["sector"].split("/")[0].strip()
        groups.setdefault(top_sector, []).append(inv)

    for sector, items in sorted(groups.items()):
        total = sum(i["round_size_m"] for i in items if i["round_size_m"])
        print(f"\n  ▸ {sector}  [{len(items)} deals, ${total:,.0f}M total round capital]")
        print_table(items)

def summary_stats(investments: list[dict]) -> None:
    print(header("SUMMARY STATS"))
    total_round = sum(i["round_size_m"] for i in investments if i["round_size_m"])
    total_check = sum(i["iconiq_check_m"] for i in investments if i["iconiq_check_m"])
    leads       = [i for i in investments if i["iconiq_role"] in ("Lead", "Co-lead")]
    disclosed_v = [i for i in investments if i["valuation_m"]]
    largest     = max(investments, key=lambda x: x["round_size_m"] or 0)
    ai_deals    = [i for i in investments if "AI" in i["sector"]]

    print(f"\n  Total investments tracked :  {len(investments)}")
    print(f"  Date range               :  {min(i['date'] for i in investments)[:7]}  →  {max(i['date'] for i in investments)[:7]}")
    print(f"  Total round capital      :  {fmt_m(total_round)}  (across all rounds ICONIQ joined)")
    print(f"  Est. ICONIQ capital      :  {fmt_m(total_check)}+  (disclosed-check rounds only)")
    print(f"  Rounds ICONIQ led/co-led :  {len(leads)} / {len(investments)}")
    print(f"  AI-sector deals          :  {ai_deals and len(ai_deals)} / {len(investments)}")
    print(f"  Largest single round     :  {largest['company']} — {fmt_m(largest['round_size_m'])} ({largest['stage']}, {largest['date'][:7]})")
    if disclosed_v:
        avg_val = sum(i["valuation_m"] for i in disclosed_v) / len(disclosed_v)
        print(f"  Avg post-money val.      :  {fmt_m(avg_val)}  (n={len(disclosed_v)} with disclosed valuation)")

    print(f"\n  Stage breakdown:")
    stage_counts: dict[str, int] = {}
    for inv in investments:
        base = inv["stage"].replace(" (extension)", "").strip()
        stage_counts[base] = stage_counts.get(base, 0) + 1
    for stage in sorted(stage_counts, key=stage_sort_key):
        bar = "█" * stage_counts[stage]
        print(f"    {stage:<22} {bar} {stage_counts[stage]}")

    print(f"\n  ICONIQ role breakdown:")
    role_counts: dict[str, int] = {}
    for inv in investments:
        role_counts[inv["iconiq_role"]] = role_counts.get(inv["iconiq_role"], 0) + 1
    for role in sorted(role_counts, key=lambda r: ROLE_ORDER.get(r, 99)):
        bar = "█" * role_counts[role]
        print(f"    {role_label(role):<22} {bar} {role_counts[role]}")

    print()

# ── Notes ─────────────────────────────────────────────────────────────────────

NOTES = """
NOTES & METHODOLOGY
────────────────────────────────────────────────────────────────────────────────
• Data covers ICONIQ Growth investments publicly reported from Mar 2024 – Mar 2026.
• ICONIQ Growth is the venture/growth-equity arm of ICONIQ Capital.  It is distinct
  from ICONIQ's hedge fund and separately managed accounts.
• Exact ownership % and check sizes are almost never disclosed by ICONIQ.
  "Est. Check" figures marked above are analyst estimates based on lead/participant
  status and typical VC sizing conventions; treat with appropriate skepticism.
• Valuation figures are post-money where available.
• Sierra appears twice: ICONIQ participated in both its Oct 2024 Series B ($175M)
  and Sep 2025 Series C ($350M) rounds.
• Anthropic's $13B Series F (Sep 2025) was the largest-ever single VC round.
  ICONIQ led but shared the round with Fidelity and Lightspeed; ICONIQ's actual
  check is estimated and has not been confirmed publicly.
• Fund context: ICONIQ's seventh flagship fund closed Jul 2024 at $5.75B.
  An eighth fund was in market as of early 2026.

Sources: ICONIQ.com, TechCrunch, Crunchbase, PitchBook, Fortune, CNBC, PR Newswire,
         SEC filings (EDGAR), Axios, Tracxn, Venture Capital Journal.
────────────────────────────────────────────────────────────────────────────────
"""

# ── Main ─────────────────────────────────────────────────────────────────────

def main() -> None:
    cutoff = date(2024, 3, 1)  # 2-year lookback from Mar 2026
    investments = [
        i for i in INVESTMENTS if parse_date(i["date"]) >= cutoff
    ]
    investments.sort(key=lambda x: parse_date(x["date"]))

    today_str = date.today().strftime("%B %d, %Y")
    print(f"\n{'═' * 110}")
    print(f"  ICONIQ GROWTH — INVESTMENT TRACKER  |  Last 2 Years (Mar 2024 – Mar 2026)  |  Generated {today_str}")
    print(f"{'═' * 110}")

    summary_stats(investments)
    view_by_stage(investments)
    view_by_size(investments)
    view_by_iconiq_role(investments)
    view_by_sector(investments)

    print(NOTES)

if __name__ == "__main__":
    main()
