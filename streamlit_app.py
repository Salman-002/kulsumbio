import json
from pathlib import Path

import streamlit as st

DATA_FILE = Path(__file__).parent / "biodata_public.json"

st.set_page_config(page_title="Marriage Profile | Kulsum Shaikh", page_icon="✦", layout="centered")

st.markdown(
    """
    <style>
      .block-container { max-width: 820px; padding-top: 2rem; }
      .arabic { text-align: center; font-size: 1.8rem; direction: rtl; color: #1f5f4a; }
      .eyebrow { text-align: center; letter-spacing: .25em; color: #b08a3e; font-size: .8rem; margin: 0; }
      .name { text-align: center; font-size: 2.2rem; font-weight: 700; color: #1f3d33; margin: .2rem 0 .8rem; }
      .intro { text-align: center; color: #444; font-size: 1.05rem; line-height: 1.6; }
      .chips { text-align: center; margin: 1rem 0 2rem; }
      .chip { display: inline-block; padding: .25rem .8rem; margin: .2rem; border-radius: 999px;
              background: #eef5f1; color: #1f5f4a; font-size: .9rem; }
      .item { background: #fafaf7; border: 1px solid #ece7da; border-radius: 12px; padding: .7rem 1rem; margin-bottom: .6rem; }
      .item small { display: block; color: #8a7a55; text-transform: uppercase; letter-spacing: .08em; font-size: .7rem; }
      .item strong { color: #1f3d33; }
      .footer { text-align: center; color: #777; margin-top: 3rem; font-style: italic; }
    </style>
    """,
    unsafe_allow_html=True,
)


def load():
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def present(value):
    return bool(str(value or "").strip())


def render_items(pairs, columns=2):
    pairs = [(label, value) for label, value in pairs if present(value)]
    cols = st.columns(columns)
    for index, (label, value) in enumerate(pairs):
        cols[index % columns].markdown(
            f'<div class="item"><small>{label}</small><strong>{value}</strong></div>',
            unsafe_allow_html=True,
        )


d = load()

st.markdown('<div class="arabic">بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ</div>', unsafe_allow_html=True)
st.markdown('<p class="eyebrow">MARRIAGE PROFILE</p>', unsafe_allow_html=True)
st.markdown(f'<div class="name">{d["fullName"]}</div>', unsafe_allow_html=True)

if present(d.get("photo")):
    st.image(d["photo"], width=220)

if present(d.get("introduction")):
    st.markdown(f'<p class="intro">{d["introduction"]}</p>', unsafe_allow_html=True)

chips = [d.get("location"), d.get("maritalStatus"), d.get("employmentStatus")]
st.markdown(
    '<div class="chips">' + "".join(f'<span class="chip">{c}</span>' for c in chips if present(c)) + "</div>",
    unsafe_allow_html=True,
)

st.subheader("Personal Profile")
render_items([
    ("Marital status", d.get("maritalStatus")),
    ("Religion", d.get("religion")),
    ("Mother tongue", d.get("motherTongue")),
    ("Languages", d.get("languages")),
    ("Nationality", d.get("nationality")),
    ("Current location", d.get("location")),
    ("Hometown", d.get("hometown")),
    ("Employment", d.get("employmentStatus")),
])

st.subheader("Family Background")
render_items([
    ("Father", d.get("fatherName")),
    ("Father's occupation", " — ".join(filter(present, [d.get("fatherOccupation"), d.get("fatherDetails")]))),
    ("Mother", d.get("motherName")),
    ("Mother's occupation", d.get("motherOccupation")),
])
siblings = [("Brother", p) for p in d.get("brothers", [])] + [("Sister", p) for p in d.get("sisters", [])]
render_items([
    (role, f'{p["name"]} ({" • ".join(filter(present, [p.get("education"), p.get("occupation"), p.get("location")]))})')
    for role, p in siblings if present(p.get("name"))
])

if d.get("education"):
    st.subheader("Education")
    for item in d["education"]:
        render_items([(item.get("degree") or "Qualification", item.get("qualification")), ("Institution", item.get("institution"))])

st.subheader("Life Partner Expectations")
render_items([
    ("Education", d.get("partnerEducation")),
    ("Profession", d.get("partnerProfession")),
    ("Religious outlook", d.get("partnerValues")),
    ("Preferred location", d.get("partnerLocation")),
    ("Family background", d.get("partnerFamily")),
])

st.markdown(
    '<p class="footer">May this introduction begin with respect, sincerity, and Allah\'s blessing.<br>'
    "Marriage Profile · Private Family Introduction</p>",
    unsafe_allow_html=True,
)
