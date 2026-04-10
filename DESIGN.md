# Design System Strategy: The Harmonic Layer

## 1. Overview & Creative North Star: "The Rhythmic Resonance"
This design system moves away from the "standard startup" look to embrace an editorial, high-end experience that mirrors the precision and soul of music. Our Creative North Star is **"The Rhythmic Resonance."** 

Unlike static layouts, this system treats the screen as a musical composition—utilizing intentional asymmetry, overlapping elements, and high-contrast typography to create a sense of movement. We avoid the rigid, "boxed-in" feel of traditional templates. Instead, we use a sophisticated layering of soft surfaces and "ghost" containers to create a digital space that feels premium yet inviting—accessible for a child’s first lesson, yet professional enough for a parent’s high standards.

---

## 2. Colors & Surface Philosophy
The palette is rooted in a deep, authoritative Purple (`primary`), balanced by the warmth of Yellow (`secondary`) and the energy of Orange (`tertiary`).

### The "No-Line" Rule
**Borders are prohibited for sectioning.** To define boundaries, you must use background color shifts or tonal transitions. For example, a `surface-container-low` section should sit directly against a `surface` background. This creates a seamless, modern flow that feels more "designed" and less "assembled."

### Surface Hierarchy & Nesting
Treat the UI as physical layers of fine paper or frosted glass. 
*   **Base:** `surface` (#fcf9f8)
*   **Nesting:** Place a `surface-container-lowest` card on a `surface-container-low` section to create natural depth. 
*   **The Glass Rule:** For floating elements (navbars, modal overlays), use a semi-transparent version of `surface-container-lowest` with a `backdrop-blur` of 12px–20px. This allows the brand colors to "bleed" through, softening the interface.

### Signature Textures
Avoid flat backgrounds for large areas. Use a subtle linear gradient from `primary` (#532cd8) to `primary-container` (#6c4cf1) for hero sections and primary CTAs to add "soul" and professional polish.

---

## 3. Typography: The Editorial Scale
We use a dual-font strategy to balance character with readability.

*   **Display & Headlines:** `Plus Jakarta Sans`. This typeface offers a contemporary, geometric feel with high-end editorial proportions. Use `display-lg` (3.5rem) for hero statements to command attention.
*   **Body & UI:** `Manrope`. Chosen for its exceptional legibility and friendly, open apertures. It feels professional yet approachable.

**Hierarchy as Brand Identity:**
*   Use tight letter-spacing (-0.02em) on headlines to feel "premium."
*   Use generous line-height (1.6) on `body-lg` to convey a sense of calm and "breathing room," essential for an encouraging learning environment.

---

## 4. Elevation & Depth: Tonal Layering
Traditional drop shadows are often a crutch for poor layout. In this system, we prioritize **Tonal Layering.**

*   **The Layering Principle:** Depth is achieved by "stacking" surface tiers. An "Elevated" state is represented by moving from `surface-container-low` to `surface-container-highest`.
*   **Ambient Shadows:** If a shadow is required (e.g., a floating "Book Lesson" button), it must be an **Ambient Shadow**: `offset-y: 8px`, `blur: 24px`, `color: rgba(83, 44, 216, 0.08)`. Use a tint of the `primary` or `on-surface` color, never pure black.
*   **The "Ghost Border":** If accessibility requires a stroke, use `outline-variant` at **15% opacity**. This provides a "suggestion" of a boundary without breaking the soft, airy aesthetic.

---

## 5. Components

### Buttons
*   **Primary:** Gradient fill (`primary` to `primary-container`), `on-primary` text, `xl` roundedness (3rem). No border.
*   **Secondary:** `secondary-container` fill with `on-secondary-container` text.
*   **Tertiary/Ghost:** No fill. `primary` text. On hover, apply a `surface-container-high` background.

### Cards (Lessons & Teachers)
*   **Rule:** Forbid divider lines.
*   **Structure:** Use `surface-container-low` backgrounds with `md` (1.5rem) corner radius. Use vertical whitespace (from the 16px/24px/32px scale) to separate the teacher's name from their instrument.
*   **Interaction:** On hover, the card should scale slightly (1.02) and transition to `surface-container-highest`.

### Input Fields
*   **Style:** `surface-container-lowest` fill. 
*   **Border:** Ghost Border (15% `outline-variant`). On focus, the border becomes 100% `primary`.
*   **Shape:** `DEFAULT` (1rem) roundedness for a friendly, modern feel.

### Specialized Music Components
*   **Progress Trackers:** Use `secondary` (Yellow) for progress bars against a `secondary-fixed-dim` track. The high contrast encourages students.
*   **Audio Players:** Use Glassmorphism (`backdrop-blur`) for the player UI, allowing the instrument photography to peek through.

---

## 6. Do's and Don'ts

### Do
*   **Do** use asymmetrical margins. For example, a headline might be offset further to the left than the body text to create a "rhythmic" editorial feel.
*   **Do** use large-scale imagery of instruments and diverse students, often breaking the "grid" and overlapping two color sections.
*   **Do** prioritize mobile-first touch targets. Every button and chip must have a minimum 44px hit area.

### Don't
*   **Don't** use 1px solid black or grey borders. This immediately makes the design look "templated" and cheap.
*   **Don't** use standard "drop shadows" with 20% or higher opacity. 
*   **Don't** crowd the interface. If you think there is enough whitespace, add 20% more. This academy represents high-end, focused learning; the UI must reflect that mental clarity.
*   **Don't** use dividers. If you feel the need for a line, use a background color shift instead.