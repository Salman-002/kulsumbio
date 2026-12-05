import base64
import json
import mimetypes
from html import escape
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).parent

st.set_page_config(page_title="Marriage Profile | Kulsum Shaikh", page_icon="✦", layout="wide")

st.markdown(
    """
    <style>
      header, footer, #MainMenu, [data-testid="stToolbar"], [data-testid="stDecoration"] { display: none !important; }
      .stApp { background: #F5F2E8; }
      .block-container, .stMainBlockContainer { padding: 0 !important; max-width: 100% !important; }
      [data-testid="stVerticalBlock"] { gap: 0 !important; }
      [data-testid="stAppViewContainer"], .stMain { padding: 0 !important; overflow-x: hidden; }
      iframe { border: 0; display: block; width: 100%; }
    </style>
    """,
    unsafe_allow_html=True,
)

ICONS = {
    "user": '<circle cx="12" cy="8" r="5"/><path d="M20 21a8 8 0 0 0-16 0"/>',
    "heart": '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
    "users": '<path d="M18 21a8 8 0 0 0-16 0"/><circle cx="10" cy="8" r="5"/><path d="M22 20c0-3.37-2-6.5-4-8a5 5 0 0 0-.45-8.3"/>',
    "cap": '<path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/>',
    "briefcase": '<path d="M12 12h.01"/><path d="M16 6V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/><path d="M22 13a18.15 18.15 0 0 1-20 0"/><rect width="20" height="14" x="2" y="6" rx="2"/>',
    "sparkles": '<path d="M9.937 15.5A2 2 0 0 0 8.5 14.063l-6.135-1.582a.5.5 0 0 1 0-.962L8.5 9.936A2 2 0 0 0 9.937 8.5l1.582-6.135a.5.5 0 0 1 .963 0L14.063 8.5A2 2 0 0 0 15.5 9.937l6.135 1.581a.5.5 0 0 1 0 .964L15.5 14.063a2 2 0 0 0-1.437 1.437l-1.582 6.135a.5.5 0 0 1-.963 0z"/><path d="M20 3v4"/><path d="M22 5h-4"/><path d="M4 17v2"/><path d="M5 18H3"/>',
    "circle-user": '<path d="M18 20a6 6 0 0 0-12 0"/><circle cx="12" cy="10" r="4"/><circle cx="12" cy="12" r="10"/>',
}


def icon(name, size):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
        f'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>'
    )


def e(value):
    return escape(str(value or ""))


def present(value):
    return bool(str(value or "").strip())


def heading(eyebrow, title, icon_name):
    return (
        f'<header class="public-section-heading"><span>{icon(icon_name, 20)}</span>'
        f"<div><p>{e(eyebrow)}</p><h2>{e(title)}</h2></div></header>"
    )


def photo_src(path):
    if not present(path):
        return ""
    if path.startswith("http"):
        return path
    file = ROOT / path
    if not file.exists():
        return ""
    mime = mimetypes.guess_type(file.name)[0] or "image/jpeg"
    return f"data:{mime};base64,{base64.b64encode(file.read_bytes()).decode()}"


def build_body(d):
    education = [x for x in d.get("education", []) if x.get("qualification") or x.get("institution")]
    first_qualification = next((x["qualification"] for x in d.get("education", []) if x.get("qualification")), "")
    src = photo_src(d.get("photo"))
    portrait = (
        f'<img src="{src}" alt="{e(d.get("fullName"))}">'
        if src
        else f'<div class="public-portrait-placeholder">{icon("circle-user", 54)}</div>'
    )
    facts = "".join(
        f"<span>{e(v)}</span>"
        for v in [d.get("age") and f'{d["age"]} years', d.get("location"), first_qualification, d.get("occupation"), d.get("maritalStatus")]
        if present(v)
    )
    intro = f'<p class="public-intro">{e(d["introduction"])}</p>' if present(d.get("introduction")) else ""

    parts = [
        '<main class="public-profile"><section class="public-hero">'
        '<div class="public-ornament public-ornament-left" aria-hidden="true"></div>'
        '<div class="public-ornament public-ornament-right" aria-hidden="true"></div>'
        '<div class="public-hero-grid"><div class="public-portrait">'
        f'{portrait}<span class="public-portrait-ring" aria-hidden="true"></span></div>'
        '<div class="public-identity"><span class="public-arabic" lang="ar" dir="rtl">بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ</span>'
        f'<p class="public-eyebrow">MARRIAGE PROFILE</p><h1>{e(d.get("fullName") or "Marriage Profile")}</h1>'
        f'{intro}<div class="public-hero-facts">{facts}</div></div></div></section>',
        '<div class="public-content">',
    ]

    personal = [
        ("Age", d.get("age")), ("Date of birth", d.get("dateOfBirth")), ("Height", d.get("height")),
        ("Marital status", d.get("maritalStatus")), ("Religion", d.get("religion")), ("Community / maslak", d.get("community")),
        ("Mother tongue", d.get("motherTongue")), ("Languages", d.get("languages")), ("Nationality", d.get("nationality")),
        ("Current location", d.get("location")), ("Hometown", d.get("hometown")),
    ]
    items = "".join(f'<div class="personal-item"><span>{l}</span><strong>{e(v)}</strong></div>' for l, v in personal if present(v))
    parts.append(
        f'<section class="public-section">{heading("The essentials", "Personal Profile", "user")}'
        f'<div class="personal-grid">{items}</div></section>'
    )

    if any(present(d.get(k)) for k in ("introduction", "interests", "values")):
        details = ""
        if present(d.get("interests")):
            details += f'<div><span>Interests &amp; lifestyle</span><p>{e(d["interests"])}</p></div>'
        if present(d.get("values")):
            details += f'<div><span>Values &amp; character</span><p>{e(d["values"])}</p></div>'
        copy = f'<p class="public-editorial-copy">{e(d["introduction"])}</p>' if present(d.get("introduction")) else ""
        parts.append(
            f'<section class="public-section public-editorial">{heading("In her own words", "About Me", "heart")}'
            f'{copy}<div class="editorial-details">{details}</div></section>'
        )

    cards = ""
    for role, name, detail in [
        ("Father", d.get("fatherName"), " — ".join(filter(present, [d.get("fatherOccupation"), d.get("fatherDetails")]))),
        ("Mother", d.get("motherName"), d.get("motherOccupation")),
    ]:
        if present(name):
            extra = f"<p>{e(detail)}</p>" if detail else ""
            cards += (
                f'<article class="family-profile-card"><span>{icon("user", 18)}</span>'
                f"<div><small>{role}</small><strong>{e(name)}</strong>{extra}</div></article>"
            )
    siblings = ""
    for letter, key in (("B", "brothers"), ("S", "sisters")):
        for p in d.get(key, []):
            if p.get("name"):
                line = " • ".join(filter(present, [p.get("education"), p.get("occupation"), p.get("location")]))
                siblings += f'<article class="sibling-card"><span>{letter}</span><div><strong>{e(p["name"])}</strong><p>{e(line)}</p></div></article>'
    family = f'<section class="public-section">{heading("Family & upbringing", "Family Background", "users")}'
    family += f'<div class="family-profile-grid">{cards}</div>'
    if siblings:
        family += f'<div class="siblings-grid">{siblings}</div>'
    if present(d.get("familyIntro")):
        family += f'<p class="family-profile-copy">{e(d["familyIntro"])}</p>'
    parts.append(family + "</section>")

    if education:
        rows = ""
        for i, x in enumerate(education, 1):
            inst = f'<p>{e(x["institution"])}</p>' if present(x.get("institution")) else ""
            year = f'<small>{e(x["year"])}</small>' if present(x.get("year")) else ""
            rows += (
                f'<article class="qualification-card"><span>{i:02d}</span>'
                f'<div><strong>{e(x.get("qualification") or x.get("degree"))}</strong>{inst}{year}</div></article>'
            )
        parts.append(
            f'<section class="public-section">{heading("Qualifications", "Education", "cap")}'
            f'<div class="qualification-list">{rows}</div></section>'
        )

    pro = [
        ("Employment", d.get("employmentStatus")), ("Occupation", d.get("occupation")), ("Designation", d.get("designation")),
        ("Organisation", d.get("organisation")), ("Work location", d.get("workLocation")), ("Details", d.get("professionalInfo")),
    ]
    if any(present(d.get(k)) for k in ("occupation", "designation", "organisation", "workLocation", "professionalInfo")):
        rows = "".join(f'<div class="professional-item"><span>{l}</span><strong>{e(v)}</strong></div>' for l, v in pro if present(v))
        parts.append(
            f'<section class="public-section">{heading("Career journey", "Professional Details", "briefcase")}'
            f'<div class="professional-grid">{rows}</div></section>'
        )

    partner = [
        ("Education", d.get("partnerEducation")), ("Profession", d.get("partnerProfession")),
        ("Religious outlook", d.get("partnerValues")), ("Preferred location", d.get("partnerLocation")),
        ("Family background", d.get("partnerFamily")), ("Age range", d.get("partnerAge")),
        ("Preferred height", d.get("partnerHeight")), ("Other preferences", d.get("partnerOther")),
    ]
    if any(present(v) for _, v in partner):
        rows = "".join(f'<article class="partner-item"><span>{l}</span><strong>{e(v)}</strong></article>' for l, v in partner if present(v))
        parts.append(
            f'<section class="public-section">{heading("Shared hopes", "Life Partner Expectations", "sparkles")}'
            f'<div class="partner-grid">{rows}</div></section>'
        )

    parts.append(
        "</div>"
        '<footer class="public-footer"><div class="public-footer-mark">✦</div>'
        "<p>May this introduction begin with respect, sincerity, and Allah's blessing.</p>"
        "<span>Marriage Profile · Private Family Introduction</span></footer></main>"
    )
    return "".join(parts)


FONTS = (
    "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter:wght@400;500;600;700"
    "&family=Noto+Naskh+Arabic:wght@500&family=Playfair+Display:wght@600;700&display=swap"
)

AUTO_HEIGHT = """
<script>
  function fit() {
    var h = Math.ceil(document.querySelector('.public-profile').getBoundingClientRect().height);
    if (window.frameElement) window.frameElement.style.height = h + 'px';
  }
  window.addEventListener('load', fit);
  window.addEventListener('resize', fit);
  new ResizeObserver(fit).observe(document.querySelector('.public-profile'));
  if (document.fonts) document.fonts.ready.then(fit);
</script>
"""

data = json.loads((ROOT / "biodata_public.json").read_text(encoding="utf-8"))
css = (ROOT / "profile.css").read_text(encoding="utf-8")

page = (
    '<!doctype html><html lang="en"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width, initial-scale=1">'
    f'<link href="{FONTS}" rel="stylesheet"><style>{css}'
    "html, body { min-height: 0 !important; height: auto !important; }"
    ".public-profile { min-height: 0 !important; }</style></head>"
    f"<body>{build_body(data)}{AUTO_HEIGHT}</body></html>"
)

components.html(page, height=2600, scrolling=False)
