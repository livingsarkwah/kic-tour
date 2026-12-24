// Two walking characters, built from lofted cross-sections. makePerson(kind, colour) -> {group, step(dt, speed), shoes(bool)}
window.People = (() => {
  const T = THREE;
  const COLOURS = {
    m: [['White', '#ece8de'], ['Sand', '#c9b08a'], ['Slate', '#5d6b78']],
    f: [['Plum', '#5a3347'], ['Forest', '#2f4d40'], ['Navy', '#2b3a58']]
  };
  const HIJAB = { '#5a3347': '#d9b7a6', '#2f4d40': '#e4d9bf', '#2b3a58': '#b9c6d3' };
  // rings: [y, rx, rz, cx, cz, power] ; power < 1 squares the section
  function loft(rings, mat, seg = 28, folds) {
    const pos = [], uv = [], idx = [], n = rings.length;
    for (let j = 0; j < n; j++) {
      const [y, rx, rz, cx = 0, cz = 0, p = 1] = rings[j];
      for (let i = 0; i <= seg; i++) {
        const a = i / seg * Math.PI * 2, s = Math.sin(a), c = Math.cos(a);
        const f = folds ? 1 + folds(a, j / (n - 1)) : 1;
        pos.push(cx + rx * f * Math.sign(s) * Math.abs(s) ** p, y, cz + rz * f * Math.sign(c) * Math.abs(c) ** p); uv.push(i / seg * 4, y * 3);
      }
    }
    for (let j = 0; j < n - 1; j++) for (let i = 0; i < seg; i++) { const a = j * (seg + 1) + i, b = a + 1, c = a + seg + 1, d = c + 1; idx.push(a, b, d, a, d, c); }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
    const N = g.attributes.normal; // weld seam normals
    for (let j = 0; j < n; j++) { const a = j * (seg + 1), b = a + seg; const x = N.getX(a) + N.getX(b), y = N.getY(a) + N.getY(b), z = N.getZ(a) + N.getZ(b), l = Math.hypot(x, y, z) || 1; N.setXYZ(a, x / l, y / l, z / l); N.setXYZ(b, x / l, y / l, z / l); }
    const m = new T.Mesh(g, mat); return m;
  }
  let weave;
  function weaveTex() {
    if (weave) return weave; const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), d = x.createImageData(128, 128);
    for (let i = 0; i < 128 * 128; i++) { const u = i % 128, v = i >> 7, k = 128 + 26 * Math.sin(u * 1.57) * Math.sin(v * 1.57) + (Math.random() - .5) * 46; d.data.set([k, k, k, 255], i * 4); }
    x.putImageData(d, 0, 0); weave = new T.CanvasTexture(c); weave.wrapS = weave.wrapT = T.RepeatWrapping; weave.repeat.set(3, 3); return weave;
  }
  const cloth = (col, r = .86) => new T.MeshStandardMaterial({ color: col, roughness: r, bumpMap: weaveTex(), bumpScale: .6, side: T.DoubleSide });
  const skinM = c => new T.MeshStandardMaterial({ color: c, roughness: .58 });
  const ball = (r, m, x, y, z, sx = 1, sy = 1, sz = 1, d = 14) => { const o = new T.Mesh(new T.SphereGeometry(r, d, d), m); o.position.set(x, y, z); o.scale.set(sx, sy, sz); return o; };
  function head(skin, kind) {
    const g = new T.Group(), dark = new T.MeshStandardMaterial({ color: '#17100d', roughness: .8 }), S = kind === 'm' ? 1 : .94;
    const h = loft([[1.50, .052, .055, 0, -.008], [1.545, .055, .06, 0, -.002], [1.562, .048, .066, 0, .02], [1.575, .056, .082, 0, .018], [1.60, .067, .094, 0, .010], [1.635, .074, .099, 0, .004], [1.67, .078, .101, 0, 0], [1.71, .080, .101, 0, -.004], [1.745, .076, .096, 0, -.008], [1.775, .062, .078, 0, -.010], [1.795, .036, .046, 0, -.012], [1.802, .002, .002, 0, -.012]], skin, 30); g.add(h);
    g.add(ball(.017, skin, 0, 1.652, .104, .82, 1.0, .9), ball(.012, skin, 0, 1.675, .099, .7, 2.0, .8), ball(.010, skin, .012, 1.647, .101, .9, .8, .9), ball(.010, skin, -.012, 1.647, .101, .9, .8, .9));
    for (const s of [-1, 1]) {
      g.add(ball(.0125, new T.MeshStandardMaterial({ color: '#efe9e2', roughness: .35 }), s * .031, 1.689, .0855, 1.25, .72, .7), ball(.0066, new T.MeshStandardMaterial({ color: '#1c110b', roughness: .2 }), s * .031, 1.689, .0928, 1, 1, .6));
      const br = ball(.017, dark, s * .032, 1.708, .091, 1.25, .2, .5); br.rotation.z = -s * .1; g.add(br);
      const lid = ball(.0135, skin, s * .031, 1.6945, .0855, 1.25, .5, .74); g.add(lid);
      if (kind === 'm') g.add(ball(.019, skin, s * .081, 1.672, -.004, .35, 1.25, .85));
    }
    const lip = new T.MeshStandardMaterial({ color: kind === 'm' ? '#6d3f33' : '#8c4a42', roughness: .5 }); g.add(ball(.0165, lip, 0, 1.6225, .0965, 1.15, .28, .5), ball(.0155, lip, 0, 1.6155, .0955, 1.0, .33, .5));
    if (kind === 'm') { // short beard and kufi
      const bm = new T.MeshStandardMaterial({ color: '#1d1410', roughness: 1 });
      const b = loft([[1.553, .03, .04, 0, .034], [1.566, .054, .078, 0, .022], [1.59, .0675, .0955, 0, .0125], [1.612, .0725, .0985, 0, .0065], [1.64, .0765, .099, 0, .0025]], bm, 40); const P = b.geometry.attributes.position, I = [], ix = b.geometry.index.array;
      for (let i = 0; i < ix.length; i += 3) { let z = 0, y = 0, x = 0; for (let k = 0; k < 3; k++) { z += P.getZ(ix[i + k]) / 3; y += P.getY(ix[i + k]) / 3; x += Math.abs(P.getX(ix[i + k])) / 3; } if (z > .012 && (y < 1.606 || x > .048) && !(y > 1.625 && x < .062)) I.push(ix[i], ix[i + 1], ix[i + 2]); } b.geometry.setIndex(I); g.add(b, ball(.02, bm, 0, 1.635, .097, 1.25, .22, .5));
      g.add(loft([[1.712, .0835, .105, 0, -.005], [1.75, .0845, .106, 0, -.008], [1.795, .082, .102, 0, -.010], [1.812, .07, .088, 0, -.011], [1.817, .002, .002, 0, -.011]], new T.MeshStandardMaterial({ color: '#f1ece0', roughness: .9, bumpMap: weaveTex(), bumpScale: 1.4 }), 30));
      g.add(loft([[1.716, .0850, .1065, 0, -.005], [1.728, .0852, .1068, 0, -.006]], new T.MeshStandardMaterial({ color: '#b08a45', roughness: .6 }), 30));
      const hr = loft([[1.632, .0745, .0995, 0, .002], [1.655, .0785, .1025, 0, -.001], [1.69, .0815, .1035, 0, -.003], [1.722, .0825, .1035, 0, -.005]], bm, 48), hp = hr.geometry.attributes.position, hi = hr.geometry.index.array, HI = []; for (let i = 0; i < hi.length; i += 3) { let z = 0, y = 0; for (let k = 0; k < 3; k++) { z += hp.getZ(hi[i + k]) / 3; y += hp.getY(hi[i + k]) / 3; } if (z < .012 && (z < -.028 || y > 1.695)) HI.push(hi[i], hi[i + 1], hi[i + 2]); } hr.geometry.setIndex(HI); g.add(hr);
    }
    g.scale.setScalar(S); g.position.y = 1.56 * (1 - S); return g;
  }
  function make(kind, colour) {
    const g = new T.Group(), body = new T.Group(); g.add(body); const F = kind === 'f';
    const skin = skinM(F ? '#8a5740' : '#7a4c36'), robe = cloth(colour, F ? .9 : .82), U = { ph: { value: 0 }, am: { value: 0 } };
    robe.onBeforeCompile = s => { s.uniforms.ph = U.ph; s.uniforms.am = U.am; s.vertexShader = 'uniform float ph,am;\n' + s.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
      float lo=smoothstep(.98,.08,position.y);float sd=clamp(position.x*7.,-1.,1.);transformed.z+=lo*lo*am*(sin(ph)*sd*.135+ .02*cos(ph*2.));transformed.x+=lo*lo*am*.014*sin(ph+position.y*5.);`); };
    const fold = k => (a, t) => { const l = Math.max(0, .62 - t) / .62; return l * l * k * (Math.sin(a * 9 + 1.2) * .6 + Math.sin(a * 5 - .7) * .5 + Math.sin(a * 14) * .22); };
    if (F) body.add(loft([[.035, .285, .27, 0, -.01], [.06, .28, .265, 0, -.01], [.3, .245, .225], [.6, .215, .185], [.86, .195, .158], [1.02, .172, .132], [1.18, .176, .134], [1.32, .186, .126], [1.42, .176, .105, 0, -.008], [1.47, .11, .08, 0, -.012], [1.5, .06, .06, 0, -.012]], robe, 44, fold(.13)));
    else body.add(loft([[.075, .205, .19, 0, 0], [.095, .204, .189], [.35, .196, .172], [.65, .19, .158], [.88, .188, .148], [1.02, .178, .134], [1.18, .195, .137], [1.33, .213, .130], [1.43, .200, .108, 0, -.008], [1.475, .125, .085, 0, -.012], [1.505, .064, .066, 0, -.010], [1.53, .062, .064, 0, -.008]], robe, 44, fold(.075)));
    const trim = new T.MeshStandardMaterial({ color: F ? '#c9a45c' : '#d9d2c2', roughness: .6 });
    if (!F) { const pl = new T.Mesh(new T.PlaneGeometry(.042, .27, 1, 6), new T.MeshStandardMaterial({ color: new T.Color(colour).multiplyScalar(.93), roughness: .8 })); { const P = pl.geometry.attributes.position; for (let i = 0; i < P.count; i++) P.setZ(i, .008 * Math.sin((P.getY(i) + .135) / .27 * 3)); } pl.position.set(0, 1.35, .124); pl.rotation.x = -.13; body.add(pl); for (let i = 0; i < 4; i++) body.add(ball(.0062, trim, 0, 1.25 + i * .062, .1405 - i * .0075, 1, 1, .5, 8)); }
    // arms: shoulder pivots
    const arms = [-1, 1].map(s => {
      const p = new T.Group(); p.position.set(s * (F ? .160 : .2), 1.40, -.008); const w = F ? 1.22 : 1;
      const sl = loft([[-.585, .043 * w, .046 * w, s * .035, .052], [-.57, .044 * w, .047 * w, s * .035, .05], [-.42, .046 * w, .05 * w, s * .034, .026], [-.27, .050, .054, s * .028, .004], [-.12, .056, .062, s * .014, 0], [-.02, .060, .068, 0, 0], [.028, .046, .05, -s * .014, 0], [.045, .004, .004, -s * .02, 0]], robe.clone(), 18); sl.material.onBeforeCompile = () => { }; p.add(sl);
      if (F) p.add(loft([[-.588, .0545, .058, s * .035, .052], [-.558, .0555, .059, s * .035, .049]], trim, 18));
      const hnd = new T.Group(); hnd.position.set(s * .035, -.62, .062); hnd.add(ball(.031, skin, 0, -.012, 0, .62, 1.35, 1.05)); for (let i = 0; i < 4; i++) { const f = new T.Mesh(new T.CapsuleGeometry(.0083, .05, 4, 8), skin); f.position.set(0, -.073 + (i === 3 ? .008 : i === 0 ? .004 : 0), .022 - i * .0152); f.rotation.x = .16; hnd.add(f); } const th = new T.Mesh(new T.CapsuleGeometry(.0092, .034, 4, 8), skin); th.position.set(-s * .012, -.03, .036); th.rotation.x = -.6; hnd.add(th); p.add(hnd); p.rotation.z = s * .055; body.add(p); return p;
    });
    // legs: only the shins and feet show under the hem
    const shoe = new T.MeshStandardMaterial({ color: F ? '#2a2020' : '#4a2f1f', roughness: .55 }), sock = new T.MeshStandardMaterial({ color: F ? '#2b2527' : '#7a4c36', roughness: .75 }), shoes = [];
    const legs = [-1, 1].map(s => { const p = new T.Group(); p.position.set(s * .085, .88, 0); const under = new T.MeshStandardMaterial({ color: F ? '#221d20' : '#e3ded2', roughness: .9 }); p.add(loft([[-.815, .044, .05, 0, -.004], [-.77, .045, .05], [-.70, .042, .044]], under, 14)); const ft = new T.Group(); ft.position.set(0, -.845, .035); ft.add(ball(.05, sock, 0, .0, 0, .82, .62, 2.1)); const so = ball(.054, shoe, 0, -.012, .002, .9, .42, 2.15); ft.add(so); shoes.push(so); if (!F) { const st = new T.Mesh(new T.TorusGeometry(.041, .009, 6, 16, Math.PI), shoe); st.position.set(0, -.004, .03); st.scale.set(1.02, .85, 2.2); ft.add(st); shoes.push(st); } p.add(ft); g.add(p); return p; });
    const hd = head(skin, kind); body.add(hd);
    if (F) { // hijab: hood with a face opening, plus a drape over the shoulders
      const hm = cloth(HIJAB[colour] || '#d9c7b4', .92);
      const hood = loft([[1.505, .112, .112, 0, -.004], [1.54, .094, .104, 0, 0], [1.575, .087, .106, 0, -.002], [1.62, .089, .110, 0, -.007], [1.67, .092, .1135, 0, -.012], [1.72, .092, .1135, 0, -.016], [1.755, .084, .103, 0, -.018], [1.782, .064, .080, 0, -.019], [1.797, .034, .044, 0, -.019], [1.802, .002, .002, 0, -.019]], hm, 48);
      const P = hood.geometry.attributes.position, ix = hood.geometry.index.array, I = []; for (let i = 0; i < ix.length; i += 3) { let x = 0, y = 0, z = 0; for (let k = 0; k < 3; k++) { x += P.getX(ix[i + k]) / 3; y += P.getY(ix[i + k]) / 3; z += P.getZ(ix[i + k]) / 3; } if (!(z > .02 && (x / .064) ** 2 + ((y - 1.652) / .078) ** 2 < 1)) I.push(ix[i], ix[i + 1], ix[i + 2]); } hood.geometry.setIndex(I); body.add(hood);
      body.add(loft([[1.10, .246, .172, .008, .004], [1.13, .250, .174, .006, .004], [1.24, .256, .172, .003, .002], [1.34, .250, .160, 0, 0], [1.405, .218, .142, 0, -.002], [1.452, .166, .122, 0, -.004], [1.49, .121, .113, 0, -.004], [1.53, .098, .106, 0, -.002]], hm, 48, (a, t) => (1 - t) * .05 * (Math.sin(a * 7) * .6 + Math.sin(a * 11 + 1) * .4)));
      const roll = new T.Mesh(new T.TorusGeometry(.066, .0095, 10, 40), hm); roll.scale.set(1, 1.2, 1); roll.position.set(0, 1.652, .071); roll.rotation.x = -.12; body.add(roll);
    }
    const sh = new T.Mesh(new T.PlaneGeometry(1.25, 1.25), new T.MeshBasicMaterial({ transparent: true, depthWrite: false, map: blob(), polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4, toneMapped: false })); sh.rotation.x = -Math.PI / 2; sh.position.y = .02; g.add(sh);
    const cast = new T.Mesh(new T.PlaneGeometry(1, 1).translate(0, .5, 0), new T.MeshBasicMaterial({ transparent: true, depthWrite: false, map: castTex(), polygonOffset: true, polygonOffsetFactor: -5, polygonOffsetUnits: -5, toneMapped: false })); cast.rotation.order = 'YXZ'; cast.scale.set(.95, 2.35, 1); cast.position.y = .022; g.add(cast);
    let ph = 0, am = 0, idle = 0;
    return {
      group: g, body, shadow: sh, cast, setShoes: v => shoes.forEach(s => s.visible = v),
      step(dt, sp) { const w = Math.min(1, sp / 1.7); am += (w - am) * Math.min(1, dt * 9); ph += dt * (2.9 + sp * 2.35); idle += dt; U.ph.value = ph; U.am.value = am; const s = Math.sin(ph); legs[0].rotation.x = -s * .2 * am; legs[1].rotation.x = s * .2 * am; arms[0].rotation.x = s * .42 * am + .02 * Math.sin(idle * 1.4); arms[1].rotation.x = -s * .42 * am + .02 * Math.sin(idle * 1.4); body.position.y = Math.abs(Math.cos(ph)) * .022 * am + Math.sin(idle * 1.7) * .0022; body.rotation.y = s * .045 * am; body.rotation.z = Math.cos(ph) * .012 * am; hd.rotation.y = -s * .03 * am; body.rotation.x = .025 * am; }
    };
  }
  let ct; function castTex() { if (ct) return ct; const c = document.createElement('canvas'); c.width = 128; c.height = 256; const x = c.getContext('2d'); x.filter = 'blur(4px)'; x.fillStyle = 'rgba(8,10,16,.9)'; x.beginPath(); x.moveTo(42, 250); x.lineTo(86, 250); x.quadraticCurveTo(84, 150, 92, 100); x.quadraticCurveTo(96, 62, 76, 50); x.lineTo(52, 50); x.quadraticCurveTo(32, 62, 36, 100); x.quadraticCurveTo(44, 150, 42, 250); x.fill(); x.beginPath(); x.ellipse(64, 30, 15, 22, 0, 0, 7); x.fill(); x.filter = 'none'; x.globalCompositeOperation = 'destination-in'; const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, 'rgba(0,0,0,.45)'); g.addColorStop(1, 'rgba(0,0,0,1)'); x.fillStyle = g; x.fillRect(0, 0, 128, 256); return ct = new T.CanvasTexture(c); }
  let bl; function blob() { if (bl) return bl; const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), r = x.createRadialGradient(64, 64, 6, 64, 64, 62); r.addColorStop(0, 'rgba(0,0,0,.62)'); r.addColorStop(.35, 'rgba(0,0,0,.38)'); r.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = r; x.fillRect(0, 0, 128, 128); return bl = new T.CanvasTexture(c); }
  return { make, COLOURS };
})();
