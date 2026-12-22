---
name: otp-verification-screen
description: Designs and builds a phone or email one-time-code (OTP) screen that does not look AI-generated - neutral styling, minimal copy, auto-submit, borderless high-contrast tiles, animated digits, clear checking, wrong and verified states, and SMS autofill - with working HTML, CSS and JavaScript. Use when the user says "OTP screen", "verification code input", "2FA code page", "enter the 6-digit code", "auto-submit the code", "autofill code from SMS", "WebOTP" or "redesign this verify phone screen".
model: sonnet
---

# OTP verification screen

Source: https://www.instagram.com/reel/DfUe1XXx6Jw/ (charles.unemployed, posted 2026-11-04, 26 s, labelled "Day 2 of Removing AI Slop")

Markers: **[Reel]** = shown or said in the video. **[Added]** = not in the video; supplied so the skill is usable.

Related: `../ai-slop-design-tells/SKILL.md` for whole pages, `../ui-transitions-named-list-20/SKILL.md` for more state animations.

## 1. Objective and when to apply

Turn a generic code-entry screen into one that is quick, calm and clear in every state [Reel]. Apply to SMS, email or authenticator code entry. This covers the interface only; the server rules in step 6 decide whether it is secure [Added].

## 2. Playbook

### The five passes [Reel]

| Pass | Time | Change | Seen on screen |
|---|---|---|---|
| Start | 00:00 | Typical AI version | Purple gradient, lock emoji, sparkle button, long copy, countdown |
| 1 | 00:04 | Remove purple gradients, auto-submit | Gray surface, no button, tiles split 3 + 3, number shown, "Checking..." |
| 2 | 00:07 | Cut words, drop borders | "Enter the code", "Sent to" plus number, larger filled tiles, red "Wrong code" state |
| 3 | 00:11 | Iridescent background, stronger tile contrast | White tiles with soft shadow on off-white, two pastel rings cropped by the corners |
| 4 | 00:15 | Animate typing, feedback per state | Digits rise from a blur; tiles draw together, then turn into a drawn check and "Verified" |
| 5 | 00:19 | Autofill from the text message | "From Messages" suggestion under the tiles, then digits fill in turn |

### Steps [Added]

1. Use one real `<input>` behind six drawn tiles. Six separate inputs break paste, autofill and screen readers.
2. Copy: say what to do and where the code went. Keep a way to change the number, resend, and submit by hand.
3. Auto-submit once when the sixth digit arrives. Lock the field while checking.
4. Give each state text as well as colour: checking, wrong, expired or too many tries, network failure, verified.
5. Add SMS autofill (below). Typing must always work without it.
6. Enforce on the server: short expiry, single use, a cap on attempts per code and per account, a resend cooldown, and no code in logs. Auto-submit makes guessing no harder, so the cap matters.
7. Treat the rings as optional decoration. Use the project's own colours and tokens.

### HTML [Added]

```html
<form id="otp" action="/verify" method="post">
  <h1>Enter the code</h1>
  <p id="otp-hint">Sent to +1 (415) 555-0132. <a href="/phone">Change</a></p>
  <label class="field">
    <span class="sr">6-digit code</span>
    <input name="code" type="text" inputmode="numeric" autocomplete="one-time-code"
           pattern="[0-9]{6}" required aria-describedby="otp-hint otp-status">
    <span class="tiles" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></span>
    <svg class="check" viewBox="0 0 24 24" aria-hidden="true"><path pathLength="1" d="M4 13l5 5L20 7"/></svg>
  </label>
  <p id="otp-status" role="status"></p>
  <button class="verify">Verify</button>
  <button class="resend" type="button">Resend code</button>
</form>
```

Do not add `maxlength="6"`: it cuts a pasted `482-913` before the script can clean it.

### CSS [Added]

```css
#otp { --ink: #1b1a17; --bad: #b3213a; text-align: center; color: var(--ink); }
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
.field { position: relative; display: inline-block; }
.field input { position: absolute; inset: 0; width: 100%; opacity: 0; font-size: 16px; } /* 16px stops iOS zoom */
.tiles { display: flex; gap: 12px; transition: gap .3s; }
.tiles i {
  display: grid; place-items: center; width: 56px; height: 68px; border-radius: 16px;
  font: 600 30px/1 system-ui; font-variant-numeric: tabular-nums;
  background: #fff; border: 1px solid #8a877f; box-shadow: 0 6px 16px rgb(27 26 23 / .08);
  transition: opacity .25s, scale .25s, filter .25s, background-color .2s;
}
.tiles i:nth-child(3) { margin-right: 16px; }
.field input:focus ~ .tiles .active { outline: 2px solid var(--ink); outline-offset: 1px; }
.tiles i b { font-weight: inherit; animation: digit .22s ease-out; }
@keyframes digit { from { opacity: 0; translate: 0 10px; filter: blur(6px); } }

[data-state="checking"] .tiles { gap: 5px; }
[data-state="wrong"] .tiles i { background: #f8e3e5; border-color: var(--bad); }
[data-state="wrong"] .tiles { animation: shake .35s; }
[data-state="wrong"] #otp-status { color: var(--bad); }
@keyframes shake { 20% { translate: -8px; } 45% { translate: 7px; } 70% { translate: -4px; } 88% { translate: 2px; } }

.check { position: absolute; inset: 0; margin: auto; width: 72px; visibility: hidden;
  fill: none; stroke: currentColor; stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; }
.check path { stroke-dasharray: 1; stroke-dashoffset: 1; transition: stroke-dashoffset .35s .15s ease-out; }
[data-state="verified"] .tiles i { opacity: 0; scale: .8; filter: blur(6px); }
[data-state="verified"] .check { visibility: visible; }
[data-state="verified"] .check path { stroke-dashoffset: 0; }
[data-state="verified"] button { visibility: hidden; }
#otp-status { min-height: 1.5em; }

/* optional corner ring: place inside a parent with position: relative; overflow: hidden */
.ring { position: absolute; width: 340px; aspect-ratio: 1; border-radius: 50%; pointer-events: none;
  background: conic-gradient(#fbc4e6, #cfc8ff, #b5e0ff, #b9f5e3, #f6f3b4, #ffd6b8, #fbc4e6);
  mask: radial-gradient(closest-side, #0000 74%, #000 77% 97%, #0000);
  animation: hue 5s ease-out; }                        /* stops at 5s so nothing moves forever */
@keyframes hue { from { filter: hue-rotate(-180deg); } }

@media (max-width: 440px) { .tiles { gap: 6px; } .tiles i { width: 44px; height: 56px; } .tiles i:nth-child(3) { margin-right: 6px; } }
@media (prefers-reduced-motion: reduce) { #otp *, .ring { animation: none !important; transition: none !important; } }
```

### JavaScript [Added]

`verify` is yours to supply. It returns `ok`, `wrong` or `locked`, and throws on network failure.

```js
function setupOtp(form, verify, onVerified = () => {}) {
  const input = form.querySelector('input[name=code]');
  const tiles = [...form.querySelectorAll('.tiles i')];
  const status = form.querySelector('#otp-status');
  const size = tiles.length;
  const setState = (state, text = '') => { form.dataset.state = state; status.textContent = text; };

  function draw() {
    tiles.forEach((tile, i) => {
      const digit = input.value[i] ?? '';
      if (tile.textContent !== digit) {
        tile.replaceChildren();
        if (digit) tile.append(Object.assign(document.createElement('b'), { textContent: digit }));
      }
      tile.classList.toggle('active', i === Math.min(input.value.length, size - 1));
    });
  }

  input.addEventListener('input', () => {
    input.value = input.value.replace(/\D/g, '').slice(0, size); // accepts "482 913" and "482-913"
    if (form.dataset.state !== 'checking') setState('typing');
    draw();
    if (input.value.length === size) form.requestSubmit();
  });

  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (['checking', 'verified'].includes(form.dataset.state)) return; // no double submit
    setState('checking', 'Checking...');
    input.readOnly = true;
    let result;
    try { result = await verify(input.value); } catch { result = 'offline'; }
    if (result === 'ok') { setState('verified', 'Verified'); return onVerified(); }
    input.readOnly = false;
    if (result === 'wrong') setState('wrong', 'Wrong code. Try again.');
    else if (result === 'locked') setState('wrong', 'Too many tries. Request a new code.');
    else setState('error', 'Could not check the code. Press Verify to retry.');
    input.focus();
    input.select(); // the next digit typed replaces the old code
  });

  draw();
}

// Android Chrome: offers to fill the code. Safari uses autocomplete="one-time-code" instead.
function listenForSms(form) {
  if (!('OTPCredential' in window)) return;
  const input = form.querySelector('input[name=code]');
  const stop = new AbortController();
  form.addEventListener('submit', () => stop.abort(), { once: true });
  navigator.credentials.get({ otp: { transport: ['sms'] }, signal: stop.signal })
    .then(otp => { input.value = otp.code; input.dispatchEvent(new Event('input')); })
    .catch(() => {}); // declined or aborted: the user types instead
}
```

### SMS format [Added]

The last line binds the code to your domain. Without it, WebOTP will not match the message.

```text
Your Example code is 482913.

@example.com #482913
```

Use the exact host that shows the form, and one space before `#`. HTTPS is required.

## 3. Tool breakdown

The Reel names no tool or library. The code uses plain HTML, CSS and JavaScript.

**Advice to qualify:**

- **Auto-submit with no button.** Good for speed, but keep a Verify button for retries and for people who want to check first.
- **Cutting the copy goes too far in passes 2-5.** The expiry note and the Resend link disappear and never return. Keep Resend; mention expiry when a code has expired.
- **Losing the borders.** Pale filled tiles on off-white have low contrast. WCAG 1.4.11 asks for 3:1 on control boundaries, so the CSS keeps a thin `#8a877f` border.
- **Wrong state.** The Reel uses red plus the words "Wrong code". Keep both.
- **"Fill from your text" is not one feature.** Safari reads the `autocomplete` value; Chromium browsers on Android need the WebOTP API; elsewhere users type or paste. The user confirms the suggestion; a site cannot read messages silently.
- **Iridescent rings and an off-white background** are themselves becoming stock AI looks. Use them only if they fit the brand.
- **SMS codes can be phished or stolen through SIM swaps.** Offer passkeys or an authenticator app for sensitive accounts.

## 4. Verification checklist

- [ ] Typing, pasting `482-913` and autofill each cause exactly one request
- [ ] A wrong code can be replaced by typing, without deleting first
- [ ] Network failure leaves the code in place and Verify retries it
- [ ] Backspace works, and focus is always visible
- [ ] A screen reader announces the field label, "Checking", "Wrong code" and "Verified"
- [ ] Layout fits at 320 px and at 200% zoom
- [ ] With reduced motion, every state is still clear
- [ ] The server rejects expired, reused and over-limit codes even if the page is bypassed
- [ ] Tested on a real iPhone and a real Android phone

## 5. Gaps and unclear items

- The Reel shows results only: no code, colours, durations or library.
- It does not show locked, expired or offline states, or how a user resends in the final version.
- The caption floats an "unslop" skill, but none is shown or linked.
- No frames were unreadable.
- The form script above was run in headless Edge. Real SMS autofill was not tested.

## 6. Timestamped notes

Summarized, not transcribed.

| Time | Spoken (summary) | Key frame |
|---|---|---|
| 00:00 | The usual AI-made code screen | Purple card filling with 482913, then a success line |
| 00:03 | Remove gradients, submit automatically | Plain gray version, "Checking..." |
| 00:06 | Feels more trustworthy | Green "Phone number verified." |
| 00:08 | Fewer words, no borders | "Enter the code" with filled tiles |
| 00:10 | Cleaner | 482911 rejected in red |
| 00:11 | Add iridescence, raise tile contrast | White tiles, pastel rings in two corners |
| 00:15 | Animate typing and each state | Digits blur in, tiles merge into a check |
| 00:19 | Fill the code from the text | Message banner, then a "From Messages" suggestion |
| 00:24 | Asks what to redesign next | "Verified" |
