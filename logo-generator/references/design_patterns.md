# Logo Design Patterns — Simplified Guide

Core design reference for SVG icon generation. Follow these patterns to create simple, professional app icons.

---

## Critical Principles

1. **Extreme Simplicity** — 1-2 core elements maximum. Every element must justify its existence.
2. **Generous Negative Space** — At least 50% of canvas should be background color.
3. **Square Corners** — Background rect must NOT have rx/ry. Output is always sharp-cornered.
4. **Flat Colors Only** — No gradients, no shadows, no 3D effects. Pure flat design.
5. **2-3 Colors Max** — Background + 1-2 element colors. Use opacity for subtle variation.
6. **No Text** — Icons should not contain product names or letters.
7. **Pixel-Accurate** — Use viewBox="0 0 1024 1024" for direct 1024×1024 PNG output.

---

## Pattern 1: Single Line Chart

**Best for**: Finance, analytics, metrics, trading tools

A trending line with optional reference lines and an endpoint marker.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">
  <rect width="1024" height="1024" fill="#5E6AD2"/>
  <!-- Reference lines (subtle) -->
  <line x1="256" y1="340" x2="768" y2="340" stroke="rgba(255,255,255,0.2)" stroke-width="3"/>
  <line x1="256" y1="684" x2="768" y2="684" stroke="rgba(255,255,255,0.2)" stroke-width="3"/>
  <!-- Price line -->
  <polyline points="256,620 384,580 512,440 640,480 768,360" fill="none" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- Endpoint dot -->
  <circle cx="768" cy="360" r="18" fill="#FFFFFF"/>
</svg>
```

**Variations**:
- Remove reference lines for maximum simplicity
- Add dashed lines instead of solid for subtlety
- Change line direction (up/down) based on product mood
- Use 2-3 points instead of 5 for cleaner look

---

## Pattern 2: Bold Geometric Shape

**Best for**: Security, infrastructure, stability, frameworks

One bold geometric shape (circle, triangle, diamond, hexagon) centered on solid background.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">
  <rect width="1024" height="1024" fill="#1A1A2E"/>
  <polygon points="512,280 680,512 512,744 344,512" fill="none" stroke="#E94560" stroke-width="12" stroke-linejoin="round"/>
  <circle cx="512" cy="512" r="24" fill="#E94560"/>
</svg>
```

**Variations**:
- Filled shape instead of outlined
- Circle with inner ring
- Triangle pointing up (growth) or down (stability)
- Square rotated 45° (diamond)

---

## Pattern 3: Concentric Elements

**Best for**: AI, focus, processing, scanning, radar

2-3 concentric circles/arcs with a center point.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">
  <rect width="1024" height="1024" fill="#0F3460"/>
  <circle cx="512" cy="512" r="280" fill="none" stroke="rgba(255,255,255,0.15)" stroke-width="4"/>
  <circle cx="512" cy="512" r="180" fill="none" stroke="rgba(255,255,255,0.3)" stroke-width="4"/>
  <circle cx="512" cy="512" r="36" fill="#FFFFFF"/>
</svg>
```

**Variations**:
- Use arc segments instead of full circles (more dynamic)
- Offset center point for asymmetry
- Add small accent dots on rings
- Use different opacities for depth

---

## Pattern 4: Node Network

**Best for**: Connections, relationships, networks, collaboration

2-3 nodes connected by a path, suggesting relationships and flow.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">
  <rect width="1024" height="1024" fill="#16213E"/>
  <path d="M 320 680 Q 512 400, 720 340" stroke="rgba(255,255,255,0.3)" stroke-width="6" fill="none"/>
  <circle cx="320" cy="680" r="28" fill="#10B981"/>
  <circle cx="720" cy="340" r="28" fill="#EF4444"/>
</svg>
```

**Variations**:
- 2 nodes only (simplest)
- Straight line instead of curve
- Different node sizes for hierarchy
- Color-code nodes by function

---

## Pattern 5: Minimal Symbol

**Best for**: Universal concepts, bold statements

A single minimalist symbol — checkmark, arrow, crosshair, wave.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">
  <rect width="1024" height="1024" fill="#2D3436"/>
  <!-- Crosshair -->
  <circle cx="512" cy="512" r="120" fill="none" stroke="rgba(255,255,255,0.4)" stroke-width="4"/>
  <line x1="512" y1="320" x2="512" y2="420" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>
  <line x1="512" y1="604" x2="512" y2="704" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>
  <line x1="320" y1="512" x2="420" y2="512" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>
  <line x1="604" y1="512" x2="704" y2="512" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>
</svg>
```

**Variations**:
- Arrow pointing up (growth)
- Wave (audio/communication)
- Shield outline (security)
- Simple checkmark (completion/quality)

---

## Color Palettes

### Professional (Cold)
- Background: `#1A1A2E`, `#16213E`, `#0F3460`
- Elements: White `#FFFFFF` + accent `#E94560` or `#5E6AD2`

### Professional (Warm)
- Background: `#2D3436`, `#636E72`, `#DFE6E9`
- Elements: White `#FFFFFF` + accent `#00B894` or `#FDCB6E`

### Finance
- Background: `#5E6AD2`, `#2C3E50`, `#1B2631`
- Elements: White `#FFFFFF` + green `#10B981` + red `#EF4444`

### Creative
- Background: `#6C5CE7`, `#A29BFE`, `#FD79A8`
- Elements: White `#FFFFFF` + contrast `#FFEAA7`

---

## Simplicity Test

Before finalizing, ask yourself:

1. **Squint test**: Does the icon still read when you squint? If not, it's too complex.
2. **Thumbnail test**: Would it look good at 64×64? At 32×32?
3. **Removal test**: Can you remove any element without losing meaning? If yes, remove it.
4. **Three-second test**: Can someone understand the icon in 3 seconds? If not, simplify.

The best icons are the ones where you can't remove anything else without breaking them.
