// KNUST Islamic Centre tour. Units are metres; -z is the Qibla direction, +z faces the road side.
{
  const T = THREE, $ = id => document.getElementById(id), D = Math.PI / 180;
  const still = matchMedia('(prefers-reduced-motion:reduce)').matches, touch = matchMedia('(pointer:coarse)').matches;
  const G0 = 0, U0 = 3.8, B0 = -3.4;
  // front-of-building frame: s runs along the facade, w runs into the building
  const FL = [-13.25, 26.07], C30 = Math.cos(30 * D), FP = (s, w) => [FL[0] + s * C30 + w * .5, FL[1] + s * .5 - w * C30];
  // heading: 0 looks at the Qibla, clockwise positive (degrees)
  const PLACES = [
    ['g', 'Front entrance', ...FP(10.5, -9), 150 - 180 + 60, null], ['g', 'Car park', ...FP(23, -13), 345, null], ['g', 'Road entrance', ...FP(29, -34.5), 12, null],
    ['g', 'Forecourt', ...FP(13.6, 4.6), 335, G0], ['g', "Brothers' prayer area", 0, 14.2, 0, G0], ['g', 'Mihrab and minbar', -.6, 4.6, 6, G0],
    ['g', 'Right side ramp', ...FP(22.1, 3.4), 30, G0], ['g', "Brothers' ablution", ...FP(17.9, 23.3), 108, G0],
    ['g', 'Back lawn', 5, -17, 188, null], ['g', 'Garden steps', -15.4, 17.5, 20, null],
    ['u', "Sisters' prayer area", 0, 19.4, 0, U0], ['u', 'Balcony over the hall', 0, 11, 0, U0], ['u', 'Left corridor', -10.4, 22.6, 0, U0], ['u', 'Upper gallery', ...FP(17.6, 15.6), 214, U0],
    ['b', 'Basement lobby', 11.6, 10.6, 215, B0], ['b', 'Basement corridor', 8.4, 7.9, 270, B0], ['b', 'Basement door', 11, 3.2, 175, null], ['b', "Imam's office", 7.2, 5.6, 0, B0], ['b', 'GMSA office', 3, 5.6, 0, B0], ['b', 'Library', -3.4, 5.9, 318, B0], ['b', 'Conference room', -5.8, 8.6, 238, B0], ['b', "Muslicom's office", 3, 9.8, 214, B0]
  ].map(([f, n, x, z, h, y]) => ({ f, n, x, z, h: h * D, y }));
  const FLOORS = { g: 'Ground', u: 'Upper', b: 'Basement' };

  // ---------- loading with real progress ----------
  let got = 0; const TOTAL = 5772900, go = $('go');
  const grab = async (u, kind) => { const r = await fetch(u); if (!r.ok) throw new Error(u); const rd = r.body && r.body.getReader ? r.body.getReader() : null; let buf; if (rd) { const ch = []; for (; ;) { const { done, value } = await rd.read(); if (done) break; ch.push(value); got += value.length; go.textContent = `Loading ${Math.min(99, Math.round(got / TOTAL * 100))}%`; } buf = await new Blob(ch).arrayBuffer(); } else buf = await r.arrayBuffer(); return kind === 'json' ? JSON.parse(new TextDecoder().decode(buf)) : buf; };
  const tex = async (n, o = {}) => { const b = await grab(o.path || `tex/${n}.webp`); const url = URL.createObjectURL(new Blob([b], { type: 'image/webp' })); const im = new Image(); im.src = url; await im.decode(); const t = new T.Texture(im); t.colorSpace = o.data ? T.NoColorSpace : T.SRGBColorSpace; t.wrapS = t.wrapT = o.clamp ? T.ClampToEdgeWrapping : o.mirror ? T.MirroredRepeatWrapping : T.RepeatWrapping; t.anisotropy = o.data ? 1 : 8; if (o.data) { t.generateMipmaps = false; t.minFilter = T.LinearFilter; } t.flipY = o.flipY ?? true; t.needsUpdate = true; return t; };

  const canvas = $('view'), R = new T.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
  R.outputColorSpace = T.SRGBColorSpace; R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = 1.12;
  const S = new T.Scene(), cam = new T.PerspectiveCamera(62, 1, .08, 400);
  let pr = Math.min(devicePixelRatio || 1, touch ? 1.6 : 2);
  const size = () => { const w = innerWidth, h = innerHeight; R.setPixelRatio(pr); R.setSize(w, h, false); cam.aspect = w / h; cam.fov = w < h ? 72 : 60; cam.updateProjectionMatrix(); };
  addEventListener('resize', size); size();

  const HGT = `float gy(vec2 p){vec2 d=p-vec2(-13.25,26.07);float w=d.x*.5-d.y*.8660254,s=d.x*.8660254+d.y*.5;
    float r=w<2.?-.45:w<28.?mix(-.45,-3.25,(w-2.)/26.):mix(-3.25,-3.42,clamp((w-28.)/6.,0.,1.));
    float l=p.y<2.?-3.42:p.y<12.1?mix(-3.42,-3.3,(p.y-2.)/10.1):p.y<12.2?mix(-3.3,-1.75,(p.y-12.1)*10.):mix(-1.75,-.55,clamp((p.y-12.2)/11.8,0.,1.));
    float k=clamp((s-6.)/6.,0.,1.);return w<1.?-.45+max(0.,-w-26.)*.02:mix(l,r,k);}`;
  const lerp = (a, b, t) => a + (b - a) * t, cl = (v, a, b) => Math.min(b, Math.max(a, v));
  const gy = (x, z) => { const dx = x - FL[0], dz = z - FL[1], w = dx * .5 - dz * C30, s = dx * C30 + dz * .5; if (w < 1) return -.45 + Math.max(0, -w - 26) * .02; const r = w < 2 ? -.45 : w < 28 ? lerp(-.45, -3.25, (w - 2) / 26) : lerp(-3.25, -3.42, cl((w - 28) / 6, 0, 1)); const l = z < 2 ? -3.42 : z < 12.1 ? lerp(-3.42, -3.3, (z - 2) / 10.1) : z < 12.2 ? lerp(-3.3, -1.75, (z - 12.1) * 10) : lerp(-1.75, -.55, cl((z - 12.2) / 11.8, 0, 1)); return lerp(l, r, cl((s - 6) / 6, 0, 1)); };
  const FOG = `vec3 haze(vec3 c,float d){return mix(c,vec3(.66,.74,.80),(1.-exp(-d*.0013)));}`;

  let M, probe, segs, walk, foot, me, meKind = 'm', meCol = People.COLOURS.m[0][1], ready = false, playing = false, first = false;
  const P = { x: PLACES[0].x, y: -.45, z: PLACES[0].z, h: PLACES[0].h, v: 0 }, look = { yaw: PLACES[0].h, pitch: -.06, dist: 4.2 }, sunV = new T.Vector3();

  async function load() {
    const [meta, bin] = await Promise.all([grab('scene.json', 'json'), grab('geometry.json', 'json').then(j => { const parts = j.data.map(atob), n = parts.reduce((a, p) => a + p.length, 0), u = new Uint8Array(n); let o = 0; for (const p of parts) for (let i = 0; i < p.length; i++)u[o++] = p.charCodeAt(i); return u.buffer; })]); M = meta; sunV.fromArray(meta.sun);
    const names = [...new Set(meta.meshes.map(m => m.tex).filter(Boolean))], mir = {}; meta.meshes.forEach(m => { if (m.mirror) mir[m.tex] = 1; });
    const TX = {}; const jobs = names.map(async n => { TX[n] = await tex(n, { mirror: mir[n] }); }); let sky, light, tree, shrub, pA, pB, mask;
    jobs.push((async () => { sky = await tex('sky', { clamp: 1 }); sky.wrapS = T.RepeatWrapping; sky.generateMipmaps = false; sky.minFilter = T.LinearFilter; })(), (async () => { light = await tex('', { path: 'light.webp', data: 1, clamp: 1, flipY: false }); })(), (async () => { tree = await tex('tree', { clamp: 1 }); })(), (async () => { shrub = await tex('shrub', { clamp: 1 }); })(), (async () => { pA = await tex('panoA', { clamp: 1 }); })(), (async () => { pB = await tex('panoB', { clamp: 1 }); })(), (async () => { mask = await tex('', { path: 'gmask.png', data: 1, clamp: 1, flipY: false }); })());
    await Promise.all(jobs);
    // sky dome
    const dome = new T.Mesh(new T.SphereGeometry(300, 48, 24), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, toneMapped: true, uniforms: { t: { value: sky } }, vertexShader: 'varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*mat4(mat3(modelViewMatrix))*vec4(position,1.);gl_Position=p.xyww;}', fragmentShader: `uniform sampler2D t;varying vec3 d;void main(){vec3 n=normalize(d);float el=asin(clamp(n.y,-1.,1.))/${D.toFixed(8)};float az=atan(n.x,-n.z)/6.2831853;vec2 uv=vec2(fract(az),(el+6.)/96.);vec3 c=texture2D(t,uv).rgb;gl_FragColor=vec4(c*1.25,1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}` })); dome.renderOrder = -2; dome.frustumCulled = false; S.add(dome);
    // building: every surface carries its own baked sunlight and bounce light
    const VS = `attribute vec2 l;varying vec2 vu,vl;varying vec3 vp,vn;void main(){vu=uv;vl=l;vp=position;vn=normal;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`;
    const FS = `uniform sampler2D map,lm,sky;uniform vec3 col;uniform float gloss,em,al;varying vec2 vu,vl;varying vec3 vp,vn;${FOG}
      vec3 env(vec3 r){float el=asin(clamp(r.y,-1.,1.))*57.29578;float az=atan(r.x,-r.z)/6.2831853;vec3 s=textureLod(sky,vec2(fract(az),(max(el,1.)+6.)/96.),0.).rgb*1.2;return mix(vec3(.10,.14,.07),s,smoothstep(2.,9.,el));}
      void main(){vec4 t=vec4(1.);
      #ifdef TEX
      t=texture2D(map,vu);
      #ifdef GRASS
      vec3 g2=texture2D(map,vu*.37+.31).rgb;float n=texture2D(map,vu*.041).g;t.rgb=mix(t.rgb,g2,.45)*(.72+n*1.9)*vec3(1.06,1.02,.92);
      #endif
      #ifdef PAVE
      float n=texture2D(map,vu*.083).g+texture2D(map,vu*.021+.4).g;t.rgb*=.62+n*.95;
      #endif
      #endif
      #ifdef CUT
      if(t.a<.5)discard;
      #endif
      vec3 e=texture2D(lm,vl).rgb;vec3 L=e*e*${meta.LM.toFixed(2)};vec3 c=t.rgb*col*L;
      #ifdef EMIT
      c=t.rgb*col*EMIT;
      #endif
      #ifdef LIT
      L=vec3(.8);c=col*.5;
      #endif
      if(gloss>0.){vec3 v=normalize(vp-cameraPosition),n=normalize(vn);if(dot(v,n)>0.)n=-n;float f=.04+.96*pow(1.-max(0.,-dot(v,n)),5.);vec3 r=reflect(v,n);
      #ifdef GLASS
      c=mix(c,env(r)*min(1.,dot(L,vec3(.5))+.25),clamp(f*gloss*1.6+.03,0.,1.));
      #else
      vec3 h=normalize(vec3(${meta.sun.map(v => v.toFixed(3)).join(',')})-v);c+=L*(f*gloss*1.5)*mix(.35,1.,r.y*.5+.5);
      #endif
      }
      c=haze(c,distance(vp,cameraPosition));gl_FragColor=vec4(c,al);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      }`;
    for (const m of meta.meshes) {
      const g = new T.BufferGeometry(), F = (k, C, n, norm) => new T.BufferAttribute(new C(bin, m[k][0], m[k][1]), n, norm); g.setAttribute('position', F('p', Float32Array, 3)); g.setAttribute('normal', F('nr', Int8Array, 4, true)); g.setAttribute('uv', F('uv', Float32Array, 2)); g.setAttribute('l', F('l', Uint16Array, 2, true)); g.setIndex(F('i', Uint32Array, 1));
      const d = {}; if (m.tex) d.TEX = 1; if (m.n === 'grass' || m.n === 'hedge') d.GRASS = 1; if (m.n === 'paving') d.PAVE = 1; if (/^w(arch|rect|trans|grille)$/.test(m.n) || m.n === 'glass') d.GLASS = 1; if (m.n === 'mspan') d.CUT = 1; if (m.em) d.EMIT = m.em < 1 ? '1.25' : '1.7'; if (m.n === 'glass') d.LIT = 1;
      const tr = m.n === 'glass', c = new T.Color().setRGB(...m.col, T.SRGBColorSpace);
      const mat = new T.ShaderMaterial({ defines: d, uniforms: { map: { value: TX[m.tex] || null }, lm: { value: light }, sky: { value: sky }, col: { value: new T.Vector3(c.r, c.g, c.b) }, gloss: { value: m.gloss }, em: { value: m.em }, al: { value: tr ? m.alpha : 1 } }, vertexShader: VS, fragmentShader: FS, transparent: tr, depthWrite: !tr, side: tr ? T.DoubleSide : T.FrontSide });
      const o = new T.Mesh(g, mat); o.frustumCulled = false; if (tr) o.renderOrder = 5; S.add(o);
    }
    probe = new Uint8Array(bin, meta.probe[0], meta.probe[1]);
    // horizon: the real treeline and hostel, stitched from the walk-round video
    const ring = (t, a0, a1, y0, flip) => { const n = 14, p = [], u = [], ix = [], r = 82, cx = 3, cz = 12; for (let i = 0; i <= n; i++) { const a = lerp(a0, a1, i / n) * D, x = cx + r * Math.sin(a), z = cz - r * Math.cos(a), b = flip ? 1 - i / n : i / n; p.push(x, y0, z, x, y0 + 20.2, z); u.push(b, 0, b, 1); if (i < n) { const k = i * 2; ix.push(k, k + 2, k + 3, k, k + 3, k + 1); } } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(u, 2)); g.setIndex(ix); const m = new T.Mesh(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, uniforms: { t: { value: t } }, vertexShader: 'varying vec2 u;varying vec3 p;void main(){u=uv;p=position;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}', fragmentShader: `uniform sampler2D t;varying vec2 u;varying vec3 p;${FOG}void main(){vec4 c=texture2D(t,u);if(c.a<.02)discard;gl_FragColor=vec4(haze(c.rgb*1.15,distance(p,cameraPosition)*.7),c.a);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}` })); m.renderOrder = -1; m.frustumCulled = false; S.add(m); };
    ring(pA, 60, 158, -5.6, false); for (let i = 0; i < 5; i++) { const a = 158 + i * 52.4; ring(pB, a, a + 52.4, i < 2 ? -3.2 : -5.6, i % 2 === 0); }
    // trees: photographs of the trees on site, always turned to face the visitor
    const card = (t, list, asp, k) => { const g = new T.InstancedBufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute([-.5, 0, 0, .5, 0, 0, .5, 1, 0, -.5, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); g.setAttribute('q', new T.InstancedBufferAttribute(new Float32Array(list.flatMap((t, i) => [t[0], t[1] - (k ? .05 : .12), t[2], t[3]])), 4)); g.setAttribute('w', new T.InstancedBufferAttribute(new Float32Array(list.map((_, i) => i % 2 ? 1 : -1)), 1)); g.instanceCount = list.length; const m = new T.Mesh(g, new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { t: { value: t }, tm: tick }, vertexShader: `attribute vec4 q;attribute float w;uniform float tm;varying vec2 u;varying vec3 p;varying float s;void main(){u=vec2((position.x*w)+.5,position.y);vec3 f=cameraPosition-q.xyz;f.y=0.;f=normalize(f);vec3 r=vec3(f.z,0.,-f.x);float bend=position.y*position.y*.045*sin(tm*.9+q.x)*${still ? '0.' : '1.'};p=q.xyz+r*(position.x*q.w*${asp.toFixed(3)}*(1.+.08*sin(q.x*3.1))+bend)+vec3(0.,position.y*q.w,0.);s=(.92+.22*sin(q.z*2.3))*mix(.42,1.,smoothstep(.20,.34,position.y))+.25*max(0.,dot(f,normalize(vec3(${meta.sun[0]},0.,${meta.sun[2]}))));gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`, fragmentShader: `uniform sampler2D t;varying vec2 u;varying vec3 p;varying float s;${FOG}void main(){vec4 c=texture2D(t,u);if(c.a<.45)discard;c.rgb*=mix(vec3(1.3,.98,.8),vec3(1.),smoothstep(.2,.3,u.y));gl_FragColor=vec4(haze(c.rgb*s*1.55,distance(p,cameraPosition)),1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}` })); m.frustumCulled = false; S.add(m); };
    card(tree, meta.trees.filter(t => t[4] === 0), 820 / 735, 0); card(shrub, meta.trees.filter(t => t[4] === 1), 498 / 420, 1);
    // grass blades that follow the visitor
    const N = touch ? 15000 : 26000, gg = new T.InstancedBufferGeometry(); gg.setAttribute('position', new T.Float32BufferAttribute([-1, 0, 0, 1, 0, 0, -.62, .55, 0, .62, .55, 0, 0, 1, 0], 3)); gg.setIndex([0, 1, 3, 0, 3, 2, 2, 3, 4]); const q = new Float32Array(N * 4); for (let i = 0; i < N; i++)q.set([Math.random(), Math.random(), Math.random(), Math.random()], i * 4); gg.setAttribute('q', new T.InstancedBufferAttribute(q, 4)); gg.instanceCount = N;
    const gl = meta.meshes.find(m => m.n === 'grass'), lr = lightRect(bin, gl); const grass = new T.Mesh(gg, new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { lm: { value: light }, mk: { value: mask }, c0: { value: new T.Vector2() }, tm: tick, lr: { value: lr } }, vertexShader: `attribute vec4 q;uniform sampler2D lm,mk;uniform vec2 c0;uniform float tm;uniform vec4 lr;varying vec3 c;varying vec3 p;${HGT}
      void main(){const float A=26.;vec2 b=(q.xy-floor(q.xy-(c0/A)+.5))*A;b=q.xy*A+A*floor((c0-q.xy*A)/A+.5);vec2 m=(b-vec2(-36.,-24.))/84.;float ok=(m.x>0.&&m.y>0.&&m.x<1.&&m.y<1.)?texture2D(mk,m).r:0.;float d=distance(b,c0);float fade=smoothstep(13.,8.,d);float h=(.05+.085*q.z)*fade*step(.5,ok);
      float a=q.w*6.283;vec2 dir=vec2(cos(a),sin(a));float wd=.0065+.0045*q.z;float lean=(.35+q.w*.5)*position.y*position.y*h+sin(tm*1.7+b.x*1.3+b.y)*.012*position.y*${still ? '0.' : '1.'}*fade;
      p=vec3(b.x+dir.x*position.x*wd*step(.001,h)-dir.y*lean,gy(b)+position.y*h,b.y+dir.y*position.x*wd*step(.001,h)+dir.x*lean);vec3 e=texture2D(lm,lr.xy+m*lr.zw).rgb;c=e*e*${meta.LM.toFixed(2)}*mix(vec3(.05,.10,.025),vec3(.17,.27,.065)*(1.+.5*q.z),position.y);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`, fragmentShader: `varying vec3 c;varying vec3 p;void main(){gl_FragColor=vec4(c,1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}` })); grass.frustumCulled = false; S.add(grass); S.userData.grass = grass;
    // collision data
    foot = meta.foot; segs = grid(new Float32Array(bin, ...meta.nav), 6, a => [Math.min(a[0], a[2]), Math.min(a[1], a[3]), Math.max(a[0], a[2]), Math.max(a[1], a[3])], .4); walk = grid(new Float32Array(bin, ...meta.walk), 9, a => [Math.min(a[0], a[3], a[6]), Math.min(a[2], a[5], a[8]), Math.max(a[0], a[3], a[6]), Math.max(a[2], a[5], a[8])], .05);
    hemi = new T.HemisphereLight('#ffffff', '#8a8272', 1); sunL = new T.DirectionalLight('#ffe9cc', 1); S.add(hemi, sunL, sunL.target);
  }
  function lightRect(bin, m) { // uv rect of the near-terrain light chart, recovered from two grass vertices
    const p = new Float32Array(bin, ...m.p), l = new Uint16Array(bin, ...m.l); let a = -1, b = -1, best = 0; for (let i = 0; i < p.length / 3; i++) { const x = p[i * 3], z = p[i * 3 + 2]; if (x < -36 || x > 48 || z < -24 || z > 60) continue; a = i; break; } for (let i = a + 1; i < p.length / 3; i++) { const x = p[i * 3], z = p[i * 3 + 2]; if (x < -36 || x > 48 || z < -24 || z > 60) break; const d = Math.min(Math.abs(x - p[a * 3]), Math.abs(z - p[a * 3 + 2])); if (d > best) { best = d; b = i; } }
    const U = i => [l[i * 2] / 65535, l[i * 2 + 1] / 65535], mx = i => (p[i * 3] + 36) / 84, mz = i => (p[i * 3 + 2] + 24) / 84, A = U(a), B = U(b), sx = (B[0] - A[0]) / (mx(b) - mx(a)), sz = (B[1] - A[1]) / (mz(b) - mz(a)); return new T.Vector4(A[0] - mx(a) * sx, A[1] - mz(a) * sz, sx, sz);
  }
  const tick = { value: 0 }; let hemi, sunL;
  function grid(a, n, box, pad) { const m = new Map(), k = (x, z) => x * 1000 + z; for (let i = 0; i < a.length; i += n) { const e = a.subarray(i, i + n), b = box(e); for (let x = Math.floor((b[0] - pad) / 2); x <= Math.floor((b[2] + pad) / 2); x++)for (let z = Math.floor((b[1] - pad) / 2); z <= Math.floor((b[3] + pad) / 2); z++) { const q = k(x, z); (m.get(q) || m.set(q, []).get(q)).push(e); } } return (x, z) => m.get(k(Math.floor(x / 2), Math.floor(z / 2))) || []; }
  const inside = (x, z) => { let c = false; for (let i = 0, j = foot.length - 1; i < foot.length; j = i++) { const [a, b] = foot[i], [p, q] = foot[j]; if ((b > z) !== (q > z) && x < (p - a) * (z - b) / (q - b) + a) c = !c; } return c; };
  function floorAt(x, z, y) { let best = -99; for (const t of walk(x, z)) { const d = (t[5] - t[8]) * (t[0] - t[6]) + (t[6] - t[3]) * (t[2] - t[8]); if (Math.abs(d) < 1e-9) continue; const a = ((t[5] - t[8]) * (x - t[6]) + (t[6] - t[3]) * (z - t[8])) / d, b = ((t[8] - t[2]) * (x - t[6]) + (t[0] - t[6]) * (z - t[8])) / d, c = 1 - a - b; if (a < -.002 || b < -.002 || c < -.002) continue; const h = a * t[1] + b * t[4] + c * t[7]; if (h <= y + .55 && h > best) best = h; } if (!inside(x, z) && !(x > -16.55 && x < -14.35 && z > 12.12 && z < 15.25)) { const g = gy(x, z) + .02; if (g > best) best = g; } return best; }
  function push(p, y, r = .27) { for (let k = 0; k < 3; k++) { let hit = false; for (const s of segs(p.x, p.z)) { if (s[4] > y + 1.5 || s[5] < y + .45) continue; const dx = s[2] - s[0], dz = s[3] - s[1], L = dx * dx + dz * dz || 1e-9, t = cl(((p.x - s[0]) * dx + (p.z - s[1]) * dz) / L, 0, 1), ex = p.x - s[0] - dx * t, ez = p.z - s[1] - dz * t, d = Math.hypot(ex, ez); if (d < r && d > 1e-6) { p.x += ex / d * (r - d); p.z += ez / d * (r - d); hit = true; } } if (!hit) break; } }
  // how far the camera can sit back before it meets a wall, floor or ceiling
  function boom(o, dx, dy, dz, max) { let free = max; const n = 24; for (let i = 1; i <= n; i++) { const t = max * i / n, x = o.x + dx * t, y = o.y + dy * t, z = o.z + dz * t; for (const s of segs(x, z)) { if (y < s[4] - .1 || y > s[5] + .12) continue; const ax = s[2] - s[0], az = s[3] - s[1], L = ax * ax + az * az || 1e-9, k = cl(((x - s[0]) * ax + (z - s[1]) * az) / L, 0, 1), d = Math.hypot(x - s[0] - ax * k, z - s[1] - az * k); if (d < .2) { return Math.max(.25, t - max / n * 1.3); } } if (!inside(x, z) && y < gy(x, z) + .25) return Math.max(.4, t - max / n); if (inside(x, z)) { const f = zoneFloor(o.y - 1.5, x, z); if (y < f + .2 || y > f + ceil(f, x, z)) return Math.max(.3, t - max / n); } } return free; }
  const zoneFloor = (y) => y > 3 ? U0 : y > -1 ? G0 : B0;
  const ceil = (f, x, z) => { if (f === B0) return 2.95; const hall = Math.abs(x) < 8.8; if (f === U0) return 3.6; if (hall && z < 9.9 && z > 0) return 7.3; const dx = x - FL[0], dz = z - FL[1], w = dx * .5 - dz * C30; if (z > 24.1 && w < 12.8) return 7.4; return 3.35; };
  function lightAt() { // sample the baked light where the character stands
    const lv = P.y > 2.4 ? 1 : P.y < -1.4 && inside(P.x, P.z) ? 2 : 0, gx = cl(P.x + 36 - .5, 0, 82.9), gz = cl(P.z + 24 - .5, 0, 82.9), x0 = gx | 0, z0 = gz | 0, fx = gx - x0, fz = gz - z0, o = [0, 0, 0, 0]; for (const [i, j, w] of [[0, 0, (1 - fx) * (1 - fz)], [1, 0, fx * (1 - fz)], [0, 1, (1 - fx) * fz], [1, 1, fx * fz]]) { const k = ((lv * 84 + z0 + j) * 84 + x0 + i) * 4; for (let c = 0; c < 4; c++)o[c] += probe[k + c] / 255 * w; } return o;
  }
  const lt = [.6, .6, .6, 0];
  function applyLight(dt) { const o = lightAt(), k = Math.min(1, dt * 7); for (let i = 0; i < 4; i++)lt[i] += (o[i] - lt[i]) * k; hemi.color.setRGB(lt[0] ** 2 * M.LM, lt[1] ** 2 * M.LM, lt[2] ** 2 * M.LM); hemi.groundColor.copy(hemi.color).multiplyScalar(.5); hemi.intensity = 3.0; const amb = (hemi.color.r + hemi.color.g) / 2; sunL.intensity = 4.2 * lt[3] + amb * 1.1 * (1 - lt[3]); if (lt[3] > .4) sunL.position.set(P.x + sunV.x * 10, P.y + sunV.y * 10, P.z + sunV.z * 10); else sunL.position.set(P.x + Math.sin(look.yaw + 2.4) * 6, P.y + 7, P.z - Math.cos(look.yaw + 2.4) * 6); sunL.target.position.set(P.x, P.y + 1, P.z); if (me) { me.cast.material.opacity = cl(lt[3] * 1.3 - .25, 0, .62); me.cast.visible = me.cast.material.opacity > .02; me.cast.rotation.set(-Math.PI / 2, Math.atan2(sunV.x, sunV.z) - me.group.rotation.y, 0); } }

  // ---------- input ----------
  const keys = new Set(), joy = { x: 0, y: 0, id: null }, ptr = new Map(); let pinch = 0;
  addEventListener('keydown', e => { if (!playing || !$('map').hidden) { if (e.key === 'Escape') closeMap(); return; } const k = e.key.toLowerCase(); if (/^(w|a|s|d|arrow\w+|shift)$/.test(k)) { keys.add(k); if (k.startsWith('arrow')) e.preventDefault(); hideHint(); } if (k === 'm') openMap(); if (k === 'v') eye(); }); addEventListener('keyup', e => keys.delete(e.key.toLowerCase())); addEventListener('blur', () => keys.clear());
  const st = $('stick'), nub = st.firstElementChild; const setJoy = e => { const b = st.getBoundingClientRect(), r = b.width / 2; let x = (e.clientX - b.left - r) / (r * .78), y = (e.clientY - b.top - r) / (r * .78); const l = Math.hypot(x, y); if (l > 1) { x /= l; y /= l; } joy.x = x; joy.y = y; nub.style.transform = `translate(${x * 36}px,${y * 36}px)`; };
  st.addEventListener('pointerdown', e => { joy.id = e.pointerId; try { st.setPointerCapture(e.pointerId); } catch { } setJoy(e); hideHint(); }); st.addEventListener('pointermove', e => { if (e.pointerId === joy.id) setJoy(e); }); const endJoy = e => { if (e.pointerId === joy.id) { joy.id = null; joy.x = joy.y = 0; nub.style.transform = ''; } }; st.addEventListener('pointerup', endJoy); st.addEventListener('pointercancel', endJoy);
  canvas.addEventListener('pointerdown', e => { ptr.set(e.pointerId, [e.clientX, e.clientY]); try { canvas.setPointerCapture(e.pointerId); } catch { } }); canvas.addEventListener('pointermove', e => { const p = ptr.get(e.pointerId); if (!p) return; const dx = e.clientX - p[0], dy = e.clientY - p[1]; p[0] = e.clientX; p[1] = e.clientY; if (ptr.size === 2) { const [a, b] = [...ptr.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pinch) look.dist = cl(look.dist * pinch / d, 1.6, 9); pinch = d; return; } const k = touch ? .0052 : .0042; look.yaw += dx * k; look.pitch = cl(look.pitch - dy * k, -1.15, first ? 1.25 : .62); }); const up = e => { ptr.delete(e.pointerId); pinch = 0; }; canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up); canvas.addEventListener('wheel', e => { e.preventDefault(); look.dist = cl(look.dist * (1 + e.deltaY * .001), 1.6, 9); }, { passive: false });
  const hint = $('hint'); if (!touch) hint.textContent = 'Walk with W A S D or the arrow keys. Drag to look around. Press M for the map.'; const hideHint = () => { if (hint.style.opacity !== '0') { hint.style.opacity = '0'; setTimeout(() => hint.hidden = true, 600); } };
  const eye = () => { first = !first; $('eye').textContent = first ? 'Follow view' : 'Eye view'; look.pitch = cl(look.pitch, -1, .6); }; $('eye').onclick = eye;

  // ---------- map ----------
  const hallP = [[-9, 0], [9, 0], [9, 24], [-9, 24]], men = [[-9, 0], [9, 0], [9, 19.5], [-9, 19.5]], poly = a => a.map(p => p.map(v => v.toFixed(2)).join()).join(' '), r4 = (s0, s1, w0, w1) => [FP(s0, w0), FP(s1, w0), FP(s1, w1), FP(s0, w1)];
  function planSVG(f, big) {
    const F = foot ? poly(foot) : '', st = 'stroke="#7d5746" stroke-width=".25"', shp = (a, c) => `<polygon points="${poly(a)}" fill="${c}" ${st}/>`; let s = '';
    if (big) s += `<polygon points="${poly([FP(6.6, 0), FP(6.6, -29), FP(16, -29), FP(13.4, -31.5), FP(44.6, -31.5), FP(42, -29), FP(50, -29), FP(50, -3), FP(33, 0), FP(28.6, 1), FP(28.6, 33), FP(17, 33), FP(17, 0)])}" fill="#c9b5a6"/><polygon points="${poly(r4(-60, 80, -38.5, -31.5))}" fill="#a9a5a0"/>`;
    if (f === 'g') { s += `<polygon points="${F}" fill="#f7ece0" ${st}/>` + shp(men, '#7fb1a1') + shp(r4(17, 20.95, 19.2, 28.2), '#d8e3e6') + shp(r4(7, 14, -3, 0), '#7f9a4c') + shp(r4(13.9, 17, 25.9, 31.4), '#e3c08a') + shp(r4(1.9, 7, .3, 1.75), '#e3c08a'); }
    if (f === 'u') { s += `<polygon points="${F}" fill="#e6dccf" ${st} opacity=".55"/>` + shp([[-12, 5.6], [-9, 5.6], [-9, 24], FP(2, .3), FP(0, .3), [-12, 23.9]], '#f7ece0') + shp([[9, 24], FP(18.2, 12.9), FP(20.95, 13.2), FP(20.95, 28.2), FP(13.9, 31.4), [11.5, 6.3], [9, 6.3]], '#f7ece0') + shp(hallP, '#dfe7de') + shp([[-9, 10], [9, 10], [9, 24], [-9, 24]], '#7fb1a1') + shp(r4(17, 20.95, 19.2, 28.2), '#d8e3e6') + shp(r4(13.9, 17, 25.9, 31.4), '#e3c08a'); }
    if (f === 'b') { s += `<polygon points="${F}" fill="#d7cabb" ${st} opacity=".45"/>` + shp([[9, 6.3], [11.5, 6.3], FP(13.9, 28.8), FP(13.9, 25.9), FP(17, 25.9), FP(17, 20.5), [9, 15.2]], '#f7ece0') + shp([[-5, 7], [9, 7], [9, 8.8], [-5, 8.8]], '#f7ece0') + shp([[5.4, 0], [9, 0], [9, 7], [5.4, 7]], '#e9c9a7') + shp([[.9, 0], [5.4, 0], [5.4, 7], [.9, 7]], '#e3b25f') + shp([[-9, 0], [.9, 0], [.9, 7], [-9, 7]], '#b9c9dd') + shp([[-4.85, 8.8], [6, 8.8], [6, 14.9], [-4.85, 14.9]], '#e9c9a7') + shp([[-12, 5.6], [-9, 5.6], [-9, 7], [-5, 7], [-5, 12], [-12, 12]], '#c7bfe0') + shp(r4(13.9, 17, 25.9, 31.4), '#e3c08a'); }
    return s;
  }
  const VB = { g: '-34 -26 72 102', u: '-20 -6 46 46', b: '-20 -6 46 30' }; let tab = 'g', mapFrom;
  const floorOf = () => P.y > 2.4 ? 'u' : P.y < -1.4 && inside(P.x, P.z) ? 'b' : 'g', dot = r => `<g transform="translate(${P.x.toFixed(2)} ${P.z.toFixed(2)}) rotate(${(P.h / D).toFixed(0)})"><path d="M0 ${-r * 2.1}L${r * 1.15} ${r * .3}L${-r * 1.15} ${r * .3}Z" fill="#c03d1f"/><circle r="${r}" fill="#c03d1f" stroke="#fff" stroke-width="${r * .35}"/></g>`;
  let miniKey = ''; function mini() { const f = floorOf(), sv = $('mini').firstElementChild; if (f !== miniKey) { miniKey = f; sv.innerHTML = `<g id="mm">${planSVG(f, true)}</g><g id="md"></g>`; $('mini').lastElementChild.textContent = `Map · ${FLOORS[f]}`; } sv.setAttribute('viewBox', `${(P.x - 19).toFixed(2)} ${(P.z - 19).toFixed(2)} 38 38`); sv.querySelector('#md').innerHTML = dot(1.5); }
  function drawTab() {
    [...$('tabs').children].forEach(b => b.setAttribute('aria-selected', b.dataset.f === tab)); const sv = $('plan'), L = PLACES.filter(p => p.f === tab); sv.setAttribute('viewBox', VB[tab]); const fs = tab === 'g' ? 2.7 : 1.35, r = fs * .8;
    sv.innerHTML = planSVG(tab, true) + (floorOf() === tab ? dot(fs * .55) : '') + L.map((p, i) => `<g class="pin" data-i="${PLACES.indexOf(p)}"><circle cx="${p.x}" cy="${p.z}" r="${fs * 1.5}" fill="transparent"/><circle cx="${p.x}" cy="${p.z}" r="${r}" fill="#b8674c" stroke="#fff" stroke-width="${fs * .13}"/><text x="${p.x}" y="${p.z + fs * .36}" font-size="${fs}" font-weight="600" text-anchor="middle" fill="#fff" font-family="Figtree,sans-serif">${i + 1}</text></g>`).join(''); $('list').innerHTML = L.map((p, i) => `<button data-i="${PLACES.indexOf(p)}">${i + 1}. ${p.n}</button>`).join('');
  }
  const openMap = () => { mapFrom = document.activeElement; tab = floorOf(); drawTab(); $('map').hidden = false; $('mx').focus(); keys.clear(); }, closeMap = () => { if ($('map').hidden) return; $('map').hidden = true; mapFrom && mapFrom.focus && mapFrom.focus(); };
  $('tabs').innerHTML = Object.entries(FLOORS).map(([k, v]) => `<button role="tab" data-f="${k}">${v}</button>`).join(''); $('tabs').onclick = e => { const b = e.target.closest('button'); if (b) { tab = b.dataset.f; drawTab(); } }; $('mini').onclick = openMap; $('mx').onclick = closeMap; $('map').onclick = e => { if (e.target.id === 'map') closeMap(); const b = e.target.closest('[data-i]'); if (b) { closeMap(); jump(PLACES[+b.dataset.i]); } };
  function put(p) { P.x = p.x; P.z = p.z; P.h = look.yaw = p.h; P.v = 0; P.y = p.y === null ? gy(p.x, p.z) : p.y; look.pitch = -.05; camT = 0; where(true); }
  // each place has its own link, such as #gmsa-office
  const slug = p => p.n.toLowerCase().replace(/'/g, '').replace(/[^a-z]+/g, '-'), linked = () => PLACES.find(p => '#' + slug(p) === location.hash); let here = null;
  addEventListener('hashchange', () => { const p = linked(); if (p && playing && p !== here) jump(p); });
  const shareB = $('share'); if (window.KIC_SITE) { shareB.hidden = false; shareB.onclick = async () => { const url = location.href.split('#')[0] + (here ? '#' + slug(here) : ''), d = { title: 'KNUST Islamic Centre tour', text: here ? `${here.n}, KNUST Islamic Centre` : 'Walk through the KNUST Islamic Centre', url }; try { if (navigator.share) await navigator.share(d); else { await navigator.clipboard.writeText(url); shareB.textContent = 'Link copied'; setTimeout(() => shareB.textContent = 'Share', 2000); } } catch { } }; }
  function jump(p) { here = p; if (location.hash !== '#' + slug(p)) location.hash = slug(p); $('fade').style.opacity = 1; hideHint(); setTimeout(() => { put(p); $('fade').style.opacity = 0; }, still ? 0 : 230); }
  let wk = ''; function where(force) { const f = floorOf(); let b = null, bd = 1e9; const inn = inside(P.x, P.z); for (const p of PLACES) { if (p.f !== f && !(p.y === null && f === 'g')) continue; const d = Math.hypot(p.x - P.x, p.z - P.z) + ((p.y === null) === inn ? 14 : 0); if (d < bd) { bd = d; b = p; } } let n = b ? b.n : ''; if (f === 'g' && inn && Math.abs(P.x) < 9 && P.z < 19.5 && P.z > 6.5) n = "Brothers' prayer area"; if (f === 'u' && Math.abs(P.x) < 9 && P.z > 13) n = "Sisters' prayer area"; if (f === 'b' && inn) { const r = P.x > 9 ? 'Basement lobby' : P.z > 7 && P.z < 8.8 && P.x > -5 ? 'Basement corridor' : P.z < 7 && P.x > 5.4 ? "Imam's office" : P.z < 7 && P.x > .9 ? 'GMSA office' : P.z < 7 && P.x > -9 ? 'Library' : P.x > -5 ? "Muslicom's office" : 'Conference room'; n = r; } const k = n + f + inn; if (k !== wk || force) { wk = k; $('place').innerHTML = `<b>${n}</b><span>${inn || f !== 'g' ? FLOORS[f] + (f === 'b' ? '' : ' floor') : 'Outside'}</span>`; } }

  // ---------- characters ----------
  function dress() { if (me) S.remove(me.group); me = People.make(meKind, meCol); S.add(me.group); }
  function portraits() { const sc = new T.Scene(), c = new T.PerspectiveCamera(24, 360 / 330, .1, 20), H = new T.HemisphereLight('#fff', '#b9a48c', 2.3), L = new T.DirectionalLight('#fff1dc', 2.6); L.position.set(1.6, 3, 3); sc.add(H, L); const old = R.getPixelRatio(); for (const [id, k] of [['wm', 'm'], ['wf', 'f']]) { const col = k === meKind ? meCol : People.COLOURS[k][0][1], p = People.make(k, col); p.shadow.visible = p.cast.visible = false; p.group.rotation.y = k === 'm' ? .3 : -.3; sc.add(p.group); c.position.set(0, 1.42, 2.35); c.lookAt(0, 1.33, 0); const rt = new T.WebGLRenderTarget(720, 660, { samples: 4, colorSpace: T.SRGBColorSpace }); R.setRenderTarget(rt); R.setClearColor(0, 0); R.clear(); R.render(sc, c); const b = new Uint8Array(720 * 660 * 4); R.readRenderTargetPixels(rt, 0, 0, 720, 660, b); R.setRenderTarget(null); rt.dispose(); sc.remove(p.group); const cv = $(id).firstElementChild; cv.width = 720; cv.height = 660; const x = cv.getContext('2d'), im = x.createImageData(720, 660); for (let y = 0; y < 660; y++)for (let i = 0; i < 720; i++) { const a = ((659 - y) * 720 + i) * 4, o = (y * 720 + i) * 4; for (let q = 0; q < 3; q++) { const v = b[a + q] / 255 * 1.02; im.data[o + q] = 255 * (v <= .0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - .055); } im.data[o + 3] = b[a + 3]; } x.putImageData(im, 0, 0); } }
  function pick() { $('wm').setAttribute('aria-pressed', meKind === 'm'); $('wf').setAttribute('aria-pressed', meKind === 'f'); $('sw').innerHTML = '<span>Clothing</span>' + People.COLOURS[meKind].map(([n, c]) => `<button data-c="${c}" aria-label="${n}" aria-pressed="${c === meCol}"><i style="background:${c}"></i></button>`).join(''); portraits(); if (ready) dress(); }
  const kind = k => { if (meKind !== k) { meKind = k; meCol = People.COLOURS[k][0][1]; } pick(); }; $('wm').onclick = () => kind('m'); $('wf').onclick = () => kind('f'); $('sw').onclick = e => { const b = e.target.closest('button'); if (b) { meCol = b.dataset.c; pick(); } };
  go.onclick = () => { if (!ready) return; const firstTime = !playing; playing = true; $('start').hidden = true; $('hud').hidden = false; if (firstTime) { here = linked() || PLACES[0]; put(here); } canvas.focus({ preventScroll: true }); setTimeout(hideHint, 9000); }; $('chg').onclick = () => { $('start').hidden = false; $('hud').hidden = true; go.textContent = 'Continue'; keys.clear(); };

  // ---------- frame loop ----------
  const CP = new T.Vector3(), AT = new T.Vector3(); let camT = 0, bd = 4, last = 0, slow = 0, frames = 0, orbit = 0;
  function step(dt) {
    let mx = joy.x, my = joy.y; if (keys.has('w') || keys.has('arrowup')) my -= 1; if (keys.has('s') || keys.has('arrowdown')) my += 1; if (keys.has('a') || keys.has('arrowleft')) mx -= 1; if (keys.has('d') || keys.has('arrowright')) mx += 1; let l = Math.hypot(mx, my); if (l > 1) { mx /= l; my /= l; l = 1; }
    const tgt = l > .08 ? l * (keys.has('shift') ? 4.6 : 2.5) : 0; P.v += (tgt - P.v) * Math.min(1, dt * 9); if (tgt) { const a = look.yaw + Math.atan2(mx, -my); let d = a - P.h; d = Math.atan2(Math.sin(d), Math.cos(d)); P.h += d * Math.min(1, dt * 10); P.dir = a; }
    if (P.v > .02) { const n = Math.max(1, Math.ceil(P.v * dt / .1)), q = P.v * dt / n, ox = P.x, oz = P.z; for (let i = 0; i < n; i++) { const p = { x: P.x + Math.sin(P.dir ?? P.h) * q, z: P.z - Math.cos(P.dir ?? P.h) * q }; push(p, P.y); const f = floorAt(p.x, p.z, P.y); if (f < -50 || f < P.y - .9) continue; P.x = p.x; P.z = p.z; P.ty = f; } const sp = Math.hypot(P.x - ox, P.z - oz) / dt; P.sp = sp; } else { P.sp = 0; const f = floorAt(P.x, P.z, P.y); if (f > -50) P.ty = f; }
    if (P.ty !== undefined) P.y += (P.ty - P.y) * Math.min(1, dt * 14); const onCarpet = inside(P.x, P.z) && Math.abs(P.x) < 8.8 && ((P.y > -1 && P.y < 1 && P.z < 19.3) || (P.y > 3 && P.z > 10)); me.setShoes(!onCarpet); me.step(dt, P.sp || 0); me.group.position.set(P.x, P.y, P.z); me.group.rotation.y = Math.PI - P.h; me.group.visible = !first && bd > .55;
  }
  function camera(dt) {
    const eh = meKind === 'm' ? 1.62 : 1.54, cp = Math.cos(look.pitch), fx = Math.sin(look.yaw) * cp, fz = -Math.cos(look.yaw) * cp, fy = Math.sin(look.pitch); if (first) { cam.position.set(P.x, P.y + eh, P.z); bd = .3; } else { const side = .34, o = { x: P.x + Math.cos(look.yaw) * 0, y: P.y + eh + .06, z: P.z }; const d = boom(o, -fx, -fy, -fz, look.dist); bd = d < bd ? d : bd + (d - bd) * Math.min(1, dt * 4); if (!camT) bd = d; const sh = side * Math.min(1, bd / 4); cam.position.set(o.x - fx * bd + Math.cos(look.yaw) * sh * 0, o.y - fy * bd, o.z - fz * bd); } camT = 1; AT.set(cam.position.x + fx, cam.position.y + fy, cam.position.z + fz); cam.lookAt(AT);
  }
  function draw(dt) { tick.value += dt; if (playing) { step(dt); camera(dt); mini(); where(); } else { orbit += dt * .05; const a = -.52 + Math.sin(orbit) * .28, r = 29, wide = innerWidth > innerHeight; const c = FP(10.5, 4); cam.position.set(c[0] + Math.sin(a) * r, 2.6, c[1] + Math.cos(a) * r); const sh = wide ? -8 : 0; AT.set(c[0] + Math.cos(a) * sh, wide ? 4.5 : -6.5, c[1] - Math.sin(a) * sh); cam.lookAt(AT); me.group.visible = false; } applyLight(dt); S.userData.grass.material.uniforms.c0.value.set(cam.position.x + Math.sin(look.yaw) * 5, cam.position.z - Math.cos(look.yaw) * 5); S.userData.grass.visible = !(inside(P.x, P.z) && P.y < -1.4); R.render(S, cam); }
  function loop(t) { requestAnimationFrame(loop); const dt = Math.min(.05, (t - last) / 1000 || .016), raw = t - last; last = t; if (document.hidden) return; draw(dt); if (++frames > 40) { slow = slow * .95 + raw * .05; if (slow > 34 && pr > .8 && frames % 45 === 0) { pr = Math.max(.8, pr * .85); size(); slow = 24; } } }
  window.__tour = { scene: S, P, look, put, PLACES, draw, step, cam, R, floorAt, push, set first(v) { first = v; }, set kind(v) { kind(v); }, play() { go.onclick(); }, keys, openMap, drawTab: f => { tab = f; drawTab(); }, inside, gy };
  pick(); load().then(() => { ready = true; dress(); go.disabled = false; go.textContent = 'Enter the tour'; window.__ready = true; if (!window.__noloop) requestAnimationFrame(loop); else draw(.016); }).catch(e => { console.error(e); go.textContent = 'Could not load. Check your connection and reload.'; });
}
