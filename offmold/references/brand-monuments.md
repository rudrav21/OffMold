# offmold: Brand Monument Grammar, Archetypes & Physics Skeletons

Read this file when designing an **Interactive Brand Monument** (Stage 3.3). Do **not** treat this as a fixed menu of effects to recycle. If two consecutive sites use the same trick, it is a default.

> **Snitch rule for monuments:** A quiet, physically honest interaction that belongs *only* to this brand beats a loud particle explosion borrowed from a template.

---

## 1. The 4-Axis Monument Grammar

Compose every monument by picking **one choice on each axis** tied to a real fact about the brand, then log the combination in `scripts/moves.py`:

```text
Brand Monument = Medium  x  Trigger  x  Mark Integration  x  Exit Handoff
```

| Axis | Question to answer | Example options |
| --- | --- | --- |
| **1. Physical Medium** | What real material or instrument is the cover made of? | Fluid/ink, tension/textile, light/optics, print/surface, signal/instrument, mechanical/kinetic, field/swarm |
| **2. Interaction Trigger** | How does the visitor drive it (beyond passive hover)? | Pointer field (attract/repel/rake), direct drag/pluck/fold, friction/rub reveal, click/hold charge, scroll-locked scrub, live ambient breath, optional gyro tilt + touch fallback |
| **3. Mark Integration** | How does the logo or wordmark participate? | **Mask/aperture** (world lives inside the letters), **collider/obstacle** (fluid/particles flow around it), **construction** (strokes/threads build it live), **displacement** (slit-scan/strata/lens warp), **reveal** (uncovered by light, heat, or friction) |
| **4. Exit Handoff** | How does the monument hand off into the page below? | Aperture zoom-in, ink drain into scroll rail, wireframe resolves into layout grid, printed sheet lifts off, shutter closes to hairline horizon |

### Deduplication Log Format
After shipping, record the combo so the next project picks a different axis set:
```bash
python scripts/moves.py add "monument: <medium>, <trigger>, <mark-integration>, <exit-handoff>"
```

### Non-Negotiable Guardrails
- **Fold discipline:** Brand name, core headline, and primary CTA stay crisp and usable inside `min-h-[100dvh]` (and `100svh` on mobile). The monument serves the cover, never hides the message.
- **60 FPS budget:** Prefer CSS custom properties, SVG transforms, and Canvas2D. Reach for WebGL/shaders only when Canvas2D genuinely cannot achieve the optical behavior.
- **No React state on pointer/scroll frames:** Drive continuous motion via refs, CSS variables, or a single coalesced `requestAnimationFrame` loop. Clean up listeners and frames on unmount.
- **Mandatory fallbacks:** Every `DeviceOrientation` tilt must pair with `pointermove`/`touchmove`. Every monument must render a strong, deliberate **static frame** when `prefers-reduced-motion: reduce` is active.

---

## 2. Monument Archetype Library (19 Starting Recipes)

Use these as **seeds of mechanics**, not rigid templates. Combine, mutate, or strip back to fit the brand.

### A. Fluid & Ink
1. **Metaball Liquid Chemistry**
   - *Best fit:* beverages, ceramics, labs, biotech, organic cosmetics, craft inks.
   - *Stack:* SVG `<filter>` (`feGaussianBlur` + `feColorMatrix` alpha threshold) or Canvas2D metaball field.
   - *Mechanic:* Viscous blobs coalesce around the brand silhouette, pull toward pointer/touch with surface tension, and use `multiply` (light ground) or `screen` (dark ground) for real pigment overlap.
   - *Fallback:* Soft static overlapping ink pools with crisp typography; touch drag pushes blobs directly.
   - *Snitch warning:* Never put low-contrast text over swirling goo. Do not use neon blobs on pure black.

2. **Darkroom Chemical Reveal**
   - *Best fit:* photography, archives, film studios, printmaking, journalism, investigative brands.
   - *Stack:* Canvas2D offscreen mask (`destination-out` or alpha wash) over crisp SVG/raster mark.
   - *Mechanic:* Moving the pointer gently "agitates" the tray so the photograph or mark emerges unevenly from the fluid/veil, settling permanently where visited or softly fading back over seconds.
   - *Fallback:* Auto-reveal on scroll/load to 100% sharpness so visitors never miss the mark; instant reveal under reduced motion.
   - *Snitch warning:* Never lock essential navigation or headlines behind an un-rubbed veil.

3. **Ferrofluid Magnetic Spikes**
   - *Best fit:* audio hardware, robotics, motorsport, industrial engineering, acoustics.
   - *Stack:* Canvas2D polar-ray contour around SVG path normals (or WebGL SDF if 3D shading is essential).
   - *Mechanic:* Spikes erupt outward along the mark's contour normals toward the nearest pointer/touch pole, damped by spring return.
   - *Fallback:* Static spiked silhouette pulsing only on click/tap; clean geometric emblem under reduced motion.
   - *Snitch warning:* Skip if the brand feels calm, literary, or handmade.

### B. Tension & Textile
4. **Verlet Cord / Woven Warp-Loom**
   - *Best fit:* textiles, tailoring, architecture, music (strings), logistics, craft workshops.
   - *Stack:* Canvas2D or SVG `<path>` updated via 12-18 node Verlet integration.
   - *Mechanic:* Horizontal or vertical tensioned threads run behind or through the wordmark; dragging/plucks bend them smoothly with real sag and damped rebound.
   - *Fallback:* Tap/swipe sends a gentle pluck wave; straight calibrated threads under reduced motion.
   - *Snitch warning:* Never use `clip-path: inset(...)` to reveal curved threads. Use `stroke-dashoffset` (see `code-and-systems.md`).

5. **Tactile Sheet Fold / Corner Peel**
   - *Best fit:* publishing, architecture, stationery, packaging, legal/editorial houses.
   - *Stack:* CSS 3D `perspective` + `rotateX/Y` + dynamic shadow gradient + optional SVG fold crease.
   - *Mechanic:* Dragging or tilting lifts one edge of the cover sheet, exposing a ruled under-layer or brand mark beneath with contact shadow depth.
   - *Fallback:* Single click/tap toggles the lifted peek state; clean flat sheet with cast edge shadow under reduced motion.
   - *Snitch warning:* Avoid rubbery overshoot. Paper bends crisply and settles fast.

### C. Light & Optics
6. **Optical Crystal Loupe / Refraction**
   - *Best fit:* horology, optics, jewelry, science, precision manufacturing, mapmakers.
   - *Stack:* Draggable circular lens overlay using `backdrop-filter`, scaled duplicate SVG/DOM layer inside `clip-path: circle()`, and subtle edge chromatic rim.
   - *Mechanic:* Dragging the loupe magnifies micro-details, blueprint notes, or hidden grain baked inside the brand mark.
   - *Fallback:* Click/tap moves the loupe smoothly between 2-3 focal hotspots on mobile; fixed resting position on reduced motion.
   - *Snitch warning:* Keep the un-magnified cover fully readable without using the loupe.

7. **Letterpress Directional Light Cast**
   - *Best fit:* heritage print, studios, type foundries, luxury hardware, ceramicists, coffee roasters.
   - *Stack:* CSS custom properties (`--lx`, `--ly`) driving dual inset/drop bevel shadows on deep embossed/debossed SVG paths.
   - *Mechanic:* Moving the cursor/phone shifts the single raking light source around the blind-debossed brand mark; pressing down deepens the impression.
   - *Fallback:* Default 35-degree studio light angle; subtle shift on touchmove/gyro if available.
   - *Snitch warning:* One light source only. Multiple conflicting shadows break physical believability immediately.

8. **Prismatic Holographic Foil Stamp**
   - *Best fit:* limited editions, music releases, gaming, streetwear, collectibles, design festivals.
   - *Stack:* Masked `linear-gradient` / `conic-gradient` specular band using `background-position` tied to pointer/tilt vector inside the logo mask.
   - *Mechanic:* Iridescent sheen glides strictly across the foil-stamped mark while the surrounding matte substrate stays dead quiet.
   - *Fallback:* Subtle diagonal glint resting on the mark; zero looping rainbow spin under reduced motion.
   - *Snitch warning:* Restrict foil to the mark or stamp only. Full-page rainbow sheen reads as cheap AI slop.

### D. Print & Surface
9. **Halftone Dot-Field Screen**
   - *Best fit:* newspapers, comics, riso studios, civic orgs, data labs, vinyl labels.
   - *Stack:* Canvas2D grid of circles whose radii vary by sampled brand-mark luminance + pointer distance lens.
   - *Mechanic:* The mark exists as a living grid of ink dots; approaching with the cursor dilates, repels, or swaps dot weight like inspecting newsprint under a glass.
   - *Fallback:* Crisp static halftone raster render; tap ripple on mobile.
   - *Snitch warning:* Keep grid density sane (24-48 cols) so Canvas2D stays at 60 FPS on mid-range phones.

10. **Risograph Misregistration Plates**
    - *Best fit:* zines, cultural festivals, indie products, art collectives, creative agencies.
    - *Stack:* 2-3 identical inline SVG mark layers with `mix-blend-mode: multiply` (light ground) offset gently by pointer vector.
    - *Mechanic:* Ink plates drift out of register by 2-12px as the user moves, snapping back into sharp registration on pointer press or scroll start.
    - *Fallback:* Deliberate subtle 2px resting misregistration that sharpens cleanly on focus/tap.
    - *Snitch warning:* Limit to 2-3 real ink colors. Never stack more than 3 opaque plates or the center turns muddy.

11. **Thermochromic Heat Trail**
    - *Best fit:* culinary/roasters, energy, wellness, ceramics/kilns, climate/weather products.
    - *Stack:* Canvas2D low-res offscreen heat buffer (`64x36` or `80x45`) drawn smooth over brand typography/mark with exponential cooling decay.
    - *Mechanic:* Touch or cursor leaves a soft thermal bloom that shifts a narrow, brand-owned ink ramp and cools back to baseline.
    - *Fallback:* Gentle ambient warmth gradient anchored behind the mark; static ramp under reduced motion.
    - *Snitch warning:* Avoid default rainbow "predator heatvision" unless the product is literal thermal imaging.

### E. Signal & Instrument
12. **Moire Interference Grids**
    - *Best fit:* geometry, sound/synths, mathematics, optics, spatial computing, precision tools.
    - *Stack:* Two overlapping SVG/CSS line or concentric-ring layers; pointer controls micro-rotation (`-6deg` to `+6deg`) and translation.
    - *Mechanic:* Tiny movements produce huge, hypnotic optical wave bands behind or clipped inside the brand mark with zero physics math.
    - *Fallback:* Fixed slight angle producing calm static interference; touch drag slides the top plate.
    - *Snitch warning:* High-frequency thin lines shimmer badly on low-DPI screens. Test stroke width >= `1px` and avoid harsh 100% black/white flashing.

13. **Oscilloscope / Live Signal Trace**
    - *Best fit:* audio gear, telecom, telemetry, finance infrastructure, developer tools, science.
    - *Stack:* Canvas2D polyline path with soft phosphor fade (`rgba(bg, 0.14)` fill per frame).
    - *Mechanic:* A calibrated horizontal trace responds to pointer velocity or gentle harmonic drift, bending cleanly around the brand wordmark or tracing its frequency profile.
    - *Fallback:* Static crisp calibrated waveform snapshot; zero flicker under reduced motion.
    - *Snitch warning:* Never fake noisy "hacker crypto chart" aesthetics on a non-signal brand.

14. **Laser Wireframe Slit-Scan**
    - *Best fit:* CAD/3D, hardware, architecture, aerospace, developer platforms, reverse engineering.
    - *Stack:* Two stacked layers (finished surface + blueprint/bezier node wireframe) divided by a pointer/scroll-driven vertical or angled `clip-path`.
    - *Mechanic:* A hairline scan beam reveals anchor points, construction curves, and real dimensions underneath the rendered mark.
    - *Fallback:* Auto-positioned split at 35/65 showing both craft layers clearly; tap/drag slides the beam.
    - *Snitch warning:* Show *real* geometry/dimensions, never gibberish pseudo-code or invented percentages.

15. **Lidar / Calibrated Point Field**
    - *Best fit:* mapping, surveying, drones, urban design, environmental science, robotics.
    - *Stack:* Canvas2D projected point grid sampled from the mark's elevation map with depth-based dot alpha.
    - *Mechanic:* Subtle orbit tilt rotates a topographic point cloud whose peaks spell or cradle the mark.
    - *Fallback:* Static oblique contour point render; touch drag tilts smoothly.
    - *Snitch warning:* Cap point count (800-2,500 points) to keep mobile battery and FPS healthy.

### F. Mechanical & Kinetic
16. **Split-Flap / Camera Shutter Aperture**
    - *Best fit:* transit, aviation, cinema, photography, scheduling, editorial dispatches.
    - *Stack:* CSS 3D `transform` blades or discrete character flap cards using `perspective` and crisp cubic easing.
    - *Mechanic:* Iris blades open around the brand mark or headline on load/scroll/pointer distance, or characters clack cleanly into the final wordmark once.
    - *Fallback:* Open resting aperture framing the mark cleanly; instant final state under reduced motion.
    - *Snitch warning:* Run the flap settle **once** on entry or user click. Endless looping flips destroy reading focus.

17. **Multi-Plane Strata Parallax Accordion**
    - *Best fit:* travel, geology, history, museums, layered software stacks, craft distilleries.
    - *Stack:* 4-6 SVG/DOM layers translating at proportional Z ratios via CSS transforms (`translate3d`).
    - *Mechanic:* Pointer movement or gentle scroll opens the vertical/horizontal distance between physical slices of the mark or landscape.
    - *Fallback:* Clean stacked composition at resting depth; scroll-linked depth only if reduced motion is off.
    - *Snitch warning:* Never apply parallax to body copy or buttons. Only decorative/scenic strata move.

### G. Field & Swarm
18. **Magnetic Dipole Particle Swarm**
    - *Best fit:* logistics networks, data science, AI labs, physics, music, collective communities.
    - *Stack:* Canvas2D fixed-count particles (`250-900` on mobile, `600-1800` on desktop) sampled from an offscreen canvas of the brand mark.
    - *Mechanic:* Particles hold target mark coordinates via damped spring force; pointer/touch scatters them locally and they snap organically back into formation.
    - *Fallback:* Crisp static particle mosaic or pure SVG mark under reduced motion.
    - *Snitch warning:* The most overused "tech landing page" trick. Only use when the mark's geometry and particle behavior tell a real story.

19. **Reaction-Diffusion / Organic Growth Edge**
    - *Best fit:* ecology, mycelium/botanical, biomaterials, generative art, culinary fermentation.
    - *Stack:* Low-res offscreen Gray-Scott buffer (`96x96` upscaled smoothly) or seeded SVG contour rings expanding around the mark.
    - *Mechanic:* Subtle organic ridges creep along the boundary of the brand silhouette without ever invading the readable headline zone.
    - *Fallback:* Seeded static contour artwork (`mulberry32`) rendered once on mount.
    - *Snitch warning:* Heavy shaders burn laptop fans. Run low-res or pre-compute a crisp static frame on mobile battery saver.

---

## 3. Monument Exit Handoff Patterns

Never let a great Brand Monument stop dead at `100vh`. Pick one exit handoff so the cover transitions physically into the first section and scroll rail:

1. **Aperture Zoom:** A masked letterform or iris opens smoothly (`scale` on `transform` only) to frame section 1.
2. **Ink / Fluid Drain:** As scroll begins, the monument's accent pigment narrows into the vertical scroll rail running down the page margin.
3. **Wireframe-to-Grid Resolve:** Construction guides from the monument become the hairline column rules of section 1.
4. **Sheet Lift:** The cover monument translates subtly upward with shadow contraction, revealing the crisp archival surface underneath (never flip light/dark polarity unless dual-mode is planned).
5. **Registration Snap:** Misregistered plates or scattered elements snap tightly into alignment at `scrollY = 120px`, locking the page into calm editorial mode.

---

## 4. Drop-In Physics Skeletons (Zero-Dependency, 60 FPS)

All skeletons below avoid React re-renders during continuous motion, honor `prefers-reduced-motion`, clean up on unmount, and support touch + pointer seamlessly.

### 4.A Unified Monument Pointer Hook (`useMonumentPointer`)

```ts
import { useEffect, useRef } from "react";

export interface PointerState {
  /** Normalized -1..1 */
  x: number;
  y: number;
  /** Target -1..1 */
  tx: number;
  ty: number;
  active: boolean;
  down: boolean;
  vx: number;
  vy: number;
}

export function useMonumentPointer(ref: React.RefObject<HTMLElement | null>) {
  const state = useRef<PointerState>({
    x: 0,
    y: 0,
    tx: 0,
    ty: 0,
    active: false,
    down: false,
    vx: 0,
    vy: 0,
  });

  useEffect(() => {
    const el = ref.current;
    if (!el) return;

    const updateFromClient = (cx: number, cy: number) => {
      const r = el.getBoundingClientRect();
      if (!r.width || !r.height) return;
      state.current.tx = Math.max(-1, Math.min(1, ((cx - r.left) / r.width) * 2 - 1));
      state.current.ty = Math.max(-1, Math.min(1, ((cy - r.top) / r.height) * 2 - 1));
      state.current.active = true;
    };

    const onMove = (e: PointerEvent) => updateFromClient(e.clientX, e.clientY);
    const onDown = (e: PointerEvent) => {
      state.current.down = true;
      updateFromClient(e.clientX, e.clientY);
    };
    const onUp = () => {
      state.current.down = false;
    };
    const onLeave = () => {
      state.current.active = false;
      state.current.down = false;
      state.current.tx = 0;
      state.current.ty = 0;
    };
    const onTilt = (e: DeviceOrientationEvent) => {
      if (state.current.active) return; // pointer/touch always wins
      if (e.gamma == null || e.beta == null) return;
      state.current.tx = Math.max(-1, Math.min(1, e.gamma / 30));
      state.current.ty = Math.max(-1, Math.min(1, (e.beta - 35) / 30));
    };

    el.addEventListener("pointermove", onMove, { passive: true });
    el.addEventListener("pointerdown", onDown, { passive: true });
    window.addEventListener("pointerup", onUp, { passive: true });
    el.addEventListener("pointerleave", onLeave, { passive: true });
    window.addEventListener("deviceorientation", onTilt, { passive: true });

    return () => {
      el.removeEventListener("pointermove", onMove);
      el.removeEventListener("pointerdown", onDown);
      window.removeEventListener("pointerup", onUp);
      el.removeEventListener("pointerleave", onLeave);
      window.removeEventListener("deviceorientation", onTilt);
    };
  }, [ref]);

  return state;
}

/** Smooth spring step called once per rAF frame */
export function stepPointer(p: PointerState, ease = 0.12) {
  const nx = p.x + (p.tx - p.x) * ease;
  const ny = p.y + (p.ty - p.y) * ease;
  p.vx = nx - p.x;
  p.vy = ny - p.y;
  p.x = nx;
  p.y = ny;
}
```

### 4.B Pointer-Reactive Halftone Dot-Field (Canvas2D)

```tsx
import { useEffect, useRef } from "react";
import { stepPointer, useMonumentPointer } from "./useMonumentPointer";

export function HalftoneMonument({
  color = "#16202A",
  bg = "#F1EFEA",
  spacing = 24,
}: {
  color?: string;
  bg?: string;
  spacing?: number;
}) {
  const wrapRef = useRef<HTMLDivElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const pointer = useMonumentPointer(wrapRef);

  useEffect(() => {
    const wrap = wrapRef.current;
    const canvas = canvasRef.current;
    if (!wrap || !canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    let raf = 0;
    let width = 0;
    let height = 0;

    const resize = () => {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      width = wrap.clientWidth;
      height = wrap.clientHeight;
      canvas.width = Math.max(1, Math.floor(width * dpr));
      canvas.height = Math.max(1, Math.floor(height * dpr));
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };

    const draw = () => {
      if (!reduce) stepPointer(pointer.current, 0.14);
      const px = (pointer.current.x * 0.5 + 0.5) * width;
      const py = (pointer.current.y * 0.5 + 0.5) * height;
      const radius = Math.min(width, height) * 0.32;

      ctx.fillStyle = bg;
      ctx.fillRect(0, 0, width, height);
      ctx.fillStyle = color;

      for (let y = spacing / 2; y < height; y += spacing) {
        for (let x = spacing / 2; x < width; x += spacing) {
          const dx = x - px;
          const dy = y - py;
          const dist = Math.hypot(dx, dy);
          const influence = Math.max(0, 1 - dist / radius);
          const base = spacing * 0.12;
          const boost = influence * influence * spacing * (pointer.current.down ? 0.38 : 0.28);
          const r = base + boost;
          ctx.beginPath();
          ctx.arc(x, y, r, 0, Math.PI * 2);
          ctx.fill();
        }
      }

      if (!reduce) raf = requestAnimationFrame(draw);
    };

    resize();
    draw();
    window.addEventListener("resize", resize);
    return () => {
      cancelAnimationFrame(raf);
      window.removeEventListener("resize", resize);
    };
  }, [color, bg, spacing, pointer]);

  return (
    <div ref={wrapRef} className="relative min-h-[100dvh] overflow-hidden touch-none">
      <canvas ref={canvasRef} className="absolute inset-0 h-full w-full" aria-hidden="true" />
    </div>
  );
}
```

### 4.C Verlet Tension Cord (Pluckable SVG Thread)

```tsx
import { useEffect, useRef } from "react";
import { stepPointer, useMonumentPointer } from "./useMonumentPointer";

export function TensionCord({
  stroke = "#C84B31",
  strokeWidth = 3,
  nodes = 18,
}: {
  stroke?: string;
  strokeWidth?: number;
  nodes?: number;
}) {
  const wrapRef = useRef<HTMLDivElement>(null);
  const pathRef = useRef<SVGPathElement>(null);
  const pointer = useMonumentPointer(wrapRef);

  useEffect(() => {
    const pathEl = pathRef.current;
    if (!pathEl) return;
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce) {
      pathEl.setAttribute("d", "M 0 100 L 1000 100");
      return;
    }

    const pts = Array.from({ length: nodes }, (_, i) => {
      const x = (i / (nodes - 1)) * 1000;
      return { x, y: 100, py: 100 };
    });

    let raf = 0;
    const tick = () => {
      stepPointer(pointer.current, 0.2);
      const px = (pointer.current.x * 0.5 + 0.5) * 1000;
      const py = (pointer.current.y * 0.5 + 0.5) * 200;

      for (let i = 1; i < nodes - 1; i++) {
        const pt = pts[i];
        const vy = (pt.y - pt.py) * 0.92;
        pt.py = pt.y;
        // restoring spring toward horizontal axis
        pt.y += vy + (100 - pt.y) * 0.08;
        if (pointer.current.active) {
          const dist = Math.hypot(pt.x - px, pt.y - py);
          if (dist < 140) {
            const pull = (1 - dist / 140) * (pointer.current.down ? 14 : 6);
            pt.y += (py - pt.y) * 0.06 + Math.sign(pointer.current.vy || 1) * pull * 0.25;
          }
        }
      }

      // neighbor smoothing
      for (let pass = 0; pass < 3; pass++) {
        for (let i = 1; i < nodes - 1; i++) {
          pts[i].y = (pts[i - 1].y + pts[i].y * 2 + pts[i + 1].y) / 4;
        }
      }

      let d = `M ${pts[0].x} ${pts[0].y}`;
      for (let i = 1; i < nodes - 1; i++) {
        const mx = (pts[i].x + pts[i + 1].x) / 2;
        const my = (pts[i].y + pts[i + 1].y) / 2;
        d += ` Q ${pts[i].x} ${pts[i].y} ${mx} ${my}`;
      }
      d += ` L ${pts[nodes - 1].x} ${pts[nodes - 1].y}`;
      pathEl.setAttribute("d", d);
      raf = requestAnimationFrame(tick);
    };

    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [nodes, pointer]);

  return (
    <div ref={wrapRef} className="relative h-48 w-full touch-none">
      <svg viewBox="0 0 1000 200" className="h-full w-full" preserveAspectRatio="none" aria-hidden="true">
        <path ref={pathRef} fill="none" stroke={stroke} strokeWidth={strokeWidth} strokeLinecap="round" />
      </svg>
    </div>
  );
}
```

### 4.D Moire Interference Plate (Zero-Canvas Optical Wave)

```tsx
import { useEffect, useRef } from "react";
import { stepPointer, useMonumentPointer } from "./useMonumentPointer";

export function MoireMonument({ lineColor = "currentColor" }: { lineColor?: string }) {
  const wrapRef = useRef<HTMLDivElement>(null);
  const topPlateRef = useRef<HTMLDivElement>(null);
  const pointer = useMonumentPointer(wrapRef);

  useEffect(() => {
    const top = topPlateRef.current;
    if (!top) return;
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce) {
      top.style.transform = "rotate(2.2deg) translate3d(4px, 0, 0)";
      return;
    }

    let raf = 0;
    const draw = () => {
      stepPointer(pointer.current, 0.08);
      const deg = (pointer.current.x * 4.5).toFixed(2);
      const tx = (pointer.current.x * 16).toFixed(1);
      const ty = (pointer.current.y * 10).toFixed(1);
      top.style.transform = `rotate(${deg}deg) translate3d(${tx}px, ${ty}px, 0)`;
      raf = requestAnimationFrame(draw);
    };
    raf = requestAnimationFrame(draw);
    return () => cancelAnimationFrame(raf);
  }, [pointer]);

  const pattern = {
    backgroundImage: `repeating-linear-gradient(90deg, ${lineColor} 0px, ${lineColor} 1px, transparent 1px, transparent 10px)`,
  };

  return (
    <div ref={wrapRef} className="relative min-h-[100dvh] overflow-hidden touch-none">
      <div className="absolute -inset-16 opacity-35" style={pattern} aria-hidden="true" />
      <div
        ref={topPlateRef}
        className="absolute -inset-16 opacity-35 will-change-transform"
        style={pattern}
        aria-hidden="true"
      />
    </div>
  );
}
```

### 4.E Darkroom / Friction-Reveal Veil (Canvas2D)

```tsx
import { useEffect, useRef } from "react";

export function RevealVeil({
  veilColor = "#141A1F",
  brush = 68,
}: {
  veilColor?: string;
  brush?: number;
}) {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      canvas.style.opacity = "0";
      return;
    }
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    const fill = () => {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.max(1, Math.floor(canvas.clientWidth * dpr));
      canvas.height = Math.max(1, Math.floor(canvas.clientHeight * dpr));
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.globalCompositeOperation = "source-over";
      ctx.fillStyle = veilColor;
      ctx.fillRect(0, 0, canvas.clientWidth, canvas.clientHeight);
    };

    const erase = (e: PointerEvent) => {
      const r = canvas.getBoundingClientRect();
      const x = e.clientX - r.left;
      const y = e.clientY - r.top;
      ctx.globalCompositeOperation = "destination-out";
      const g = ctx.createRadialGradient(x, y, brush * 0.2, x, y, brush);
      g.addColorStop(0, "rgba(0,0,0,1)");
      g.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.arc(x, y, brush, 0, Math.PI * 2);
      ctx.fill();
    };

    fill();
    canvas.addEventListener("pointermove", erase, { passive: true });
    window.addEventListener("resize", fill);
    return () => {
      canvas.removeEventListener("pointermove", erase);
      window.removeEventListener("resize", fill);
    };
  }, [veilColor, brush]);

  return (
    <canvas
      ref={canvasRef}
      className="absolute inset-0 h-full w-full touch-none transition-opacity duration-700"
      aria-hidden="true"
    />
  );
}
```
