# Vox-Collage Shorts: Visual Style Rules

## Core Aesthetic: Archival Editorial Paper-Collage Documentary
Inspired by Vox, Johnny Harris, and archival magazine documentaries. Every frame looks like an investigative desk layered with aged parchment maps, torn-edge halftone black-and-white photos, translucent masking tape, red pushpins, and hand-drawn crimson highlighter arrows.

## Locked 8-Color Editorial Palette
| Role | Name | Hex | Usage |
| :--- | :--- | :--- | :--- |
| Primary Ink | Archival Ink | `#171717` | Headlines, halftone dots, typography, borders |
| Secondary Text | Charcoal Slate | `#334155` | Sub-labels, map grid lines, timestamps |
| Primary Accent | Editorial Crimson | `#B91C1C` | Arrows, pushpins, route lines, stamps |
| Highlight Bar | Highlighter Yellow | `#EAB308` | Animated text highlight sweeps, active captions |
| Desk Canvas | Aged Parchment | `#F5EFE0` | Base map and document paper background |
| Paper Texture | Warm Newsprint | `#EBE3D2` | Newspaper clippings, secondary cards |
| Map Accent | Map Sage | `#6B8E78` | Topographic land blocks, secondary chart bars |
| Vintage Shadow | Sepia Brown | `#78563A` | Drop shadows, aged vignette, tape tint |

## Signature Visual Treatments
1. **Torn-Edge Cutouts:** Every archival photo or clipping sits on a slightly rotated jagged white paper border with a soft drop shadow (`offset (6, 8)`) so it lifts off the map desk.
2. **Halftone & Newsprint Grain:** Convert photos to high-contrast grayscale/sepia with subtle newspaper dot screening and paper fiber texture.
3. **Stop-Motion Paper Jitter (12 fps on 30 fps):** Update paper cutout micro-rotation (`+/- 0.8 deg`) at 12 fps while keeping the camera pan/zoom silky smooth at 30 fps.
4. **Animated Editorial Annotations:** Draw crimson arrows, circled landmarks, and yellow highlighter bars progressively over 0.4 to 0.7 seconds synced to voice emphasis.

## 4-Layer 2.5D Parallax Desk
- **Layer 0 (Desk Map, 0.25x speed):** Aged parchment contour map with latitude/longitude grid and subtle coffee-stain/fiber grain.
- **Layer 1 (Archival Clippings, 0.75x speed):** Newspaper headlines, declassified file tabs, and secondary documents.
- **Layer 2 (Hero Cutouts, 1.0x speed):** Torn-edge halftone photos secured with masking tape and red pushpins.
- **Layer 3 (Editorial Ink & Captions, 1.25x speed):** Crimson route arrows, yellow highlighter bars, and bold editorial lower-third captions.
