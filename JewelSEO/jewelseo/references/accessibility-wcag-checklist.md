# WCAG 2.1 AA Checklist for Jewelry E-Commerce

**Used by:** jewelseo-accessibility
**Purpose:** WCAG 2.1 AA compliance checklist adapted for jewelry websites

---

## Quick Reference — WCAG 2.1 Level AA Requirements

### Perceivable

**1.1 Text Alternatives**
- [ ] 1.1.1 Non-text content has text alternative (alt text on all images)

**1.2 Time-based Media**
- [ ] 1.2.1 Audio-only / video-only has text alternative
- [ ] 1.2.2 Captions on pre-recorded video
- [ ] 1.2.4 Live captions on live video
- [ ] 1.2.5 Audio description on pre-recorded video

**1.3 Adaptable**
- [ ] 1.3.1 Info and relationships conveyed via semantic structure (proper headings, lists)
- [ ] 1.3.2 Meaningful sequence (reading order makes sense when CSS removed)
- [ ] 1.3.3 Sensory characteristics not sole instruction method (not "the red button")
- [ ] 1.3.4 Orientation not restricted to portrait/landscape
- [ ] 1.3.5 Input purpose identified (autocomplete attributes on form fields)

**1.4 Distinguishable**
- [ ] 1.4.1 Color not only visual means of conveying information
- [ ] 1.4.2 Audio auto-play has control to pause/stop/mute
- [ ] 1.4.3 Contrast ratio ≥ 4.5:1 for normal text; ≥ 3:1 for large text
- [ ] 1.4.4 Text resizable to 200% without loss of content
- [ ] 1.4.5 Images of text avoided (use actual text not text-in-image)
- [ ] 1.4.10 Reflow: content usable at 320px width without horizontal scroll (except tables/images)
- [ ] 1.4.11 Non-text contrast ≥ 3:1 for UI components and graphical objects
- [ ] 1.4.12 Text spacing adjustable (letter, word, line, paragraph spacing)
- [ ] 1.4.13 Content on hover/focus (tooltips) dismissible, hoverable, persistent

### Operable

**2.1 Keyboard Accessible**
- [ ] 2.1.1 All functionality available via keyboard
- [ ] 2.1.2 No keyboard trap (user can navigate away from any component)
- [ ] 2.1.4 Character key shortcuts can be remapped or disabled

**2.2 Enough Time**
- [ ] 2.2.1 Timing adjustable (sessions don't expire too quickly; warning provided)
- [ ] 2.2.2 Pause, stop, hide controls for moving/blinking content

**2.3 Seizures**
- [ ] 2.3.1 Content doesn't flash more than 3 times/second

**2.4 Navigable**
- [ ] 2.4.1 Skip navigation link (bypass blocks)
- [ ] 2.4.2 Page has meaningful title
- [ ] 2.4.3 Focus order logical and meaningful
- [ ] 2.4.4 Link purpose clear from context
- [ ] 2.4.5 Multiple ways to find pages (search, sitemap, navigation)
- [ ] 2.4.6 Headings and labels descriptive
- [ ] 2.4.7 Focus visible (keyboard focus indicator visible)

### Understandable

**3.1 Readable**
- [ ] 3.1.1 Language of page specified (`lang` attribute on `<html>`)
- [ ] 3.1.2 Language of parts specified when language changes inline

**3.2 Predictable**
- [ ] 3.2.1 Focus doesn't cause unexpected context change
- [ ] 3.2.2 Input doesn't cause unexpected context change
- [ ] 3.2.3 Navigation consistent across pages
- [ ] 3.2.4 Components labeled consistently

**3.3 Input Assistance**
- [ ] 3.3.1 Error identification — specific field and error described
- [ ] 3.3.2 Labels or instructions for user input
- [ ] 3.3.3 Error suggestion — how to fix the error
- [ ] 3.3.4 Error prevention — reversible, checked, or confirmed before submission

### Robust

**4.1 Compatible**
- [ ] 4.1.1 Parsing — valid HTML (few unclosed tags, duplicate IDs)
- [ ] 4.1.2 Name, role, value — ARIA implemented correctly
- [ ] 4.1.3 Status messages programmatically determinable (cart updates, alerts)

---

## Jewelry-Specific Accessibility Issues (Most Common)

### Issue: Variant Swatches (Color/Metal)
**Problem:** Color swatches (yellow gold, white gold, rose gold) are color-only
**Fix:**
```html
<button class="swatch" style="background: #FFD700;"
        aria-label="14K Yellow Gold"
        aria-pressed="false">
</button>
```

### Issue: Product Image Galleries
**Problem:** Complex gallery with thumbnails and zoom — keyboard/screen reader inaccessible
**Fix:**
```html
<div role="region" aria-label="Product images" aria-live="polite">
  <img src="ring.jpg" alt="14K gold diamond ring front view" id="main-image">
  <div role="list" aria-label="Image thumbnails">
    <button role="listitem" aria-label="View image 1: Front view"
            aria-selected="true" onclick="changeImage(1)">...</button>
  </div>
</div>
```

### Issue: Size Selection
**Problem:** Ring size dropdown without label
**Fix:**
```html
<label for="ring-size">Ring Size (US)</label>
<select id="ring-size" name="ring-size" autocomplete="off">
  <option value="">Select size</option>
  <option value="5">5</option>
  ...
</select>
```

### Issue: Price Display
**Problem:** Price shown as "C$1,299" without aria context
**Fix:**
```html
<span aria-label="Price: 1299 Canadian dollars">C$1,299</span>
```

### Issue: Sale Badges
**Problem:** "SALE" red badge communicates only via color
**Fix:**
```html
<span class="sale-badge" aria-label="On Sale">SALE</span>
```

---

## AODA Compliance Note

**Ontario businesses are legally required to:**
1. Meet WCAG 2.0 Level AA for all new and significantly updated web content
2. Provide accessible formats on request
3. Have a documented web accessibility policy
4. Train staff on accessibility

**Legal risk if non-compliant:**
- Fines up to $50,000/day for large organizations
- Potential human rights complaints
- Reputational damage

**Minimum recommended actions:**
- Fix all contrast failures
- Add skip navigation
- Ensure keyboard navigation works throughout site
- Add accessibility statement page

---

*JewelSEO v1.1.0 — reference file*
