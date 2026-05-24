---
name: logo-generator
description: >
  Generate professional SVG logos and export as 1024x1024 PNG icons (App Store ready).
  Use when the user wants to: (1) Create a logo or app icon, (2) Generate logo design concepts,
  (3) Export logos as PNG, (4) Iterate on logo designs. Supports geometric patterns, line systems,
  and minimalist compositions. Pure Python — no third-party API required.
---

# Logo Generator

Generate professional SVG logos and export as PNG icons for apps and brands.

## Core Principles

1. **Simplicity First** — Each icon should have 1-2 core elements maximum. No visual clutter.
2. **Square Corners** — All output PNGs are 1024×1024 with **sharp square corners** (no border-radius on outer rect).
3. **One Icon, One File** — Deliver a single 1024×1024 PNG. No grids, no showcases unless explicitly requested.
4. **No Third-Party APIs** — Pure Python (PIL + cairosvg). No Gemini, no external image generation APIs.
5. **App Store Ready** — Default output is 1024×1024 RGBA PNG, directly usable for iOS/macOS App Store.

## Workflow

### Phase 1: Information Gathering

Collect essential information from the user:

1. **Product/Brand Name** (required)
2. **Industry/Category** (e.g., AI, fintech, design tools)
3. **Core Concept** (e.g., connection, flow, security, simplicity)
4. **Design Preferences**:
   - Style: minimal/complex, geometric/organic
   - Color preference: monochrome/specific colors
   - Mood: cold/warm, professional/friendly

Ask concise questions. Don't overwhelm the user with too many at once.

### Phase 2: Design & SVG Generation

1. **Generate 2-3 design variants** based on `references/design_patterns.md`
   - Match patterns to product characteristics
   - Use different pattern types for diversity
   - Each variant should feel distinctly different
   - Explain the design rationale briefly

2. **Generate SVG code** for each variant
   - Use viewBox="0 0 1024 1024" for pixel-accurate 1024×1024 output
   - **MUST include a full-canvas background rect** with no rx/ry (square corners):
     ```svg
     <rect width="1024" height="1024" fill="#YOUR_COLOR"/>
     ```
   - Keep code clean and well-structured
   - Use specific color values (not `currentColor` for app icons)
   - Aim for 2-5 visual elements total — **less is more**

3. **Convert SVG to PNG** using `scripts/svg_to_png.py`
   ```bash
   python3 scripts/svg_to_png.py icon.svg --output icon.png --width 1024 --height 1024
   ```

### Phase 3: Iteration & Refinement

Allow user to provide feedback:

- Select favorite variant
- Adjust colors, spacing, element sizes
- Combine elements from different variants
- Simplify further if too complex

Make targeted adjustments. Don't regenerate everything unless requested.

### Phase 4: Delivery

Provide the user with:

- **Single 1024×1024 PNG** (App Store ready)
- SVG source file (editable vector format)
- Other sizes if requested (512, 256, 128, 64, 32, 16)

## SVG Best Practices for App Icons

### Mandatory Structure

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">
  <!-- Full-canvas background with NO rounded corners -->
  <rect width="1024" height="1024" fill="#5E6AD2"/>
  
  <!-- Your design elements here (keep it simple!) -->
  <line x1="256" y1="340" x2="768" y2="340" stroke="rgba(255,255,255,0.25)" stroke-width="3"/>
  <polyline points="256,620 512,440 768,360" fill="none" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="768" cy="360" r="18" fill="#FFFFFF"/>
</svg>
```

### Key Rules

| Rule | Detail |
|------|--------|
| **Background rect** | MUST be first element, `width="1024" height="1024"`, NO `rx`/`ry` |
| **ViewBox** | `0 0 1024 1024` — pixel-accurate, not abstract coordinates |
| **Element count** | 2-5 elements total. Every element must justify its existence |
| **Line weight** | 3-8px for primary elements, 1-3px for secondary |
| **Negative space** | At least 50% of canvas should be background |
| **Colors** | 1-3 colors max. Use opacity for subtle layering |
| **No text** | App icons should not contain text (product name, etc.) |
| **No gradients** | Flat colors only. Gradients add complexity without value |

### Simplicity Checklist

Before finalizing an icon, verify:

- [ ] **Element count**: 2-5 elements total (background rect doesn't count)
- [ ] **Square corners**: Background rect has NO rx/ry attributes
- [ ] **Negative space**: ≥50% background visible
- [ ] **Scalability**: Looks good at 64×64 (try squinting)
- [ ] **No text**: Product name is not in the icon
- [ ] **No gradients**: All fills are flat colors
- [ ] **1-3 colors**: Including background, no more than 3 distinct colors
- [ ] **Recognizable**: Core shape is identifiable at small sizes

## Design Patterns (Quick Reference)

For detailed patterns and combinations, see `references/design_patterns.md`.

### Simple Compositions That Work

**Price/Metric Line** — A trending line + reference lines + endpoint dot
```svg
<rect width="1024" height="1024" fill="#5E6AD2"/>
<line x1="256" y1="340" x2="768" y2="340" stroke="rgba(255,255,255,0.2)" stroke-width="3"/>
<line x1="256" y1="684" x2="768" y2="684" stroke="rgba(255,255,255,0.2)" stroke-width="3"/>
<polyline points="256,620 512,440 768,360" fill="none" stroke="#FFF" stroke-width="8" stroke-linecap="round"/>
<circle cx="768" cy="360" r="18" fill="#FFF"/>
```

**Single Geometric Shape** — One bold shape centered
```svg
<rect width="1024" height="1024" fill="#1A1A2E"/>
<polygon points="512,280 680,512 512,744 344,512" fill="none" stroke="#E94560" stroke-width="12"/>
<circle cx="512" cy="512" r="24" fill="#E94560"/>
```

**Concentric Rings** — 2-3 circles with a center point
```svg
<rect width="1024" height="1024" fill="#0F3460"/>
<circle cx="512" cy="512" r="280" fill="none" stroke="rgba(255,255,255,0.15)" stroke-width="4"/>
<circle cx="512" cy="512" r="180" fill="none" stroke="rgba(255,255,255,0.3)" stroke-width="4"/>
<circle cx="512" cy="512" r="36" fill="#FFFFFF"/>
```

**Node Network** — 2-3 connected nodes
```svg
<rect width="1024" height="1024" fill="#16213E"/>
<path d="M 320 680 Q 512 400, 720 340" stroke="#0F3460" stroke-width="6" fill="none"/>
<circle cx="320" cy="680" r="28" fill="#10B981"/>
<circle cx="512" cy="480" r="20" fill="rgba(255,255,255,0.4)"/>
<circle cx="720" cy="340" r="28" fill="#EF4444"/>
```

## Troubleshooting

**SVG not displaying correctly**: Check viewBox is `0 0 1024 1024`

**PNG export fails**: Verify cairosvg is installed (`pip install cairosvg`)

**Icon looks too complex**: Remove elements until only 2-3 remain. Simplicity wins.

**Icon looks too plain**: Add one subtle secondary element (thin reference line, small dot, opacity layer) — not more shapes.

**Corners appear rounded**: Ensure background `<rect>` has NO `rx` or `ry` attributes.
