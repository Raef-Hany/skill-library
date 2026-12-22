---
name: named-website-effects
description: Names, picks and builds ten showpiece web effects - exploded view, before/after hero, liquid distortion, venom button, spiral gallery, particle portrait, image accordion, ASCII animation, 3D depth parallax and dither explosion - with a prompt template and small dependency-free HTML, CSS and JavaScript for each. Use when the user says "wow effect", "scroll effect", "3D website", "exploded view", "before after slider", "liquid distortion", "particle portrait", "image accordion", "ASCII video", "depth map parallax", "dither effect" or "make the hero memorable".
model: sonnet
---

# Ten named website effects

Source: https://www.instagram.com/reel/DgnST0zRoB8/ (charles.unemployed, posted 2026-12-06, 48 s)

Markers: **[Reel]** = shown or said in the video or its caption. **[Added]** = not in the video; supplied so the skill is usable.

## 1. Objective and when to apply

The Reel's point is vocabulary: an AI tool will rarely add one of these effects until you ask for it by name [Reel]. It shows each effect for about four seconds with no code, prompt or library names. All code below is [Added].

Apply to a hero, launch page or portfolio that needs one memorable moment. Avoid on dashboards, forms, checkout and docs. For small interface motion use `../web-microinteractions/SKILL.md`; for timing and easing use `../ux-animation-20-principles/SKILL.md`.

## 2. Playbook

### The effects [Reel] and what each one needs [Added]

| # | Time | Name | What it does [Reel] | Trigger | Needs [Added] |
|---|---|---|---|---|---|
| 1 | 00:00 | Exploded view | Object separates into labelled parts, then reassembles | Scroll | One transparent PNG or WebP per part |
| 2 | 00:05 | Before/after hero | Dragging a divider reveals a different hero | Drag | Two layouts with matching positions |
| 3 | 00:09 | Liquid distortion | Photo ripples and melts into the next section | Scroll | One photo |
| 4 | 00:14 | Venom button | Tendrils reach out and hold the cursor; the page reacts | Pointer | Canvas |
| 5 | 00:18 | Spiral gallery | Projects orbit slowly around the headline | Time | 12-30 small thumbnails |
| 6 | 00:23 | Particle portrait | One photo becomes a 3D cloud of points | Pointer, scroll | Photo and depth map |
| 7 | 00:28 | Image accordion | Hovered photo stretches, the others squeeze | Hover | CSS only |
| 8 | 00:32 | ASCII animation | Video is redrawn as text characters, frame by frame | Time | Short, high-contrast video |
| 9 | 00:37 | 3D parallax | Depth map makes one flat photo shift with the cursor | Pointer | Photo, depth map, WebGL |
| 10 | 00:42 | Dither explosion | Dotted image bursts into streaks of light | Scroll | High-contrast image |

### Steps [Added]

1. Ask what the page must communicate, then pick **one** effect that says it. Exploded view suits a product with parts; before/after suits a transformation; accordion suits a set of places or people.
2. Check assets first. If the parts, video or depth map do not exist, ask for them or pick another effect. Confirm the licence of every image.
3. Reuse an animation library the project already has. Otherwise use the code below.
4. Build the static version first: real headline, real links, readable without JavaScript.
5. Add the effect on top, then the reduced-motion and touch behaviour.
6. Run section 4 on a mid-range phone, not only a desktop.

### Prompt template [Added]

```text
Build a [EFFECT NAME] for [SECTION] of this page.
What it does: [one sentence from the table].
Driven by: [scroll | pointer | drag | time]. Start state: [...]. End state: [...].
Assets: [paths]. Do not invent or download assets; tell me what is missing.
Keep the headline, links and buttons as real HTML above the effect, usable by keyboard.
With prefers-reduced-motion, show a still, complete version. On touch, [fallback].
Draw only while the section is visible. Use the libraries already in this project.
Check it at 375 and 1440 px wide and report the frame rate.
```

### Shared helpers [Added]

Effects 1, 3-6 and 8-10 use these.

```js
const still = matchMedia('(prefers-reduced-motion: reduce)');
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const pointer = { x: -1e4, y: -1e4 };
addEventListener('pointermove', e => { pointer.x = e.clientX; pointer.y = e.clientY; });

// 0 to 1 while a tall section scrolls past its sticky child
const progress = el => {
  const r = el.getBoundingClientRect();
  return clamp(-r.top / (r.height - innerHeight));
};
// pointer position over el from -0.5 to 0.5; 0 until the pointer first moves
const offset = el => {
  if (pointer.x < 0) return [0, 0];
  const r = el.getBoundingClientRect();
  return [clamp((pointer.x - r.left) / r.width) - .5, clamp((pointer.y - r.top) / r.height) - .5];
};
// draws only while el is on screen; draws once if reduced motion is on
function loop(el, draw) {
  let id;
  const tick = t => { draw(t); if (!still.matches) id = requestAnimationFrame(tick); };
  new IntersectionObserver(([e]) => {
    cancelAnimationFrame(id);
    if (e.isIntersecting) id = requestAnimationFrame(tick);
  }).observe(el);
}
// clears and sizes a canvas for the screen's pixel density
function fit(c) {
  const d = Math.min(devicePixelRatio, 2), w = c.clientWidth, h = c.clientHeight, g = c.getContext('2d');
  c.width = w * d; c.height = h * d; g.scale(d, d);
  return { g, w, h };
}
// RGBA bytes of an image or video; it must be same-origin or served with CORS
const scratch = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
function pixels(src, w, h) {
  scratch.canvas.width = w; scratch.canvas.height = h;
  scratch.drawImage(src, 0, 0, w, h);
  return scratch.getImageData(0, 0, w, h).data;
}
const load = async img => (await img.decode(), img);
```

### 1 Exploded view [Added]

```html
<section class="explode"><div class="stage">
  <figure style="--x:-28vw; --y:-22vh"><img src="part-a.webp" alt=""><figcaption>Part A</figcaption></figure>
  <figure style="--x:26vw; --y:18vh"><img src="part-b.webp" alt=""><figcaption>Part B</figcaption></figure>
</div></section>
```

```css
.explode { height: 300vh; }
.explode .stage { position: sticky; top: 0; height: 100svh; display: grid; place-items: center; overflow: hidden; }
.explode figure { grid-area: 1 / 1; margin: 0; translate: calc(var(--x) * var(--open, 1)) calc(var(--y) * var(--open, 1)); }
.explode figcaption { opacity: var(--open, 1); text-align: center; }
```

```js
function explode(section) { // closed, open at the midpoint, closed again
  loop(section, () => section.style.setProperty('--open', still.matches ? 1 : Math.sin(progress(section) * Math.PI)));
}
```

### 2 Before/after hero [Added]

```html
<div class="compare" style="--v:50">
  <div class="before" inert><!-- first version --></div>
  <div class="after"><!-- second version, with the working links --></div>
  <input type="range" value="50" aria-label="Reveal the finished version"
    oninput="this.parentElement.style.setProperty('--v', this.value)">
</div>
```

```css
.compare { --cut: calc(22px + (100% - 44px) * var(--v) / 100); display: grid; position: relative; }
.compare > * { grid-area: 1 / 1; }
.compare .after { clip-path: inset(0 0 0 var(--cut)); }
.compare::after { content: ""; position: absolute; inset-block: 0; left: var(--cut); width: 2px; background: #fff; pointer-events: none; }
/* only the 44px handle takes the pointer, so links below stay clickable */
.compare input { appearance: none; align-self: center; z-index: 1; width: 100%; margin: 0; background: none; pointer-events: none; }
.compare input::-webkit-slider-thumb { appearance: none; pointer-events: auto; width: 44px; height: 44px; border: 0; border-radius: 50%; background: #fff; box-shadow: 0 2px 8px rgb(0 0 0 / .3); cursor: ew-resize; }
.compare input::-moz-range-thumb { pointer-events: auto; width: 44px; height: 44px; border: 0; border-radius: 50%; background: #fff; cursor: ew-resize; }
```

### 3 Liquid distortion [Added]

Put the next section's content behind `.photo` in the same sticky stage.

```html
<svg width="0" height="0" aria-hidden="true" style="position:absolute"><filter id="liquid">
  <feTurbulence type="fractalNoise" baseFrequency=".006 .01" numOctaves="2" result="noise"/>
  <feDisplacementMap in="SourceGraphic" in2="noise" scale="0" xChannelSelector="R" yChannelSelector="G"/>
</filter></svg>
```

```js
function liquid(section, photo) { // photo needs CSS filter: url(#liquid)
  const map = document.querySelector('#liquid feDisplacementMap');
  loop(section, () => {
    const p = still.matches ? 0 : progress(section);
    map.setAttribute('scale', p * 400);
    photo.style.opacity = clamp((1 - p) * 2);
  });
}
```

With reduced motion, let the two sections follow each other normally instead of sharing a stage. For a full-screen photo, a WebGL shader is smoother than an SVG filter.

### 4 Venom button [Added]

Place `canvas` over the area with `position: absolute; inset: 0; pointer-events: none`.

```js
function venom(btn, canvas, reach = 260) {
  let grip = 0;
  loop(canvas, t => {
    const { g } = fit(canvas), c = canvas.getBoundingClientRect(), b = btn.getBoundingClientRect();
    const px = pointer.x - c.left, py = pointer.y - c.top;
    const ax = clamp(px, b.left - c.left + 24, b.right - c.left - 24);
    const ay = clamp(py, b.top - c.top + 10, b.bottom - c.top - 10);
    const dx = px - ax, dy = py - ay, dist = Math.hypot(dx, dy) || 1;
    grip += ((dist < reach && !still.matches) - grip) * .12;
    if (grip < .02 || dist > reach * 2) return;
    const nx = -dy / dist, ny = dx / dist; // across the tendril
    g.strokeStyle = getComputedStyle(btn).backgroundColor; g.lineCap = 'round';
    g.lineWidth = Math.max(3, 12 - 9 * dist / reach);
    for (let i = -4; i <= 4; i++) {
      const s = i * 8, sway = Math.sin(t / 200 + i * 1.7) * 10;
      g.beginPath(); g.moveTo(ax + nx * s, ay + ny * s);
      g.quadraticCurveTo(ax + dx * grip / 2 + nx * sway, ay + dy * grip / 2 + ny * sway,
        ax + dx * grip + nx * i * 2, ay + dy * grip + ny * i * 2);
      g.stroke();
    }
  });
}
```

### 5 Spiral gallery [Added]

`.orbit` is centred behind the headline; its children are links, each `position: absolute; left: 50%; top: 50%` with negative margins of half their size.

```js
function spiral(orbit, turns = 2, seconds = 90) {
  const items = [...orbit.children];
  let clock = 0, last = 0;
  loop(orbit, t => {
    const dt = Math.min(t - last, 50); last = t;
    if (!orbit.matches(':hover, :focus-within, .paused')) clock += dt / 1000 / seconds;
    const R = Math.min(orbit.clientWidth, orbit.clientHeight) / 2;
    items.forEach((el, i) => {
      const u = (i / items.length + clock) % 1, a = u * turns * 2 * Math.PI, r = R * (.4 + .6 * u);
      el.style.transform = `translate(${Math.cos(a) * r}px, ${Math.sin(a) * r}px) scale(${.6 + .5 * u})`;
      el.style.opacity = clamp(Math.min(u, 1 - u) * 10); // fades where the loop restarts
    });
  });
}
```

Add a visible pause button that toggles `.paused`; hover is not available on touch.

### 6 Particle portrait [Added]

```js
async function portrait(canvas, photo, depth, cols = 130) { // depth map: white = near
  await Promise.all([load(photo), load(depth)]);
  const rows = Math.round(cols * photo.naturalHeight / photo.naturalWidth);
  const c = pixels(photo, cols, rows), d = pixels(depth, cols, rows), pts = [];
  for (let i = 0; i < c.length; i += 4)
    if (d[i] > 40) // drops the background
      pts.push([(i / 4 % cols) / cols - .5, Math.floor(i / 4 / cols) / rows - .5, d[i] / 255 - .5, (c[i] + c[i + 1] + c[i + 2]) / 765]);
  let yaw = 0, pitch = 0;
  // shortcut: canvas 2D, fine to about 20k points; use WebGL points above that
  loop(canvas, () => {
    const { g, w, h } = fit(canvas), [ox, oy] = still.matches ? [0, 0] : offset(canvas);
    yaw += (ox * 1.2 - yaw) * .08; pitch += (oy * .6 - pitch) * .08;
    const H = Math.min(h, w * rows / cols), W = H * cols / rows, size = W / cols;
    g.fillStyle = getComputedStyle(canvas).color;
    for (const [x, y, z, light] of pts) {
      const X = (x * Math.cos(yaw) + z * .5 * Math.sin(yaw)) * W, Y = (y + z * .5 * Math.sin(pitch)) * H;
      g.globalAlpha = .15 + .85 * light;
      g.fillRect(w / 2 + X, h / 2 + Y, size * .7, size * .7);
    }
  });
}
```

### 7 Image accordion [Added]

```css
.accordion { display: flex; height: 70svh; }
.accordion a { flex: 1; min-width: 0; overflow: hidden; transition: flex-grow .5s cubic-bezier(.2, .8, .2, 1); }
.accordion a:is(:hover, :focus-visible) { flex-grow: 5; }
.accordion img { width: 100%; height: 100%; object-fit: cover; }
@media (hover: none) { .accordion { flex-direction: column; height: auto; } .accordion a { height: 30svh; flex: none; } }
@media (prefers-reduced-motion: reduce) { .accordion a { transition: none; } }
```

### 8 ASCII animation [Added]

```js
function ascii(video, pre, cols = 100, ramp = ' .:-=+*#%@') { // reverse ramp for dark text on light
  loop(pre, () => {
    if (video.readyState < 2) return;
    const rows = Math.round(cols * .5 * (video.videoHeight || video.height) / (video.videoWidth || video.width));
    const p = pixels(video, cols, rows);
    let out = '';
    for (let i = 0; i < p.length; i += 4) {
      out += ramp[Math.round((p[i] * .299 + p[i + 1] * .587 + p[i + 2] * .114) / 255 * (ramp.length - 1))];
      if ((i / 4 + 1) % cols === 0) out += '\n';
    }
    pre.textContent = out;
  });
}
```

Give `pre` a monospaced font, `line-height: 1.2` and `aria-hidden="true"`, and describe the video in nearby text. The video needs `muted playsinline loop autoplay`; call `ascii()` after its `loadeddata` event. The Reel's demo also reveals the original film in a band under the cursor [Reel]; a CSS mask on `pre` over the video does this.

### 9 3D depth parallax [Added]

```js
async function depthParallax(canvas, photo, depth, strength = .06) {
  await Promise.all([load(photo), load(depth)]);
  canvas.width = photo.naturalWidth; canvas.height = photo.naturalHeight;
  const gl = canvas.getContext('webgl');
  if (!gl) return canvas.replaceWith(photo);
  const prog = gl.createProgram();
  for (const [type, src] of [
    [gl.VERTEX_SHADER, 'attribute vec2 p; varying vec2 v; void main() { v = vec2(p.x, -p.y) * .5 + .5; gl_Position = vec4(p, 0, 1); }'],
    [gl.FRAGMENT_SHADER, `precision mediump float; varying vec2 v; uniform sampler2D photo, depth; uniform vec2 shift;
      void main() { vec2 uv = (v - .5) * .92 + .5; gl_FragColor = texture2D(photo, uv - shift * (texture2D(depth, uv).r - .5)); }`],
  ]) { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); gl.attachShader(prog, s); }
  gl.bindAttribLocation(prog, 0, 'p'); gl.linkProgram(prog); gl.useProgram(prog);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  [photo, depth].forEach((img, i) => {
    gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img);
    for (const k of ['WRAP_S', 'WRAP_T']) gl.texParameteri(gl.TEXTURE_2D, gl['TEXTURE_' + k], gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
    gl.uniform1i(gl.getUniformLocation(prog, i ? 'depth' : 'photo'), i);
  });
  let x = 0, y = 0;
  loop(canvas, () => {
    const [ox, oy] = still.matches ? [0, 0] : offset(canvas);
    x += (ox - x) * .08; y += (oy - y) * .08;
    gl.uniform2f(gl.getUniformLocation(prog, 'shift'), x * strength * 2, y * strength * 2);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  });
}
```

### 10 Dither explosion [Added]

```js
const bayer = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
async function ditherBurst(canvas, img, section, cols = 110) {
  await load(img);
  const rows = Math.round(cols * img.naturalHeight / img.naturalWidth), px = pixels(img, cols, rows), dots = [];
  for (let y = 0; y < rows; y++) for (let x = 0; x < cols; x++) {
    const i = (y * cols + x) * 4, light = (px[i] * .299 + px[i + 1] * .587 + px[i + 2] * .114) / 255;
    if (light > (bayer[y % 4 * 4 + x % 4] + .5) / 16) dots.push([x - cols / 2, y - rows / 2, .5 + Math.random()]);
  }
  loop(canvas, () => {
    const { g, w, h } = fit(canvas), s = Math.min(w / cols, h / rows), p = still.matches ? 0 : progress(section) ** 2;
    g.strokeStyle = getComputedStyle(canvas).color; g.lineWidth = s * .5; g.lineCap = 'round';
    g.beginPath();
    for (const [x, y, k] of dots) { // each dot becomes a line pointing away from the centre
      const near = s * (1 + p * k), far = s * (1 + p * k * 2.5);
      g.moveTo(w / 2 + x * near, h / 2 + y * near); g.lineTo(w / 2 + x * far + .01, h / 2 + y * far);
    }
    g.stroke();
  });
}
```

## 3. Tool breakdown

| Name in the caption | What it is | Watch out for |
|---|---|---|
| motionsites.ai [Reel] | Gallery of website templates and copyable prompts; source of the exploded view, liquid and particle demos | Free and paid tiers. The exact demos were not located by name. Unofficial copies of its prompts exist on GitHub; use the original |
| Basit A. Khan [Reel] | Designer credited for the spiral gallery | The specific project was not verified. Take the idea, not the design |
| Depth map tool [Added] | The Reel says "depth map" but names no tool. Depth Anything V2 Small makes one from a single photo and also runs in the browser through Transformers.js | The Small model is Apache-2.0; Base and Large are non-commercial (CC BY-NC 4.0) |

**Claims to qualify:**

- **"AI won't add unless you name them"** is a fair tip, not a rule. Naming helps, but trigger, assets and end state matter as much, which is why the template asks for them.
- **"Your AI can build any of these"** (caption) hides the asset work. Effects 1, 6, 8 and 9 depend on cut-outs, depth maps or footage that code cannot supply.
- **Hover and cursor effects do nothing on touch.** 4, 6, 7 and 9 need a fallback.
- **"Venom" is a film and comics character.** Use the technique; keep the name and likeness out of commercial work.
- **Photo licences travel with the photo.** The caption credits CC BY-SA 4.0 and CC BY 2.0 mountain photos; reusing those requires credit. Get consent for a real person's portrait.
- **Moving content that runs over five seconds needs a pause control** (WCAG 2.2.2): effects 5 and 8.

## 4. Verification checklist

- [ ] One effect per page, and it supports the page's message
- [ ] Headline, links and buttons work with JavaScript off and by keyboard
- [ ] Reduced motion shows a complete still version
- [ ] A 375 px touch device gets a usable fallback, with no sideways scroll
- [ ] A performance recording on a mid-range phone stays near 60 fps, and drawing stops off screen
- [ ] The largest image is compressed, and the headline does not wait for the effect
- [ ] Every image, video and depth map has a known licence

## 5. Gaps and unclear items

- No code, prompt, library or setting is shown. This is "Part 2"; part 1 was not supplied.
- How each demo was built is unknown. The exploded noodles change shape, so that one may be a scroll-driven video or image sequence rather than separate layers.
- Small print in the demos (dates, statistics, brands) is sample copy and was not checked.
- No effect name was unreadable.
- The code here was rendered in headless Edge with generated test images. It was not tested in Safari or Firefox, on a phone, with real video, or for frame rate.

## 6. Timestamped notes

Summarized, not transcribed. A numbered list fills in as each effect is named.

| Time | Effect | Key frame |
|---|---|---|
| 00:00 | Exploded view | Noodle dish splits into seven labelled ingredients, then lands on a plate |
| 00:05 | Before/after hero | Pencil sketch of a cliff house; divider reveals the built photo and matching type |
| 00:09 | Liquid distortion | Headphone portrait turns to rippled glass, smears, then a dark product section |
| 00:14 | Venom button | Black strands from "Get tickets" follow the cursor while the title slants |
| 00:18 | Spiral gallery | Round thumbnails on a two-turn spiral, colour smears at the edges |
| 00:23 | Particle portrait | Lilac point-cloud head turns with the cursor, then zooms beside content |
| 00:28 | Image accordion | Seven blue mountain strips; the hovered one opens in full colour with details |
| 00:32 | ASCII animation | Galloping horse in characters, 11 frames, original film under the cursor |
| 00:37 | 3D parallax | Magazine cover; the subject overlaps the title and shifts with the cursor |
| 00:42 | Dither explosion | Dotted eclipse corona parts around the cursor, then bursts into streaks |
| 00:47 | Sign-off | Full list of ten |
