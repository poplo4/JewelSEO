# JewelSEO — Accessibility & AODA Compliance Audit

**Sub-Skill:** jewelseo-accessibility
**Trigger:** `/jewelseo accessibility <url>`
**Reference Files:** accessibility-wcag-checklist.md
**Output:** Accessibility audit report + AODA compliance score + code fixes

---

## OVERVIEW

Accessibility is both a legal requirement and an SEO signal. In Canada, AODA (Accessibility for Ontarians with Disabilities Act) is mandatory for Ontario businesses, and similar standards apply across provinces. Google rewards accessible sites through better crawlability and user experience signals. Jewelry sites have specific accessibility challenges: high-contrast dark backgrounds, zoom-heavy image galleries, and complex filter navigation.

---

## ACCESSIBILITY CHECKS

### Section 1 — Visual: Color & Contrast

**Check V1 — Text Contrast Ratio**
- PASS: Body text: minimum 4.5:1 contrast ratio (WCAG AA)
- PASS: Large text (18pt+): minimum 3:1 contrast ratio
- FAIL: Common jewelry site failure: light gray text on white backgrounds
- FAIL: Dark gold text on black backgrounds (can fall below threshold)
- Check: Use WebAIM Contrast Checker results

**Check V2 — Jewelry Dark Theme Contrast**
Many jewelry sites use dark/black backgrounds with product photography. Check:
- PASS: White or very light text (near-white) on dark backgrounds
- FAIL: Mid-gray text on near-black background
- FAIL: Yellow/gold accent text on dark background without sufficient contrast

**Check V3 — Link Underlines / Distinguishable**
- PASS: Links visually distinguished from surrounding text (underline, color, bold)
- FAIL: Links only distinguished by color alone (fails for colorblind users)

**Check V4 — Focus Indicators**
- PASS: Visible focus ring/outline on all interactive elements when keyboard-navigated
- FAIL: Focus indicators removed with CSS `outline: none` (common and harmful)

**Check V5 — Color Not Only Indicator**
- PASS: Color variations (gold/silver/rose gold) also distinguished by text label
- FAIL: Variant selection uses ONLY color swatches with no text labels (colorblind users cannot distinguish)

### Section 2 — Images & Media

**Check IM1 — Alt Text on ALL Images**
Not just product images — check:
- Product images ✓
- Banner/promotional images ✓
- Team photos ✓
- Logo ✓
- Icons (if informational) ✓
- Background images (should be CSS, not `<img>`, if purely decorative)

- PASS: Every `<img>` element has meaningful alt text or `alt=""`for decorative
- FAIL: Any informational image missing alt text

**Check IM2 — Video Captions**
- PASS: All video content has captions (auto-generated captions alone are acceptable minimum)
- WARNING: YouTube auto-captions present but not edited (often inaccurate for jewelry terms)
- FAIL: Videos have no captions (excludes deaf/hard-of-hearing users)

**Check IM3 — Video Transcripts**
- PASS: Text transcript available for educational/how-to videos
- WARNING: Video captions present but no separate transcript

**Check IM4 — Image Zoom Accessible**
- PASS: Product zoom functionality operable via keyboard (Tab to focus, Enter to activate)
- FAIL: Zoom only operable via mouse hover or touch (inaccessible to keyboard users)

### Section 3 — Navigation & Structure

**Check N1 — Skip Navigation Links**
- PASS: "Skip to main content" link as first focusable element
- FAIL: No skip navigation (keyboard users must Tab through entire header repeatedly)

**Check N2 — Heading Hierarchy**
- PASS: Proper heading structure: one H1, H2 for sections, H3 for subsections — no levels skipped
- FAIL: Headings used for styling only (H2 in sidebar, H4 in main content before H3)
- FAIL: Missing H1 on product pages
- NOTE: For jewelry: Product name should be H1. Stone type, Metal type — H2s.

**Check N3 — Keyboard Navigation**
- PASS: All interactive elements (add to cart, filter, sort, zoom, variant selection, size dropdown) operable via keyboard
- FAIL: JavaScript-only interactions that require mouse

**Check N4 — ARIA Labels on Complex UI**
- PASS: Filter dropdowns have `aria-label` or `aria-labelledby`
- PASS: Image galleries have appropriate ARIA roles
- PASS: Modal dialogs (quickview, size guides) have `role="dialog"` and `aria-modal="true"`
- FAIL: Complex UI elements without ARIA labels

**Check N5 — Mobile Navigation Accessible**
- PASS: Hamburger menu operates via keyboard and screen reader
- FAIL: Mobile menu JavaScript-only, not keyboard accessible

### Section 4 — Forms

**Check F1 — Form Labels**
- PASS: Every form field (search, contact, custom order, checkout, ring size) has associated `<label>` element
- FAIL: Placeholder text used as only label (disappears when user types — memory burden)
- FAIL: Visual labels not programmatically associated with fields

**Check F2 — Error Messages**
- PASS: Form errors identify the field AND describe how to fix: "Phone number must include area code: (780) 555-1234"
- FAIL: Generic error message "Please complete all required fields" without identifying which fields

**Check F3 — Required Field Indicators**
- PASS: Required fields indicated both visually (asterisk *) AND programmatically (`required` attribute or `aria-required="true"`)
- FAIL: Required fields only indicated by color (red border)

**Check F4 — Autocomplete on Common Fields**
- PASS: `autocomplete="name"`, `autocomplete="email"`, `autocomplete="tel"` on contact and checkout fields
- FAIL: Autocomplete attributes missing (harder for users with cognitive disabilities or mobility impairments)

### Section 5 — Language & Reading

**Check L1 — Language Attribute**
- PASS: `<html lang="en">` (or `lang="fr"` for French) set on HTML element
- FAIL: Missing language attribute (screen readers use wrong pronunciation rules)

**Check L2 — Readable Font Size**
- PASS: Body text minimum 16px
- FAIL: Text under 14px (product specifications often too small on jewelry sites)

**Check L3 — Line Height & Spacing**
- PASS: Line height minimum 1.5 for body text
- FAIL: Compressed line height on product descriptions (common issue)

**Check L4 — Text Resizing**
- PASS: Page remains usable when browser text size increased to 200%
- FAIL: Content overlaps or breaks at increased text size

### Section 6 — Motion & Animation

**Check M1 — Auto-Playing Media**
- PASS: No auto-playing video/audio, OR auto-play with mute + visible pause control
- FAIL: Auto-playing promotional video with audio (fails WCAG 2.1 criteria)

**Check M2 — Flashing Content**
- PASS: No content flashes more than 3 times per second (seizure risk)
- NOTE: Sparkle/shimmer effects on jewelry sites — check these

**Check M3 — Animation Pause**
- PASS: Animated banners, carousels have pause/stop controls
- PASS: Site respects `prefers-reduced-motion` media query for users who need less motion
- FAIL: Autoplay carousels with no pause button

### Section 7 — AODA-Specific (Canada)

**Check AODA1 — WCAG 2.0 AA Minimum**
Ontario's AODA Information and Communication Standards require:
- All public websites must meet WCAG 2.0 Level AA
- PASS: Meets WCAG 2.0 AA (all checks above passing)
- FAIL: Multiple WCAG 2.0 AA failures

**Check AODA2 — Accessibility Statement Page**
- PASS: Dedicated accessibility statement page or section explaining commitment and contact for accessibility issues
- WARNING: No accessibility statement (best practice for AODA compliance)

**Check AODA3 — Feedback Mechanism**
- PASS: Contact email/form available specifically for accessibility issues
- FAIL: No way for users to report accessibility barriers

---

## CODE FIXES

### Fix 1 — Color Contrast for Product Variant Swatches

```html
<!-- BAD: Color only -->
<button style="background: #FFD700;" title="Gold"></button>

<!-- GOOD: Color + text label -->
<button style="background: #FFD700;" aria-label="14K Yellow Gold">
  <span class="visually-hidden">14K Yellow Gold</span>
</button>
```

### Fix 2 — Skip Navigation Link

```html
<a href="#main-content" class="skip-link">Skip to main content</a>

<style>
.skip-link {
  position: absolute;
  top: -40px;
  left: 0;
  background: #000;
  color: #fff;
  padding: 8px;
  z-index: 9999;
  text-decoration: none;
}
.skip-link:focus {
  top: 0;
}
</style>
```

### Fix 3 — Visually Hidden Class for Screen Readers

```css
.visually-hidden {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border-width: 0;
}
```

### Fix 4 — ARIA for Product Gallery

```html
<div role="region" aria-label="Product images for 14K Gold Diamond Ring">
  <button aria-label="View image 1 of 3: Front view">
    <img src="ring-front.jpg" alt="14K white gold diamond ring, front view">
  </button>
  <button aria-label="View image 2 of 3: Side profile">
    <img src="ring-side.jpg" alt="14K white gold diamond ring, side profile">
  </button>
</div>
```

### Fix 5 — prefers-reduced-motion Support

```css
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

---

## SCORING

| Category | Weight |
|---|---|
| Color contrast | 20% |
| Alt text coverage | 25% |
| Keyboard navigation | 20% |
| Form accessibility | 15% |
| ARIA implementation | 10% |
| AODA compliance | 10% |

---

*JewelSEO v1.1.0 — jewelseo-accessibility sub-skill*
