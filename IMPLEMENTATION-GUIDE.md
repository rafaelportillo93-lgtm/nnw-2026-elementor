# National Nursing Week 2026 — Elementor Pro Implementation Guide

You're getting **three files**:

| File | Purpose |
|---|---|
| `nnw-template.json` | Elementor importable template — all 9 page sections with native widgets you can edit |
| `nnw-styles.css` | Companion stylesheet (typography, card layouts, brand colors, responsive rules) |
| `IMPLEMENTATION-GUIDE.md` | This file |

The template only contains **page body content** — your existing site header and footer are untouched.

---

## 1. Step-by-step import

### 1a. Add the Google Fonts (once, site-wide)

The design uses **Lora** (headings) and **DM Sans** (body). The cleanest place to load them is via Elementor's built-in font loader so they're cached site-wide:

1. Go to **Elementor → Site Settings → Global Fonts**
2. Confirm Lora and DM Sans are listed. If not, the easiest path is:
3. **WP Admin → Appearance → Customize → Additional CSS**, paste at the very top:

```css
@import url('https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,600;0,700;1,400&family=DM+Sans:ital,wght@0,300;0,400;0,500;0,600;1,400&display=swap');
```

(Or use a plugin like *Custom Fonts* / *OMGF* if you prefer self-hosting — the names you need are `Lora` and `DM Sans`.)

### 1b. Add the companion CSS

The recommended location is **Elementor → Site Settings → Custom CSS** (Pro feature, applies site-wide but our selectors only match the NNW classes so nothing else is affected).

1. Open **Elementor editor on any page → top-left hamburger → Site Settings → Custom CSS**
2. Paste the **entire contents of `nnw-styles.css`**
3. Click **Update**

If your site doesn't use Site Settings Custom CSS, alternatives in priority order:

- **Appearance → Customize → Additional CSS** (theme-level, also fine)
- **Child theme `style.css`** (best for version control, but requires FTP/file access)

> Avoid pasting it into per-page Custom CSS — the events grid auto-equalisation and responsive rules need to be available everywhere this template is used.

### 1c. Import the template JSON

1. **WP Admin → Templates → Saved Templates** (under the Elementor or Templates menu)
2. Click **Import Templates** (top of the page)
3. Choose **`nnw-template.json`** → click **Import Now**
4. The template now appears in your Saved Templates list as **"National Nursing Week 2026"**

### 1d. Insert it into the page

1. **Pages → Add New** (or open the existing page you want to use)
2. Set the **Page Attributes → Template** to **"Elementor Canvas"** (no header/footer) **or** keep your theme's default if you want the site header/footer to render. The template itself works either way — it just contains body content.
3. Click **Edit with Elementor**
4. In the editor, click the **folder icon** in the canvas (or **+ → Templates**)
5. Switch to the **My Templates** tab
6. Find **"National Nursing Week 2026"** → click **Insert**
7. Click **Update / Publish** to save

### 1e. Verify

Preview the page. You should see the 9 sections in this order:

1. Hero (teal, "Honouring Nurses Across Atlantic Canada")
2. This Year's Theme (white, two columns)
3. Nurses in First Nations Health (off-white, 4 stat cards)
4. Indigenous Nursing Leadership (teal, two columns)
5. National Nursing Week Events (white, 3 × 3 grid)
6. Share Your Thanks (teal, centered)
7. Planning / Toolkit (mint-tinted, two columns)
8. Other Learning Opportunities (white, 3 cards)
9. CNA Conference 2026 (mint-tinted, banner card)

---

## 2. Image placeholders to replace

The template ships with one placeholder image (using `placehold.co`). Swap it for the real photo once you have it.

| Section | Suggested filename | Recommended dimensions | Aspect | Notes |
|---|---|---|---|---|
| Theme — main photo | `nnw-2026-theme-photo.jpg` | **600 × 560 px** (or 2× retina = 1200 × 1120) | ~1.07:1 (close to square) | The right-hand visual in section 2. JPEG, 80% quality, ≤ 250 KB |

To replace:

1. Open the page in Elementor
2. Scroll to the **This Year's Theme** section
3. Click the placeholder image (right column)
4. In the left panel: **Choose Image** → upload your photo → **Insert Media**
5. Set alt text to something descriptive (e.g. *"A nurse in conversation with a patient in a community clinic"*)
6. Click **Update**

> If you also want photos on the event cards or elsewhere later, those event cards are HTML widgets — open the card and you can add an `<img>` inline.

---

## 3. Elementor global settings to check

Most of the styling is handled by `nnw-styles.css`, so you don't *have* to touch global settings. But two are worth a look:

### Content Width
- **Site Settings → Layout → Content Width**: any value is fine — our CSS forces NNW sections to a `max-width: 1100px` container regardless.

### Default Heading Sizes
- **Site Settings → Typography → System Fonts**: leave as-is. Per-widget CSS classes override what we need.

### Page-level setting (per page using the template)
- **Page Settings → Hide Title**: set to **Yes** if your theme renders the page title above content (we already have a hero).
- **Page Settings → Page Layout** (if available): "Elementor Full Width" or "Elementor Canvas" works best so the hero can go edge-to-edge.

---

## 4. How the brand colors work

All the colors are CSS variables defined at the top of `nnw-styles.css`:

```css
:root {
  --nnw-teal:       #0E8181;   /* primary */
  --nnw-teal-2:     #299191;   /* card highlight */
  --nnw-teal-mint:  #cbe8db;   /* blockquote */
  --nnw-teal-soft:  #c8dede;   /* image bg */
  --nnw-red:        #a63a31;   /* accents, buttons */
  --nnw-red-hover:  #8c2e26;
  --nnw-off-white:  #f4faf9;
  --nnw-text:       #1a2422;
  --nnw-text-soft:  #4a5e5b;
  --nnw-border:     #d0e8e4;
}
```

Change a value once and it cascades through the entire template.

---

## 5. Editing structure — what's a native widget vs. an HTML widget

Most elements are **native Elementor widgets** so you can edit text directly in the panel. The exceptions, where the design needed structural HTML, are noted below:

| Element | Widget type | How to edit |
|---|---|---|
| Hero badge / headline / quote / body / buttons | Heading, Text Editor, Button | Click the widget, edit in left panel |
| Theme blockquote | HTML widget | Click → Advanced → HTML field |
| Theme image | Image | Click → Choose Image |
| Stat cards (4) | Heading + Heading + Text Editor per card | Each piece edits independently |
| Indigenous info cards (2) | Heading + Heading + Text Editor + Button | Native widgets inside an Inner Section |
| **Event cards (9)** | **HTML widget per card** | Click the card → Advanced → HTML field. Edit text in place. |
| Thanks pills | HTML widget | One widget, three pill spans inside |
| Toolkit checklist | Icon List | Add/remove/reorder items in the Items panel |
| Learning cards (3) | Heading + Heading + Text Editor per card | Native widgets |
| CNA conference card | Heading + Text Editor + Button | Native widgets in an Inner Section |

> **Why the event cards are HTML widgets:** their teal-header / white-body split with a date column, divider, and tag row was too custom for native widgets to hit pixel-perfect without 5+ nested containers per card. The HTML markup is short and predictable — you can edit any part by hand.

The script that generated the JSON is checked in as `build_template.py`. If you ever need to regenerate (e.g. after a content rewrite), edit that file and run `python3 build_template.py`.

---

## 6. Updating event cards

Each event card is one HTML widget. The structure is:

```html
<article class="nnw-event-card">
  <header class="nnw-event-head">
    <div class="nnw-event-date-col">
      <span class="nnw-event-day">Mon</span>      <!-- day name -->
      <span class="nnw-event-num">11</span>       <!-- date number -->
      <span class="nnw-event-month">May</span>
    </div>
    <div class="nnw-event-divider"></div>
    <div class="nnw-event-title-col">
      <span class="nnw-event-time">1:00 PM ET</span>     <!-- time -->
      <h4>Event title here</h4>                          <!-- title -->
    </div>
  </header>
  <div class="nnw-event-body">
    <p>Description paragraph.</p>
    <p class="nnw-event-speaker"><strong>Name</strong> — Affiliation</p>
    <div class="nnw-event-tags">
      <span class="nnw-tag nnw-tag-red">Webinar</span>
      <span class="nnw-tag nnw-tag-teal">Register</span>
    </div>
  </div>
</article>
```

For an in-person event, swap the `<span class="nnw-event-time">…</span>` for `<span class="nnw-event-location">In-Person · Dartmouth, NS</span>` (same place, different class — the location version renders as a chip).

---

## 7. Troubleshooting

**Fonts look wrong after import.**
The Google Fonts import (step 1a) hasn't run yet. Hard-refresh the page (Cmd+Shift+R / Ctrl+Shift+R) to clear the font cache.

**Sections look unstyled / un-themed.**
The CSS file (step 1b) isn't loaded. Confirm it's pasted into Site Settings → Custom CSS or theme Additional CSS, and the page has been hard-refreshed.

**Event cards in the second/third row don't line up.**
Browser hadn't finished painting when the row was measured. Hard-refresh — the CSS uses flex `height: 100%` so cards equalise within each row automatically; no JS required.

**Theme image is still the gray placeholder after replacing.**
Make sure you clicked **Update** in Elementor (top-right). Also check the WordPress Media Library that the new image actually uploaded.

**Colors don't match.**
The CSS variables in step 4 are the single source of truth. If a teal looks off somewhere, search the CSS for that hex value and update the variable rather than hard-coded values.
