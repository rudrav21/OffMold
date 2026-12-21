# offmold: Code Skeletons, Design Systems & Canonical References

Load this file when you need a real design system install command, a scroll choreography skeleton, true curved-path SVG unfolding code, seeded per-visit variation, or an honest frosted-glass approximation.

---

## 1. True Path Geometry (Unfolding Curved SVG Strands)

Never reveal curved SVG strokes, ropes, or drawn threads with a flat `clip-path: inset(...)` box slice. Drive `stroke-dasharray` / `stroke-dashoffset` from `getTotalLength()` so the moving tip stays perpendicular to its own tangent with a clean `round` cap, and wrap dashed inner textures inside a matching SVG `<mask>` so highlights stay fixed on the strand instead of sliding.

```ts
// 1. Setup once on path change
const totalLength = Math.max(1, mainEl.getTotalLength());
const dashPattern = `${totalLength} ${totalLength}`;
for (const el of [shadowEl, mainEl, maskEl]) {
  el.style.strokeDasharray = dashPattern;
  el.style.strokeDashoffset = `${totalLength}`;
}

// 2. Sample (arcLength -> x, y) once so scroll eye-line tracks loops cleanly
const sampleCount = 240;
const samples = Array.from({ length: sampleCount + 1 }, (_, i) => {
  const s = (i / sampleCount) * totalLength;
  const pt = mainEl.getPointAtLength(s);
  return { s, x: pt.x, y: pt.y };
});

// 3. Monotonic running-max Y lookup so curlicue loops do not jump backward
let maxY = -Infinity;
const monoY = samples.map((sp) => (maxY = Math.max(maxY, sp.y)));

function yToLength(targetY: number): number {
  if (targetY <= monoY[0]) return 0;
  if (targetY >= monoY[monoY.length - 1]) return totalLength;
  let lo = 0;
  let hi = monoY.length - 1;
  while (lo < hi) {
    const mid = (lo + hi) >> 1;
    if (monoY[mid] < targetY) lo = mid + 1;
    else hi = mid;
  }
  const y0 = monoY[lo - 1];
  const y1 = monoY[lo];
  const t = y1 > y0 ? (targetY - y0) / (y1 - y0) : 0;
  return samples[lo - 1].s + (samples[lo].s - samples[lo - 1].s) * t;
}

// 4. Inside one rAF callback (zero React renders)
const offset = Math.max(0, totalLength - drawnLength).toFixed(2);
shadowEl.style.strokeDashoffset = offset;
mainEl.style.strokeDashoffset = offset;
maskEl.style.strokeDashoffset = offset;
// Reveal each knot/marker only after drawnLength reaches its nearest sample.s
```

---

## 2. Seeded Per-Visit Organic Variation

Use a deterministic PRNG seeded once per mount (`useState`) so organic curves, loops, textures, and spacing feel fresh on reload while staying locked during scroll:

```ts
export function mulberry32(seed: number) {
  let a = seed >>> 0;
  return () => {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
```

Apply randomness strictly to organic craft layers (curves, loops, knot placement, grain offset, brush marks). Never apply randomness to typography alignment, buttons, hit targets, nav items, or above-the-fold legibility.

---

## 3. Scroll Choreography Skeletons

### 3.A GSAP Sticky-Stack

```tsx
"use client";
import { useRef, useEffect } from "react";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useReducedMotion } from "motion/react";

gsap.registerPlugin(ScrollTrigger);

export function StickyStack({ cards }: { cards: React.ReactNode[] }) {
  const ref = useRef<HTMLDivElement>(null);
  const reduce = useReducedMotion();

  useEffect(() => {
    if (reduce || !ref.current) return;
    const ctx = gsap.context(() => {
      const cardEls = gsap.utils.toArray<HTMLElement>(".stack-card");
      cardEls.forEach((card, i) => {
        if (i === cardEls.length - 1) return;
        ScrollTrigger.create({
          trigger: card,
          start: "top top",
          endTrigger: cardEls[cardEls.length - 1],
          end: "top top",
          pin: true,
          pinSpacing: false,
        });
        gsap.to(card, {
          scale: 0.92,
          opacity: 0.55,
          ease: "none",
          scrollTrigger: {
            trigger: cardEls[i + 1],
            start: "top bottom",
            end: "top top",
            scrub: true,
          },
        });
      });
    }, ref);
    return () => ctx.revert();
  }, [reduce]);

  return (
    <div ref={ref} className="relative">
      {cards.map((card, i) => (
        <div
          key={i}
          className="stack-card sticky top-0 min-h-[100dvh] flex items-center justify-center"
        >
          {card}
        </div>
      ))}
    </div>
  );
}
```

### 3.B GSAP Horizontal-Pan

```tsx
"use client";
import { useRef, useEffect } from "react";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useReducedMotion } from "motion/react";

gsap.registerPlugin(ScrollTrigger);

export function HorizontalPan({ children }: { children: React.ReactNode }) {
  const wrap = useRef<HTMLDivElement>(null);
  const track = useRef<HTMLDivElement>(null);
  const reduce = useReducedMotion();

  useEffect(() => {
    if (reduce || !wrap.current || !track.current) return;
    const ctx = gsap.context(() => {
      const distance = track.current!.scrollWidth - window.innerWidth;
      gsap.to(track.current, {
        x: -distance,
        ease: "none",
        scrollTrigger: {
          trigger: wrap.current,
          start: "top top",
          end: () => `+=${distance}`,
          pin: true,
          scrub: 1,
          invalidateOnRefresh: true,
        },
      });
    }, wrap);
    return () => ctx.revert();
  }, [reduce]);

  return (
    <section ref={wrap} className="relative overflow-hidden">
      <div ref={track} className="flex h-[100dvh] items-center">
        {children}
      </div>
    </section>
  );
}
```

### 3.C Motion Scroll-Reveal Stagger (Crisp Entry)

Trigger early (`amount: 0.12` to `0.2`) and keep transitions snappy so sections never appear washed out while scrolling:

```tsx
"use client";
import { motion, useReducedMotion } from "motion/react";

export function RevealStagger({ items }: { items: string[] }) {
  const reduce = useReducedMotion();
  return (
    <ul className="grid gap-6">
      {items.map((item, i) => (
        <motion.li
          key={item}
          initial={reduce ? false : { opacity: 0.15, y: 16 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.15 }}
          transition={{
            duration: 0.42,
            delay: i * 0.05,
            ease: [0.16, 1, 0.3, 1],
          }}
        >
          {item}
        </motion.li>
      ))}
    </ul>
  );
}
```

---

## 4. Design System Install Commands (Use Official Packages Only)

```bash
# Material Web (Material 3)
npm install @material/web

# Fluent UI React (v9)
npm install @fluentui/react-components

# Fluent UI Web Components
npm install @fluentui/web-components @fluentui/tokens

# IBM Carbon
npm install @carbon/react @carbon/styles

# Radix Themes
npm install @radix-ui/themes

# shadcn/ui (never ship default state uncustomized)
npx shadcn@latest init
npx shadcn@latest add button card badge separator input

# Primer CSS / Brand (GitHub style)
npm install --save @primer/css
npm install @primer/react-brand

# GOV.UK Frontend / USWDS
npm install govuk-frontend
npm install uswds

# Atlassian Design System
yarn add @atlaskit/css-reset @atlaskit/tokens @atlaskit/button @atlaskit/badge @atlaskit/section-message @atlaskit/card

# Bootstrap 5.3
npm install bootstrap
```

**Shopify Polaris Web Components:**
Add `<meta name="shopify-api-key" content="%SHOPIFY_API_KEY%" />` and `<script src="https://cdn.shopify.com/shopifycloud/polaris.js"></script>` to HTML `<head>`.

---

## 5. Honest Web Frosted-Glass Approximation

There is no official Apple `liquid-glass.css` for the web. Always label CSS frosted-glass implementations as web approximations and include a `prefers-reduced-transparency` fallback:

```css
.frosted-glass-web-approx {
  position: relative;
  isolation: isolate;
  overflow: hidden;
  border-radius: 999px;
  border: 1px solid rgb(255 255 255 / 0.32);
  background:
    linear-gradient(135deg, rgb(255 255 255 / 0.3), rgb(255 255 255 / 0.08)),
    rgb(255 255 255 / 0.12);
  backdrop-filter: blur(24px) saturate(180%) contrast(1.05);
  -webkit-backdrop-filter: blur(24px) saturate(180%) contrast(1.05);
  box-shadow:
    inset 0 1px 0 rgb(255 255 255 / 0.48),
    inset 0 -1px 0 rgb(255 255 255 / 0.12),
    0 18px 60px rgb(0 0 0 / 0.18);
}

@media (prefers-reduced-transparency: reduce) {
  .frosted-glass-web-approx {
    background: rgb(255 255 255 / 0.96);
    backdrop-filter: none;
    -webkit-backdrop-filter: none;
  }
}
```

---

## 6. Canonical Docs

- Material Web: https://m3.material.io/develop/web
- Fluent UI: https://fluent2.microsoft.design/get-started/develop
- Carbon: https://carbondesignsystem.com/
- Polaris: https://shopify.dev/docs/api/app-home/web-components
- Atlassian: https://atlassian.design/get-started/develop
- Primer: https://primer.style/
- GOV.UK: https://design-system.service.gov.uk/styles/layout/
- USWDS: https://designsystem.digital.gov/documentation/developers/
- Tailwind v4: https://tailwindcss.com/blog/tailwindcss-v4
- Radix Themes: https://www.radix-ui.com/themes/docs/components/theme
- shadcn/ui: https://ui.shadcn.com/docs
- Scroll-driven animations: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations
- Apple Materials / Liquid Glass (Apple platforms only): https://developer.apple.com/design/human-interface-guidelines/materials
