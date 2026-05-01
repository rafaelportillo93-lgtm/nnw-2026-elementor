#!/usr/bin/env python3
"""
Generates nnw-template.json — an Elementor Pro importable template
for the National Nursing Week 2026 page body.

Each text element, button, image, and card uses a separate widget so
the user can click and edit individually inside Elementor. Visual
styling is handled by the companion nnw-styles.css file via CSS
classes attached to each element.
"""
import json
import uuid


def gid():
    return uuid.uuid4().hex[:7]


# ── Widget builders ──────────────────────────────────────────────

def heading(title, size="h2", align=None, classes=None):
    s = {"title": title, "header_size": size}
    if align:
        s["align"] = align
    if classes:
        s["_css_classes"] = classes
    return {"id": gid(), "elType": "widget", "settings": s,
            "elements": [], "widgetType": "heading"}


def text(content, classes=None):
    s = {"editor": content}
    if classes:
        s["_css_classes"] = classes
    return {"id": gid(), "elType": "widget", "settings": s,
            "elements": [], "widgetType": "text-editor"}


def htmlw(content, classes=None):
    s = {"html": content}
    if classes:
        s["_css_classes"] = classes
    return {"id": gid(), "elType": "widget", "settings": s,
            "elements": [], "widgetType": "html"}


def btn(label, link="#", classes=None, align=None):
    s = {
        "text": label,
        "link": {"url": link, "is_external": "", "nofollow": ""},
    }
    if classes:
        s["_css_classes"] = classes
    if align:
        s["align"] = align
    return {"id": gid(), "elType": "widget", "settings": s,
            "elements": [], "widgetType": "button"}


def img(url, alt="", classes=None):
    s = {
        "image": {"url": url, "id": ""},
        "image_size": "full",
    }
    if alt:
        s["image_alt"] = alt
    if classes:
        s["_css_classes"] = classes
    return {"id": gid(), "elType": "widget", "settings": s,
            "elements": [], "widgetType": "image"}


def icon_list(items, classes=None, color="#0E8181"):
    s = {
        "icon_list": [
            {
                "_id": gid(),
                "text": item,
                "selected_icon": {"value": "fas fa-check",
                                  "library": "fa-solid"},
            }
            for item in items
        ],
        "icon_color": color,
        "space_between": {"unit": "px", "size": 14, "sizes": []},
    }
    if classes:
        s["_css_classes"] = classes
    return {"id": gid(), "elType": "widget", "settings": s,
            "elements": [], "widgetType": "icon-list"}


def col(widgets, size=100, classes=None, inner=False):
    s = {"_column_size": size, "_inline_size": None}
    if classes:
        s["_css_classes"] = classes
    return {"id": gid(), "elType": "column", "settings": s,
            "elements": widgets, "isInner": inner}


def sec(columns, classes=None, structure="10", inner=False):
    s = {"structure": structure}
    if classes:
        s["_css_classes"] = classes
    return {"id": gid(), "elType": "section", "settings": s,
            "elements": columns, "isInner": inner}


# ── Section 1: HERO ──────────────────────────────────────────────

hero = sec([
    col([
        heading("May 11–17, 2026", size="div", align="center",
                classes="nnw-hero-badge"),
        heading("Honouring Nurses<br>Across Atlantic Canada",
                size="h1", align="center", classes="nnw-hero-h1"),
        heading('"The Power of Nurses to Transform Health"',
                size="div", align="center", classes="nnw-hero-quote"),
        text("<p>National Nursing Week 2026 is an opportunity to recognise "
             "the vital role nurses play in improving health, advancing "
             "wellness, and strengthening communities. In First Nations "
             "communities, nurses are the heart of care.</p>",
             classes="nnw-hero-body"),
        sec([
            col([
                btn("View Events", "#nnw-events", classes="nnw-btn-red"),
                btn("Download Resources", "#nnw-toolkit",
                    classes="nnw-btn-red"),
            ], size=100, inner=True, classes="nnw-hero-btns-col"),
        ], classes="nnw-hero-btns", structure="10", inner=True),
    ], size=100),
], classes="nnw-hero", structure="10")


# ── Section 2: THIS YEAR'S THEME ─────────────────────────────────

theme_left = col([
    heading("This Year's Theme", size="div", classes="nnw-label nnw-label-red"),
    heading("The Power of Nurses to Transform Health",
            size="h2", classes="nnw-h2"),
    htmlw(
        '<blockquote class="nnw-blockquote">'
        '<p>"Nurses are the heart of care, walking alongside individuals, '
        'families, and communities."</p>'
        '<cite>National Nursing Week 2026</cite>'
        '</blockquote>',
        classes="nnw-blockquote-wrap"),
    text("<p>This year's theme celebrates nurses as leaders, knowledge "
         "keepers, advocates, and partners in care. In First Nations "
         "communities, nurses walk alongside individuals, families, and "
         "communities, supporting holistic models of health grounded in "
         "culture, connection, and self-determination.</p>",
         classes="nnw-theme-text"),
    text("<p>National Nursing Week 2026 takes place from Monday, May 11, "
         "to Sunday, May 17, and is an occasion to reflect on the "
         "extraordinary impact nurses have across communities and lives.</p>",
         classes="nnw-theme-text"),
], size=50)

theme_right = col([
    img("https://placehold.co/600x560/c8dede/7aadad?text=Nurses+Photo",
        alt="Nurses across Atlantic Canada",
        classes="nnw-theme-image"),
], size=50)

theme = sec([theme_left, theme_right], classes="nnw-theme", structure="20")


# ── Section 3: NURSES IN FIRST NATIONS HEALTH ────────────────────

def stat_card(num, title, body):
    return col([
        heading(num, size="div", classes="nnw-stat-num"),
        heading(title, size="div", classes="nnw-stat-title"),
        text(f"<p>{body}</p>", classes="nnw-stat-body"),
    ], size=25, inner=True, classes="nnw-stat-card")


fnh = sec([
    col([
        heading("Why This Week Matters", size="div",
                classes="nnw-label nnw-label-red"),
        heading("Nurses in First Nations Health", size="h2",
                classes="nnw-h2"),
        text("<p>Nurses working in First Nations communities build "
             "relationships, advocate for equity, and support wellness in "
             "ways that honour Indigenous values and ways of knowing.</p>",
             classes="nnw-section-intro"),
        sec([
            stat_card("01", "Trust-Based Relationships",
                      "Building long-term relationships that support "
                      "continuity of care across generations and families."),
            stat_card("02", "Culturally Safe Care",
                      "Delivering culturally safe, trauma-informed, and "
                      "community-centred services grounded in dignity."),
            stat_card("03", "Equity and Advocacy",
                      "Advocating for equity, access, and system change in "
                      "response to the ongoing impacts of colonisation."),
            stat_card("04", "Lifelong Wellness",
                      "Supporting wellness across the lifespan, from prenatal "
                      "care to Elders' care, with compassion at the centre."),
        ], classes="nnw-stats-grid", structure="40", inner=True),
    ], size=100),
], classes="nnw-fnh", structure="10")


# ── Section 4: INDIGENOUS NURSING LEADERSHIP ─────────────────────

ind_left = col([
    heading("Indigenous Nurses Day", size="div",
            classes="nnw-label nnw-label-white"),
    heading("Honouring Indigenous Nursing Leadership",
            size="h2", classes="nnw-h2-white"),
    text("<p>Indigenous Nurses Day (April 10) is a nationally recognised "
         "day to honour and celebrate the extraordinary contributions of "
         "First Nations, Inuit, and Métis nurses across Canada.</p>",
         classes="nnw-indigenous-text"),
    text("<p>Indigenous nurses strengthen First Nations health by integrating "
         "cultural knowledge into practice, advancing strength-based and "
         "community-centred approaches to care, and fostering culturally "
         "safer health-care environments grounded in dignity, respect, and "
         "relationship.</p>", classes="nnw-indigenous-text"),
    text("<p>This day also serves as a reminder of the shared responsibility "
         "of nurses and health systems to address the ongoing impacts of "
         "colonialism, and to advance Truth and Reconciliation in everyday "
         "practice.</p>", classes="nnw-indigenous-text"),
], size=50)

info_card_1 = sec([
    col([
        heading("Charlotte Edith Anderson Monture", size="h4",
                classes="nnw-info-card-title"),
        heading("Kanien'kehá:ka · First Indigenous Registered Nurse in Canada",
                size="div", classes="nnw-info-card-subtitle"),
        text("<p>Indigenous Nurses Day honours the legacy of Charlotte Edith "
             "Anderson Monture, a Kanien'kehá:ka woman and the first "
             "Indigenous registered nurse in Canada, whose leadership and "
             "courage continue to inspire the nursing profession today.</p>",
             classes="nnw-info-card-body"),
    ], size=100, inner=True),
], classes="nnw-info-card", structure="10", inner=True)

info_card_2 = sec([
    col([
        heading("The Path: Your Journey Through Indigenous Canada",
                size="h4", classes="nnw-info-card-title"),
        text("<p>The Canadian Nurses Association partners with NVision Insight "
             "Group to offer this cultural awareness course, supporting "
             "nurses in building understanding, accountability, and "
             "meaningful change in practice.</p>",
             classes="nnw-info-card-body"),
        btn("Access the Course", "#",
            classes="nnw-btn-red nnw-btn-small"),
    ], size=100, inner=True),
], classes="nnw-info-card", structure="10", inner=True)

ind_right = col([info_card_1, info_card_2], size=50)

indigenous = sec([ind_left, ind_right],
                 classes="nnw-indigenous", structure="20")


# ── Section 5: EVENTS (3 × 3) ────────────────────────────────────

def event_card(day, num, month, time_or_loc, time_is_location, title,
               body, speaker, tag1_text, tag1_red, tag2_text=None):
    """time_is_location=True renders the chip style. Returns a column
    with a single HTML widget so the card stays one editable unit."""
    if time_is_location:
        time_html = (f'<span class="nnw-event-location">'
                     f'{time_or_loc}</span>')
    else:
        time_html = (f'<span class="nnw-event-time">{time_or_loc}</span>')

    speaker_html = (f'<p class="nnw-event-speaker">{speaker}</p>'
                    if speaker else '')

    tag1_class = "nnw-tag-red" if tag1_red else "nnw-tag-teal"
    tags_html = f'<span class="nnw-tag {tag1_class}">{tag1_text}</span>'
    if tag2_text:
        tags_html += f'<span class="nnw-tag nnw-tag-teal">{tag2_text}</span>'

    card = (
        '<article class="nnw-event-card">'
        '<header class="nnw-event-head">'
        '<div class="nnw-event-date-col">'
        f'<span class="nnw-event-day">{day}</span>'
        f'<span class="nnw-event-num">{num}</span>'
        f'<span class="nnw-event-month">{month}</span>'
        '</div>'
        '<div class="nnw-event-divider"></div>'
        '<div class="nnw-event-title-col">'
        f'{time_html}'
        f'<h4>{title}</h4>'
        '</div>'
        '</header>'
        '<div class="nnw-event-body">'
        f'<p>{body}</p>'
        f'{speaker_html}'
        f'<div class="nnw-event-tags">{tags_html}</div>'
        '</div>'
        '</article>'
    )
    return col([htmlw(card, classes="nnw-event-widget")],
               size=33, inner=True)


events_data = [
    ("Mon", "11", "May", "1:00 PM ET", False,
     "The Leadership of Indigenous Nurses: Uplifting the Next 7 Generations",
     "Presentation and facilitated discussion on intergenerational mentorship and supporting Indigenous nurses in educational institutions.",
     "<strong>Dr. Erica (Samma) Hurley, RN, PhD</strong> — Asst. Professor, Memorial University",
     "Webinar", True, "Register"),
    ("Tue", "12–14", "May", "In-Person · Dartmouth, NS", True,
     "Atlantic First Nations Community Health Nursing Workshop",
     "Health professionals across Atlantic First Nations communities gather for professional development, connection, and knowledge-sharing.",
     "", "In-Person", True, "View Agenda"),
    ("Tue", "12", "May", "12:00 PM ET", False,
     "The Power of Nursing Leadership in Politics",
     "CNA leadership in conversation with Ministers of Health on how nursing experience shapes public policy.",
     "<strong>Hon. Michelle Thompson, MLA, RN</strong> — NS Minister of Health<br><strong>Hon. Lesa Semmler, MLA, RN</strong> — NWT Minister of Health",
     "Webinar", True, "Register"),
    ("Tue", "12", "May", "12:00 PM – 2:00 PM ET", False,
     "2026 ISC Annual Award of Excellence in Nursing Ceremony",
     "Save the Date! The event program, poster and registration link will be shared shortly. Stay tuned for details on this special celebration.",
     "", "Ceremony", True, None),
    ("Wed", "13", "May", "10:00 – 11:30 AM ET", False,
     "Let's Talk",
     "A facilitated conversation on timely topics in nursing practice. Full details and speakers to be announced.",
     "", "Webinar", True, "Register"),
    ("Wed", "13", "May", "1:00 PM ET", False,
     "Students and Early Career Nurses: National &amp; Global Leadership",
     "Celebrating Canada's impact on the global stage with the SECN Alliance and the Canadian Nursing Students' Association.",
     "<strong>Scarlett Montserrat Sanabria-Ramos</strong> — President, CNSA",
     "Webinar", True, "Register"),
    ("Thu", "14", "May", "1:00 PM ET", False,
     "The Power and Impact of Nurses Specialised in Wound, Ostomy and Continence Care",
     "How specialised nursing empowers patients, mentors health-care teams, and drives evidence-informed practice.",
     "<strong>Dr. Kimberly LeBlanc, PhD, RN, NSWOC, FAAN</strong> — President, CNA Board",
     "Webinar", True, "Register"),
    ("Fri", "15", "May", "1:00 PM ET", False,
     "The Knowledge Process Model",
     "A knowledge-based staffing framework to bridge the gap between practical and registered nurses, built around patient needs.",
     "<strong>Dianne Martin, RPN, RN, MA, FCAN</strong> — CEO, WoRPN",
     "Webinar", True, "Register"),
    ("Tue", "12", "May", "12:00 PM ET", False,
     "Free CASN Webinar – Advancing Equity Through Decentralized Nursing Education",
     "A free webinar from the Canadian Association of Schools of Nursing exploring decentralized models of nursing education and their role in advancing health equity across Canada.",
     "<strong>Dr. Leigh Chapman</strong> — Canada's Chief Nursing Officer",
     "Webinar", True, "Register"),
]

event_rows = []
for r in range(0, 9, 3):
    row_cards = [event_card(*events_data[i]) for i in range(r, r + 3)]
    event_rows.append(sec(row_cards, classes="nnw-events-row",
                          structure="30", inner=True))

events = sec([
    col([
        heading("Schedule", size="div", classes="nnw-label nnw-label-red"),
        heading("National Nursing Week Events", size="h2", classes="nnw-h2"),
        text("<p>Nine events across five days of presentations, workshops, "
             "and conversations. All webinars are virtual and free to "
             "attend.</p>", classes="nnw-section-intro"),
        *event_rows,
    ], size=100),
], classes="nnw-events", structure="10")


# ── Section 6: SHARE YOUR THANKS ─────────────────────────────────

thanks_pills_html = (
    '<div class="nnw-thanks-pills">'
    '<span class="nnw-thanks-pill">"Thank you for always showing up"</span>'
    '<span class="nnw-thanks-pill">"You made such a difference"</span>'
    '<span class="nnw-thanks-pill">"We see you, we appreciate you"</span>'
    '</div>'
)

thanks = sec([
    col([
        heading("Share Your Thanks", size="h2", align="center",
                classes="nnw-thanks-h2"),
        text("<p>Nurses give so much of themselves, every single day. Take "
             "a moment to share a memory, a thank you, or a simple message "
             "of appreciation. Let's flood this board with kindness.</p>",
             classes="nnw-thanks-body"),
        htmlw(thanks_pills_html, classes="nnw-thanks-pills-wrap"),
        btn("Post to the Gratitude Board", "#",
            classes="nnw-btn-red", align="center"),
    ], size=100),
], classes="nnw-thanks", structure="10")


# ── Section 7: PLANNING / TOOLKIT ────────────────────────────────

toolkit_left = col([
    heading("Downloadable Resources", size="div",
            classes="nnw-label nnw-label-red"),
    heading("Planning activities for National Nursing Week 2026?",
            size="h2", classes="nnw-h2"),
    text("<p>Download the official CNA toolkit to help you celebrate and "
         "recognise the impact of nurses at your workplace, clinic, or in "
         "your community. Everything you need to show your appreciation "
         "and spread the word.</p>", classes="nnw-toolkit-text"),
    btn("Download the Toolkit", "#", classes="nnw-btn-red"),
    htmlw('<div class="nnw-hashtags">Share with '
          '<a href="#">#CNA2026</a> <a href="#">#NursingWeek2026</a> '
          '<a href="#">#ThePowerofNurses</a></div>',
          classes="nnw-hashtags-wrap"),
], size=50)

toolkit_right = col([
    icon_list([
        "Social media graphics for Instagram, Facebook, X, and LinkedIn",
        "Printable posters for your workplace or community space",
        "Shareable digital resources for your team or clinic",
        "Campaign assets aligned with the national theme",
    ], classes="nnw-checklist"),
], size=50)

toolkit = sec([toolkit_left, toolkit_right],
              classes="nnw-toolkit", structure="20")


# ── Section 8: OTHER LEARNING OPPORTUNITIES ──────────────────────

def learning_card(tag, title, body):
    return col([
        heading(tag, size="div", classes="nnw-tag-small"),
        heading(title, size="h4", classes="nnw-learning-card-title"),
        text(f"<p>{body}</p>", classes="nnw-learning-card-body"),
    ], size=33, inner=True, classes="nnw-learning-card")


learning = sec([
    col([
        heading("Professional Development", size="div",
                classes="nnw-label nnw-label-red"),
        heading("Other Learning Opportunities", size="h2", classes="nnw-h2"),
        text("<p>Beyond National Nursing Week, these resources support "
             "ongoing learning, wellness, and professional growth for "
             "nurses across Canada.</p>", classes="nnw-section-intro"),
        sec([
            learning_card(
                "Webinar Series",
                "Supporting and Sustaining the Mental Health and Wellness of Our Nursing Workforce",
                "A three-part series by the Canadian Nurses Association, "
                "Canadian Federation of Mental Health Nurses and Canadian "
                "Federation of Nurses Unions."),
            learning_card(
                "Cultural Awareness",
                "The Path: Your Journey Through Indigenous Canada",
                "A cultural awareness course through a CNA and NVision "
                "Insight Group partnership, supporting nurses in building "
                "understanding, accountability, and meaningful change."),
            learning_card(
                "Past Webinars",
                "2025 Nursing Week Webinar Recordings",
                'Sessions include "The Power of Nurses to Transform Care '
                'with AI," "Transforming Health, Our Future and Our Planet," '
                'and "Nurses Transforming Health Through Patient Safety '
                'Leadership."'),
        ], classes="nnw-learning-grid", structure="30", inner=True),
    ], size=100),
], classes="nnw-learning", structure="10")


# ── Section 9: CNA CONFERENCE 2026 ───────────────────────────────

cna_inner_left = col([
    heading("Mark Your Calendar", size="div",
            classes="nnw-label nnw-label-white"),
    heading("CNA Conference 2026", size="h3", classes="nnw-cna-card-h3"),
    text("<p>The first national nursing conference organised by CNA in "
         "eight years is coming to Winnipeg. Join nurses from across "
         "Canada for three days of connection, learning, and leadership.</p>",
         classes="nnw-cna-desc"),
    heading("September 21–23, 2026", size="div", classes="nnw-cna-detail"),
    heading("Winnipeg, MB", size="div", classes="nnw-cna-detail"),
], size=66, inner=True)

cna_inner_right = col([
    btn("Register Now", "#", classes="nnw-btn-cna-white"),
], size=33, inner=True, classes="nnw-cna-btn-col")

cna_card_inner = sec([cna_inner_left, cna_inner_right],
                     classes="nnw-cna-card",
                     structure="21", inner=True)

cna_footer = sec([
    col([cna_card_inner], size=100),
], classes="nnw-cna-footer", structure="10")


# ── Assemble template ────────────────────────────────────────────

template = {
    "version": "0.4",
    "title": "National Nursing Week 2026",
    "type": "page",
    "content": [
        hero,
        theme,
        fnh,
        indigenous,
        events,
        thanks,
        toolkit,
        learning,
        cna_footer,
    ],
    "page_settings": [],
}

with open("nnw-template.json", "w", encoding="utf-8") as f:
    json.dump(template, f, ensure_ascii=False, indent=2)

print("Wrote nnw-template.json — sections:", len(template["content"]))
