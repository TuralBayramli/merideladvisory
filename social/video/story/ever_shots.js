// ---- Drawings ----
const SEA = '#0e2f5c', SEA2 = '#164a86', SAND = '#e39a2d', SAND2 = '#c97f1c', TEAL = '#12a5a0', BOX = ['#ff3d2e', '#ffb21a', '#2d6bff', '#fff3dc', '#12a5a0', '#8b5cf6', '#ff7a1a'];
const pick = (i) => BOX[(i * 7 + (i >> 2) * 3) % BOX.length];
// The ship from above, 800 long, centred, bow to the right.
const topShip = () => `<g><path d="M-400 -58H270Q360 -56 404 0Q360 56 270 58H-400Q-412 0 -400 -58Z" fill="#7d1a14"/><path d="M-392 -50H268Q350 -48 390 0Q350 48 268 50H-392Q-402 0 -392 -50Z" fill="${RED}"/>
  ${Array.from({ length: 20 }, (_, c) => (c === 5 ? '' : Array.from({ length: 6 }, (_, r) => `<rect x="${-378 + c * 32}" y="${-45 + r * 15}" width="29" height="13" fill="${pick(c * 6 + r)}"/>`).join(''))).join('')}<rect x="-220" y="-56" width="29" height="112" fill="#fffaf0"/><rect x="-212" y="-34" width="12" height="68" fill="#33406b"/></g>`;
// From the side, 1000 long, waterline at y=0, bow to the right.
const sideShip = (name = '') => `<g><g>${Array.from({ length: 24 }, (_, c) => { if (c === 6 || c === 18) return ''; const n = 7 - (c > 20 ? c - 20 : 0) - (c < 1 ? 2 : 0) - ((c * 5) % 4 === 0 ? 1 : 0); return Array.from({ length: n }, (_, r) => `<rect x="${-462 + c * 37}" y="${-128 - r * 24}" width="35" height="22" fill="${pick(c * 9 + r)}"/>`).join(''); }).join('')}</g>
  <rect x="-240" y="-330" width="35" height="226" fill="#fffaf0"/><rect x="-262" y="-346" width="80" height="30" fill="#fffaf0"/><rect x="-256" y="-338" width="68" height="12" fill="#33406b"/><rect x="204" y="-300" width="35" height="196" fill="#fffaf0"/>
  <path d="M-490 -106H440L520 -134Q500 -40 452 36H-470Q-496 -30 -490 -106Z" fill="${RED}"/><path d="M-478 0H474L452 36H-470Z" fill="#7d1a14"/>${name ? txt(-20, -32, name, 58, '#fffaf0') : ''}</g>`;
const smallTop = (c) => `<path d="M-46 -13H26Q44 -10 50 0Q44 10 26 13H-46Z" fill="${c}"/><rect x="-36" y="-8" width="52" height="16" fill="#fff3dc" opacity=".55"/>`;
const tug = (c) => `<g><path d="M-90 -40H70L104 -52Q98 -8 78 18H-80Q-94 -10 -90 -40Z" fill="${c}"/><rect x="-34" y="-104" width="70" height="64" fill="#fffaf0"/><rect x="-24" y="-92" width="50" height="22" fill="#33406b"/><rect x="-66" y="-92" width="22" height="52" fill="${INK}"/></g>`;
const digger = `<g><rect x="-62" y="-26" width="124" height="34" rx="17" fill="#2a2233"/>${[-42, -14, 14, 42].map((x) => `<circle cx="${x}" cy="-9" r="9" fill="#7b7488"/>`).join('')}<rect x="-46" y="-66" width="96" height="40" rx="6" fill="${AM}"/><path d="M-40 -66V-112H4L18 -66Z" fill="${AM}"/><path d="M-32 -70V-104H0L10 -70Z" fill="#bfe0ff"/></g>`;
const ripples = (id, n, x0, y0, w, h, c = '#5fa0e6') => `<g id="${id}" stroke="${c}" stroke-width="6" stroke-linecap="round" opacity=".35">${Array.from({ length: n }, () => { const x = x0 + R() * w, y = y0 + R() * h; return `<path d="M${x.toFixed(0)} ${y.toFixed(0)}h${(40 + R() * 70).toFixed(0)}"/>`; }).join('')}</g>`;
const dunes = (ys) => ys.map((y, i) => `<path d="M${-120 + i * 70} ${y}Q${200 + i * 60} ${y - 46} ${520 + i * 40} ${y}T1240 ${y - 6}" fill="none" stroke="${SAND2}" stroke-width="9" opacity=".55"/>`).join('');

// ===== S1a: seen from above, the ship turns and jams =====
shot('S1', 0, Q.long - EARLY, `<rect width="1080" height="1920" fill="${SAND}"/>${dunes([215, 880, 1530, 1640, 1770])}
   <rect y="960" width="1080" height="460" fill="${SEA}"/><path d="M0 960H1080M0 1420H1080" stroke="#fff3dc" stroke-width="12" opacity=".5"/>${ripples('rp1', 24, 0, 990, 1000, 400)}
   <g id="qL">${[0, 1, 2].map((i) => `<g class="ql">${smallTop(['#fff3dc', AM, TEAL][i])}</g>`).join('')}</g><g id="qR">${[0, 1, 2].map((i) => `<g class="qr">${smallTop([TEAL, '#fff3dc', AM][i])}</g>`).join('')}</g>
   <g id="dust" fill="#ffd993">${Array.from({ length: 22 }, () => '<circle r="10"/>').join('')}</g><g id="ts">${topShip()}</g>
   ${txt(64, 272, L.place, 58, INK, 'start', 'Barlow')}${(() => { let y = 300; return L.head.map(([s, z], i) => { y += z * (i ? 1.04 : .93); return txt(58, y, s, z, INK, 'start'); }).join(''); })()}`,
(t) => {
  const hit = Q.block, p = ease.inOut(clamp(t / hit)), k = t - hit, j = k > 0 ? Math.sin(k * 38) * 9 * Math.exp(-k * 5) : 0;
  tr($('ts'), `translate(${360 + 180 * p} ${1190 + j}) rotate(${(-8 - 30 * p + j * .12).toFixed(2)})`);
  [...$('dust').children].forEach((c, i) => { const up = i % 2, a = (up ? -1 : 1) * (.2 + (i * 37 % 60) / 60), v = 90 + (i * 53) % 160, q = clamp(k / 1.1), X = up ? 842 : 238, Y = up ? 962 : 1420; c.setAttribute('cx', X + Math.cos(i * 1.7) * v * ease.out(q)); c.setAttribute('cy', Y + (up ? -1 : 1) * Math.abs(a) * v * ease.out(q)); c.setAttribute('r', 6 + 16 * q); c.setAttribute('opacity', k > 0 ? .8 * (1 - q) : 0); });
  document.querySelectorAll('.ql').forEach((g, i) => { const e = [118, 40, -40][i], q = ease.out(prog(t, hit - .2 + i * .35, 1.2)); tr(g, `translate(${-90 + (e + 10 - -90) * q} ${[1100, 1040, 1160][i]})`); });
  document.querySelectorAll('.qr').forEach((g, i) => { const e = [960, 1035, 985][i], q = ease.out(prog(t, hit + i * .35, 1.2)); tr(g, `translate(${1180 + (e - 1180) * q} ${[1290, 1360, 1225][i]}) scale(-1 1)`); });
  tr($('rp1'), `translate(${Math.sin(t * .9) * 26} 0)`);
}, [1, 1.05], true);
// ===== S1b: next to the Eiffel Tower =====
shot('S1', Q.long - EARLY, Q.side - EARLY, `<rect width="1080" height="1920" fill="#171335"/>${Array.from({ length: 60 }, () => `<circle cx="${R() * 1080}" cy="${R() * 1100}" r="${1 + R() * 2.6}" fill="#cfd6ff" opacity="${.3 + R() * .6}"/>`).join('')}
   <rect y="1290" width="1080" height="630" fill="#0b0817"/><rect y="1290" width="1080" height="8" fill="#4a3d78"/>
   <g id="tw" transform="translate(300 1290)"><g fill="none" stroke="${AM}" stroke-linejoin="round"><path d="M-165 0Q-62 -190 -40 -420L-12 -690H12L40 -420Q62 -190 165 0H88Q60 -120 0 -124T-88 0Z" fill="#6e4a10" stroke-width="8"/><path d="M-104 -150H104M-60 -312H60M0 -690V-748M-126 -80L104 -150M126 -80L-104 -150M-84 -210L60 -312M84 -210L-60 -312M-50 -340L38 -440M50 -340L-38 -440M-32 -470L26 -560M32 -470L-26 -560" stroke-width="6"/></g></g>
   <g id="up"><g transform="translate(742 1290) rotate(-90) scale(.905) translate(476 0)">${sideShip('')}</g></g>
   <g id="m1">${txt(300, 500, '330 m', 84, AM)}</g><g id="m2">${txt(700, 366, '400 m', 116, RED)}</g>`,
(t) => {
  const a = Q.long - EARLY; tr($('up'), `translate(0 ${(1 - ease.out(prog(t, a + .1, .7))) * 1300})`); op($('m1'), prog(t, a + .12, .1)); op($('m2'), prog(t, a + .7, .1));
}, [1, 1.05]);
// ===== S1c: wedged between the banks =====
shot('S1', Q.side - EARLY, S(1)[1], `<rect width="1080" height="1920" fill="${RED}"/><path d="M150 0H930V1920H150Z" fill="${SEA}"/>${ripples('rp2', 34, 170, 60, 680, 1800)}<path d="M150 0V1920M930 0V1920" stroke="#fff3dc" stroke-width="12" opacity=".6"/><g id="wedge">${topShip()}</g>
   <g id="hz1" fill="${AM}">${[[106, 640], [974, 940]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="32"/>`).join('')}</g>`,
(t) => { const g = t - Q.side; tr($('wedge'), `translate(540 790) rotate(${(-9 + Math.sin(g * 9) * 1.1 * Math.exp(-g * 1.2)).toFixed(2)}) scale(1.13)`); op($('hz1'), Math.sin(g * 7.5) > 0 ? 1 : .25); }, [1.12, 1]);

// ===== S2a: on its way =====
const waves = (id, y, c, amp, len) => `<path id="${id}" d="M-400 ${y}${Array.from({ length: 16 }, (_, i) => `q${len / 4} ${i % 2 ? amp : -amp} ${len / 2} 0`).join('')}V1960H-400Z" fill="${c}"/>`;
shot('S2', S(2)[0], Q.wind - EARLY, `<rect width="1080" height="1920" fill="#1a1542"/>${Array.from({ length: 50 }, () => `<circle cx="${R() * 1080}" cy="${R() * 800}" r="${1 + R() * 2.4}" fill="#cfd6ff" opacity="${.3 + R() * .6}"/>`).join('')}<circle cx="230" cy="480" r="104" fill="#ffe9b8"/>
   ${waves('w1', 1150, '#123a70', 16, 300)}<g id="s2">${sideShip(L.ship)}</g>${waves('w2', 1196, SEA, 20, 360)}${waves('w3', 1290, '#0a2145', 22, 420)}`,
(t) => { const g = t - S(2)[0]; tr($('s2'), `translate(${470 + g * 26} ${1176 + Math.sin(t * 1.7) * 7}) rotate(${(Math.sin(t * 1.3) * .5).toFixed(2)}) scale(.96)`); tr($('w1'), `translate(${-((g * 60) % 300)} 0)`); tr($('w2'), `translate(${-((g * 130) % 360)} 0)`); tr($('w3'), `translate(${-((g * 200) % 420)} 0)`); }, [1, 1.05]);
// ===== S2b: wind, then the bank =====
{
  const w = Array.from({ length: 26 }, () => [R() * 1500, 230 + R() * 900, 900 + R() * 900, 160 + R() * 260]);
  shot('S2', Q.wind - EARLY, Q.pct - EARLY, `<rect width="1080" height="1920" fill="#c46a1a"/><rect width="1080" height="700" fill="#a9560f" opacity=".6"/><circle cx="820" cy="420" r="96" fill="#ffd993" opacity=".8"/>
    <g id="cam"><rect x="-200" y="1130" width="1500" height="900" fill="${SEA}"/><g id="s3">${sideShip('')}</g><path d="M-200 1176H1300V2000H-200Z" fill="${SEA}" opacity=".9"/>
    <path d="M700 2000Q730 1240 850 1120Q960 1030 1300 1010V2000Z" fill="${SAND}"/><path d="M850 1120Q960 1030 1300 1010" stroke="#ffd993" stroke-width="12" fill="none"/><g id="burst" fill="#ffd993">${Array.from({ length: 34 }, () => '<circle r="10"/>').join('')}</g></g>
    <rect y="1290" width="1080" height="640" fill="url(#dk)"/><defs><linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1a35" stop-opacity="0"/><stop offset=".22" stop-color="#0a1a35" stop-opacity=".88"/><stop offset="1" stop-color="#0a1a35" stop-opacity=".95"/></linearGradient></defs><g id="gust" stroke="#ffe7bd" stroke-width="7" stroke-linecap="round" opacity=".6" fill="none">${w.map(() => '<path/>').join('')}</g>`,
  (t) => {
    const hit = Q.hit + .18, k = t - hit, p = clamp((t - (Q.wind - EARLY)) / (hit - Q.wind + EARLY)), sh = k > 0 ? 26 * Math.exp(-k * 4.5) : 0;
    tr($('cam'), `translate(${(Math.sin(t * 61) * sh).toFixed(1)} ${(Math.sin(t * 73) * sh).toFixed(1)})`);
    tr($('s3'), `translate(${-150 + 460 * p * p + (k > 0 ? 26 * ease.out(clamp(k / .25)) : 0)} 1190) rotate(${k > 0 ? (-3.2 * ease.out(clamp(k / .35))).toFixed(2) : (Math.sin(t * 5) * .8).toFixed(2)}) scale(1.12)`);
    [...$('burst').children].forEach((c, i) => { const an = -Math.PI * (.12 + .76 * ((i * 29) % 34) / 34), v = 240 + (i * 71) % 420, q = Math.max(0, k); c.setAttribute('cx', 850 + Math.cos(an) * v * q); c.setAttribute('cy', 1110 + Math.sin(an) * v * q * 1.6 + 900 * q * q); c.setAttribute('r', 8 + (i % 5) * 4); c.setAttribute('opacity', k > 0 ? clamp(1.3 - q) : 0); });
    [...$('gust').children].forEach((e, i) => { const [x, y, v, l] = w[i], X = ((x + v * t) % 1700) - 400; e.setAttribute('d', `M${X.toFixed(0)} ${y.toFixed(0)}q${l / 3} -22 ${l * .7} 0t${l * .3} 4`); });
  }, [1, 1.06]);
}
// ===== S2c: twelve percent of world trade =====
shot('S2', Q.pct - EARLY, S(2)[1], `<rect width="1080" height="1920" fill="#0b1733"/><g transform="translate(0 560)"><path d="${D.land}" fill="#27406f"/><path id="rt" d="${D.suez}" fill="none" stroke="${AM}" stroke-width="11" stroke-linejoin="round" stroke-linecap="round" pathLength="100"/>
    <g id="flow" fill="#fffaf0">${Array.from({ length: 15 }, () => '<circle r="9"/>').join('')}</g>
    <g transform="translate(${D.at})"><circle id="pl" r="30" fill="none" stroke="#fffaf0" stroke-width="7"/><circle id="pt" r="17"/><g id="cx"><path d="M-52 -52L52 52M52 -52L-52 52" stroke="${RED}" stroke-width="26" stroke-linecap="round"/></g></g>
    ${txt(D.as[0] - 20, D.as[1] - 62, L.asia, 54, CR, 'end', 'Barlow')}${txt(D.eu[0] + 34, D.eu[1] - 18, L.eu, 54, CR, 'start', 'Barlow')}${txt(D.at[0] - 40, D.at[1] + 100, L.suez, 54, AM, 'end', 'Barlow')}</g>
    <rect width="1080" height="560" fill="#0b1733"/><rect y="559" width="1080" height="120" fill="url(#fd)"/><defs><linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1733"/><stop offset="1" stop-color="#0b1733" stop-opacity="0"/></linearGradient></defs>${L.lang === 'az' ? txt(58, 300, 'Dünya ticarətinin', 84, CR, 'start') + txt(52, 528, '12%-i', 236, AM, 'start') : txt(58, 512, '12%', 300, AM, 'start') + txt(652, 420, 'of world', 88, CR, 'start') + txt(652, 508, 'trade', 88, CR, 'start')}`,
(t) => {
  const a = Q.pct - EARLY, path = $('rt'), len = path.getTotalLength(), blocked = t > Q.stop, tt = Math.min(t, Q.stop);
  path.setAttribute('stroke', blocked ? '#8a4a4a' : AM);
  [...$('flow').children].forEach((c, i) => { let u = (i / 15 + (tt - a) * .11) % 1; const m = path.getPointAtLength(u * len); c.setAttribute('cx', m.x); c.setAttribute('cy', m.y); op(c, 1); });
  $('pt').setAttribute('fill', blocked ? RED : '#fffaf0'); const g = (t * 1.3) % 1; $('pl').setAttribute('r', 20 + 40 * g); op($('pl'), 1 - g);
  const x = back(prog(t, Q.stop, .3)); tr($('cx'), `scale(${Math.max(.001, x)})`);
}, [1, 1.04]);

// ===== S3a: the digger and the meme =====
shot('S3', S(3)[0], Q.q - EARLY, `<rect width="1080" height="1920" fill="#ffd36b"/><path d="M1080 200H420Q330 760 500 1230H1080Z" fill="${RED}"/><path d="M1080 1040H440Q466 1140 500 1230H1080Z" fill="#7d1a14"/>${[0, 1, 2, 3].map((i) => `<path d="M${404 - (i === 0 ? -8 : i * 8 - 4)} ${360 + i * 190}H1080" stroke="#c92a1d" stroke-width="7"/>`).join('')}
   <path d="M0 1230Q260 1170 520 1226T1080 1220V1920H0Z" fill="${SAND}"/><path d="M0 1230Q260 1170 520 1226T1080 1220" stroke="#ffe7a8" stroke-width="10" fill="none"/>
   <g transform="translate(200 1206) scale(1.15)">${digger}<g id="arm"><path d="M40 -60L108 -128" stroke="#e08a00" stroke-width="18" stroke-linecap="round"/><g id="fore" transform="translate(108 -128)"><path d="M0 0L52 62" stroke="#e08a00" stroke-width="15" stroke-linecap="round"/><path d="M38 52L78 48L70 92Q46 100 34 78Z" fill="#5a5266"/></g></g></g>
   <g id="crumb" fill="${SAND2}">${Array.from({ length: 10 }, () => '<circle r="7"/>').join('')}</g>
   <g id="lab">${txt(752, 640, L.todo[0], L.lang === 'en' ? 82 : 86, '#fffaf0')}${txt(752, 744, L.todo[1], L.lang === 'en' ? 82 : 86, '#fffaf0')}<g>${txt(196, 1000, L.me, 92, INK)}<path d="M196 1018V1050" stroke="${INK}" stroke-width="9" stroke-linecap="round"/></g></g>
   <g id="lol">${Array.from({ length: 12 }, () => `<g class="lo"><circle r="46" fill="#fffaf0"/><path d="M-26 -10q9 -14 18 0M8 -10q9 -14 18 0" stroke="${INK}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M-26 6H26Q22 34 0 34T-26 6Z" fill="${INK}"/><path d="M-34 2q-10 14 0 18q10 -4 0 -18M34 2q-10 14 0 18q10 -4 0 -18" fill="${BL}"/></g>`).join('')}</g>`,
(t) => {
  const a = S(3)[0], g = t - a, c = (g % 1) , up = c < .5 ? ease.inOut(c * 2) : 1 - ease.inOut((c - .5) * 2);
  tr($('arm'), `rotate(${-14 * up})`); tr($('fore'), `translate(108 -128) rotate(${26 * up - 6})`);
  [...$('crumb').children].forEach((e, i) => { const q = ((g * 1.4 + i / 10) % 1); e.setAttribute('cx', 356 + (i * 13) % 50 - 60 * q); e.setAttribute('cy', 1150 - 120 * Math.sin(q * Math.PI) + 60 * q); op(e, g > .3 ? 1 - q : 0); });
  op($('lab'), t > Q.net - .05 ? 1 : 0);
  document.querySelectorAll('.lo').forEach((e, i) => { const q = t - Q.net - .15 - i * .11, X = [56, 356, 520, 640, 760, 880, 1000, 90, 392, 580, 820, 960][i], Y = 1330 - q * (520 + (i * 47) % 200); tr(e, `translate(${X + Math.sin(q * 5 + i) * 22} ${Y}) scale(${Math.max(.001, back(clamp(q / .25)) * (.85 + (i % 3) * .2))}) rotate(${Math.sin(q * 6 + i) * 14})`); op(e, q <= 0 ? 0 : clamp((Y - (X > 420 ? 850 : 270)) / 90)); });
}, [1, 1.05], true);
// ===== S3b: the queue =====
{
  const cols = 15, pos = Array.from({ length: 422 }, (_, i) => [i % cols, Math.floor(i / cols)]);
  shot('S3', Q.q - EARLY, Q.a - EARLY, `<rect width="1080" height="1920" fill="${SEA}"/>${ripples('rp3', 26, 0, 230, 1000, 760)}<g id="fleet">${pos.map(([c, r], i) => `<g transform="translate(${92 + c * 64} ${262 + r * 25.5}) scale(${c % 2 ? '-.52 .62' : '.52 .62'})">${smallTop(pick(i))}</g>`).join('')}</g>
    <text id="cnt" x="58" y="1376" font-family="Anton" font-size="360" fill="${AM}">0</text>${txt(64, 1492, L.wait, 104, CR, 'start')}${txt(64, 1564, L.waitd, 46, '#bcd2f2', 'start', 'Barlow')}`,
  (t) => { const a = Q.q - EARLY, n = Math.round(422 * ease.inOut(prog(t, a + .1, Math.max(.8, Q.more - a + .5)))); [...$('fleet').children].forEach((e, i) => op(e, i < n ? 1 : 0)); $('cnt').textContent = n; }, [1, 1.03]);
}
// ===== S3c, d, e: furniture, coffee, gnomes =====
const drop = (id, a) => (t) => { const p = prog(t, a, .3); tr($(id), `translate(540 ${880 - (1 - back(p)) * 700}) rotate(${((1 - p) * 14 + Math.sin((t - a) * 5) * 1.6).toFixed(2)})`); };
shot('S3', Q.a - EARLY, Q.b - EARLY, `<rect width="1080" height="1920" fill="${BL}"/><ellipse cx="540" cy="1215" rx="330" ry="40" fill="#143a9c"/><g id="it1"><path d="M-310 -90H310V300H-310Z" fill="#c98b4a"/><path d="M-310 -90L-240 -190H240L310 -90Z" fill="#e0a663"/><path d="M-60 -190H60L76 -90V20H-76V-90Z" fill="#8a5a28" opacity=".5"/>${txt(0, 160, L.box, 150, INK)}<path d="M-240 230H-100M-240 256H-140" stroke="${INK}" stroke-width="9"/><path d="M196 262V206M172 226L196 200L220 226M252 262V206M228 226L252 200L276 226" stroke="${INK}" stroke-width="9" fill="none"/></g>`, drop('it1', Q.a - EARLY), [1, 1.04]);
shot('S3', Q.b - EARLY, Q.c - EARLY, `<rect width="1080" height="1920" fill="${AM}"/><ellipse cx="540" cy="1225" rx="280" ry="38" fill="#a86a00" opacity=".5"/><g id="it2"><path d="M-230 -290H230L250 320H-250Z" fill="#5b2f17"/><path d="M-230 -290H230V-220H-230Z" fill="#3d1d0c"/><circle cy="20" r="150" fill="#fffaf0"/><g transform="rotate(28 0 -10) translate(0 -10)"><ellipse rx="62" ry="92" fill="#5b2f17"/><path d="M0 -90Q-34 -30 0 0T0 90" stroke="#fffaf0" stroke-width="13" fill="none"/></g>${txt(0, 270, L.bag, 104, '#fffaf0')}</g>`, drop('it2', Q.b - EARLY), [1, 1.04], true);
shot('S3', Q.c - EARLY, S(3)[1], `<rect width="1080" height="1920" fill="${TEAL}"/>${Array.from({ length: 16 }, (_, i) => `<path d="M540 800L${540 + 2200 * Math.cos(i * 22.5 * Math.PI / 180)} ${800 + 2200 * Math.sin(i * 22.5 * Math.PI / 180)}L${540 + 2200 * Math.cos((i * 22.5 + 11) * Math.PI / 180)} ${800 + 2200 * Math.sin((i * 22.5 + 11) * Math.PI / 180)}Z" fill="#0f938e"/>`).join('')}<path d="M0 1180Q540 1120 1080 1180V1920H0Z" fill="#0b5f5c"/>
   <g id="gn"><g id="gb"><rect x="-120" y="230" width="100" height="70" rx="26" fill="${INK}"/><rect x="20" y="230" width="100" height="70" rx="26" fill="${INK}"/><path d="M-170 250Q-190 20 0 10T170 250Z" fill="${BL}"/><rect x="-172" y="150" width="344" height="42" fill="${INK}"/><rect x="-34" y="144" width="68" height="54" rx="8" fill="${AM}"/>
     <circle cy="-60" r="112" fill="#ffd2ae"/><path d="M-118 -50Q-126 190 0 206T118 -50Q60 10 0 -4T-118 -50Z" fill="#fffaf0"/><path d="M-60 -4Q-30 -30 0 -10Q30 -30 60 -4Q30 22 0 8T-60 -4Z" fill="#ece2cf"/><circle cy="-36" r="30" fill="#ff9d86"/><circle cx="-44" cy="-78" r="11" fill="${INK}"/><circle cx="44" cy="-78" r="11" fill="${INK}"/><path d="M-66 -106L-26 -98M66 -106L26 -98" stroke="#e8dcc4" stroke-width="13" stroke-linecap="round"/>
     <path d="M-136 -108Q-60 -160 0 -160T136 -108Q70 -300 -26 -440Q-90 -300 -136 -108Z" fill="${RED}"/></g>
     <g id="sg"><g transform="translate(${L.lang === 'az' ? 46 : 0} 0)"><path d="M190 300V-10" stroke="#8a5a28" stroke-width="22"/><rect x="60" y="-190" width="${L.lang === 'en' ? 330 : 370}" height="210" rx="14" fill="#fffaf0"/>${txt(60 + (L.lang === 'en' ? 165 : 185), -106, L.gnome[0], 76, INK)}${txt(60 + (L.lang === 'en' ? 165 : 185), -18, L.gnome[1], 76, RED)}<circle cx="190" cy="120" r="34" fill="#ffd2ae"/></g></g></g>`,
(t) => { const a = Q.c - EARLY, p = back(prog(t, a, .4)), g = t - a; tr($('gn'), `translate(${L.lang === 'az' ? 340 : 400} ${860 + (1 - p) * 800}) scale(1.12)`); tr($('gb'), `rotate(${(Math.sin(g * 6) * 2.4).toFixed(2)} 0 300)`); tr($('sg'), `rotate(${(-Math.sin(g * 6) * 3).toFixed(2)} 190 300)`); }, [1, 1.05]);

// ===== S4a: full moon, high tide, tugs =====
shot('S4', S(4)[0], Q.lesson - EARLY, `<rect width="1080" height="1920" fill="#141033"/>${Array.from({ length: 60 }, () => `<circle cx="${R() * 1080}" cy="${R() * 900}" r="${1 + R() * 2.4}" fill="#cfd6ff" opacity="${.3 + R() * .6}"/>`).join('')}<circle cx="540" cy="620" r="330" fill="#ffe9b8" opacity=".14"/><circle cx="540" cy="620" r="250" fill="#ffe9b8"/><g fill="#ecd092"><circle cx="450" cy="560" r="46"/><circle cx="630" cy="500" r="30"/><circle cx="640" cy="690" r="54"/><circle cx="500" cy="740" r="24"/></g>
   <path id="bk1" d="M-100 1960V1080Q120 1090 230 1240L330 1960Z" fill="${SAND2}"/><g id="s4">${sideShip('')}</g><g id="rope" stroke="#fff3dc" stroke-width="6" fill="none"><path/><path/></g><g id="t1">${tug(AM)}</g><g id="t2">${tug(TEAL)}</g><g id="tide">${waves('w4', 1236, SEA, 18, 340)}${waves('w5', 1320, '#0a2145', 20, 420)}</g>`,
(t) => {
  const a = S(4)[0], fr = Q.free, k = Math.max(0, t - fr), rise = ease.inOut(prog(t, a + .2, Math.max(.6, fr - a - .2))), go = 130 * k + 90 * k * k, sx = 240 + go, sy = 1236 - 30 * rise, rot = -4 * (1 - ease.out(prog(t, fr, .6)));
  tr($('s4'), `translate(${sx} ${sy}) rotate(${rot.toFixed(2)}) scale(.78)`); const pull = t < fr ? Math.sin(t * 16) * 4 : 0;
  const x1 = 762 + pull + go, x2 = 944 + pull + go; tr($('t1'), `translate(${x1} ${1246 - 30 * rise}) scale(.8)`); tr($('t2'), `translate(${x2} ${1262 - 30 * rise}) scale(.9)`);
  const bx = sx + 392, by = sy - 92 + rot * 6; [[x1 - 70, 1216 - 30 * rise], [x2 - 84, 1226 - 30 * rise]].forEach(([x, y], i) => $('rope').children[i].setAttribute('d', `M${bx} ${by}L${x} ${y}`));
  tr($('tide'), `translate(0 ${-34 * rise})`); tr($('w4'), `translate(${-(((t - a) * 70) % 340)} 0)`); tr($('w5'), `translate(${-(((t - a) * 120) % 420)} 0)`);
}, [1, 1.05]);
// ===== S4b: the lesson in type =====
{
  let y = 330; const H = L.lesson.reduce((s, l) => s + l[1] * 1.1, 0); y += (980 - H) / 2;
  shot('S4', Q.lesson - EARLY, Q.know - EARLY, `<rect width="1080" height="1920" fill="${AM}"/>${L.lesson.map(([s, z]) => { y += z * 1.1; return `<g class="ll">${txt(64, y, s, z, INK, 'start')}</g>`; }).join('')}
    <g id="bar"><rect x="52" y="1440" width="30" height="220" fill="${INK}"/><g id="boom"><rect x="40" y="1480" width="980" height="86" rx="10" fill="#fffaf0"/>${[0, 1, 2, 3, 4, 5].map((i) => `<path d="M${120 + i * 160} 1480H${200 + i * 160}L${150 + i * 160} 1566H${70 + i * 160}Z" fill="${RED}"/>`).join('')}</g></g>`,
  (t) => { const a = Q.any, n = document.querySelectorAll('.ll'), sp = (Q.know - a) * .5; n.forEach((l, i) => { const p = prog(t, a - .08 + sp / n.length * i, .14); op(l, p); tr(l, `translate(${(1 - ease.out(p)) * -90} 0)`); }); const d = prog(t, a + sp, .35); tr($('bar'), `translate(${((1 - back(d)) * 1150).toFixed(1)} 0)`); }, [1, 1.03], true);
}
// ===== S4c: the shelf =====
{
  const item = (x, y, c, n, id) => Array.from({ length: n }, (_, i) => `<g ${id ? `class="${id}"` : ''} transform="translate(${x + (i % 2) * 118} ${y - Math.floor(i / 2) * 106})"><rect x="-54" y="-100" width="108" height="100" rx="6" fill="${c}"/><rect x="-14" y="-100" width="28" height="100" fill="#000" opacity=".16"/></g>`).join('');
  shot('S4', Q.know - EARLY, Q.second - EARLY, `<rect width="1080" height="1920" fill="#17122e"/>${[560, 890, 1220].map((y) => `<rect x="90" y="${y}" width="900" height="22" fill="#5d4d92"/>`).join('')}<path d="M100 260V1290M980 260V1290" stroke="#5d4d92" stroke-width="20"/>
     ${item(220, 560, '#3b3266', 3)}${item(520, 560, '#3b3266', 2)}${item(782, 560, '#3b3266', 4)}${item(220, 890, '#3b3266', 4)}${item(782, 890, '#3b3266', 3)}${item(220, 1220, '#3b3266', 2)}${item(520, 1220, '#3b3266', 3)}${item(782, 1220, '#3b3266', 2)}
     <g id="hot">${item(520, 890, RED, 1)}<circle id="halo" cx="520" cy="840" r="96" fill="none" stroke="${RED}" stroke-width="8"/><g id="tag"><path d="M150 640H${L.lang === 'en' ? 620 : 690}V748H560L520 784L506 748H150Z" fill="#fffaf0"/>${txt(L.lang === 'en' ? 385 : 420, 722, L.only, 80, RED)}</g></g>
     <g id="saf">${[1, 2, 3, 4, 5].map((i) => { const X = 520 + (i % 2) * 118, Y = 890 - Math.floor(i / 2) * 106; return `<g class="sf" data-x="${X}" data-y="${Y}"><rect x="-54" y="-100" width="108" height="100" rx="6" fill="${AM}"/><rect x="-14" y="-100" width="28" height="100" fill="#000" opacity=".16"/></g>`; }).join('')}</g><g id="sl"><path d="M700 640V440H760" stroke="${AM}" stroke-width="7" fill="none"/></g>`,
  (t) => {
    const a = Q.know - EARLY, h = (t * 1.4) % 1; $('halo').setAttribute('r', 74 + 46 * h); op($('halo'), t < Q.keep ? 1 - h : 0); op($('hot'), prog(t, a + .2, .1));
    const p = back(prog(t, a + .75, .3)); tr($('tag'), `translate(520 784) scale(${t < Q.keep - .05 ? Math.max(.001, p) : .001}) translate(-520 -784)`); op($('sl'), 0);
    document.querySelectorAll('.sf').forEach((e, i) => { const q = clamp((t - Q.keep - i * .14) / .22); op(e, q > 0 ? 1 : 0); tr(e, `translate(${e.dataset.x} ${+e.dataset.y - (1 - q * q) * 420})`); });
  }, [1, 1.05]);
}
// ===== S4d: the second route, round Africa =====
shot('S4', Q.second - EARLY, Q.ask - EARLY, `<rect width="1080" height="1920" fill="#0b1733"/><g transform="translate(0 330)"><path d="${D.land}" fill="#27406f"/><path d="${D.suez}" fill="none" stroke="#ff3d2e" stroke-width="10" stroke-dasharray="4 20" stroke-linecap="round"/><path id="cp" d="${D.cape}" fill="none" stroke="${TEAL}" stroke-width="15" stroke-linejoin="round" stroke-linecap="round" pathLength="100" stroke-dasharray="100"/>
    <g transform="translate(${D.at})"><path d="M-34 -34L34 34M34 -34L-34 34" stroke="${RED}" stroke-width="20" stroke-linecap="round"/></g><g id="cs"><circle r="22" fill="#fffaf0"/></g>${txt(690, 470, L.r1, 60, RED)}<g id="r2">${txt(820, 800, L.r2, 92, '#3fe0d8')}</g></g><rect width="1080" height="130" fill="#0b1733"/><rect y="129" width="1080" height="260" fill="url(#fd2)"/><defs><linearGradient id="fd2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1733"/><stop offset="1" stop-color="#0b1733" stop-opacity="0"/></linearGradient></defs>`,
(t) => { const a = Q.second - EARLY, p = ease.inOut(prog(t, a + .15, Math.min(1.6, (Q.ask - a) * .75))); $('cp').setAttribute('stroke-dashoffset', 100 * (1 - p)); const m = $('cp').getPointAtLength($('cp').getTotalLength() * p); tr($('cs'), `translate(${m.x} ${m.y})`); op($('r2'), prog(t, a + .6, .15)); }, [1, 1.05]);
// ===== S4e: the question =====
{
  const H = L.ask.reduce((s, l) => s + l[1] * 1.12, 0); let y = 290 + (1240 - H) / 2;
  shot('S4', Q.ask - EARLY, S(4)[1], `<rect width="1080" height="1920" fill="${BL}"/>${L.ask.map(([s, z]) => { y += z * 1.12; return `<g class="aq">${txt(540, y, s, z, CR)}</g>`; }).join('')}`,
  (t) => { const a = Q.ask - EARLY, n = document.querySelectorAll('.aq'), sp = (S(4)[1] - a) * .6; n.forEach((l, i) => { const p = prog(t, a + sp * i / n.length, .16); op(l, p > 0 ? 1 : 0); tr(l, `translate(540 960) scale(${1.5 - .5 * ease.out(p)}) translate(-540 -960)`); }); }, [1, 1.05]);
}
const SFX_CUES = { horn: [.15, Q.free + .1], crash: [Q.block, Q.hit + .18], pop: [Q.net, Q.net + .22, Q.net + .44, Q.net + .66, Q.keep, Q.keep + .14, Q.keep + .28, Q.keep + .42] };
