// Three.js engine for the T10 test: same rooms, figures, lights and camera as the Blender scene.
// Every picture is the average of S quick pictures: lamp, lens and shutter are moved a little each time (soft shadows, soft background, motion blur),
// and light that bounces off floor and walls comes from small lamps placed where the real lamps hit (computed here, not in Blender).
import * as THREE from "three";
const DS = 6, VS = 2, FAR = 200, C = THREE.ShaderChunk;
const rep = (k, a, b) => { if (!C[k].includes(a)) throw new Error("chunk " + k + ": " + a); C[k] = C[k].replace(a, b); };
rep("lights_pars_begin", "return smoothstep( coneCosine, penumbraCosine, angleCosine );", "return max( 0.0, angleCosine ) * smoothstep( coneCosine, penumbraCosine, angleCosine );");
rep("lights_fragment_begin", "spotLight = spotLights[ i ];", "spotLight = spotLights[ i ]; gSpec = UNROLLED_LOOP_INDEX < " + DS + " ? 1.0 : 0.0;");
rep("lights_fragment_begin", "getSpotLightInfo( spotLight, geometryPosition, directLight );", "getSpotLightInfo( spotLight, geometryPosition, directLight ); gWide = ( spotLight.decay - 2.0 ) / max( .3, distance( spotLight.position, geometryPosition ) ); if ( gSpec < .5 ) { vec3 q_ = spotLight.position - geometryPosition; float d_ = dot( q_, q_ ); directLight.color *= min( 1.0, d_ / 1.4 ); }");
rep("lights_physical_pars_fragment", "reflectedLight.directSpecular += irradiance * specularBRDF", "reflectedLight.directSpecular += gSpec * irradiance * specularBRDF");
C.common = "\nfloat gSpec = 1.0, gWide = 0.0;\n" + C.common;
// desk tops: the room is drawn once more from under the desk; roughness spreads the picture more the farther the mirrored thing is
// a big lamp is made of S small patches: a shiny thing shows them as dots unless each highlight is as wide as its patch (patch size travels in decay - 2)
rep("lights_pars_begin", "getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay )", "getDistanceAttenuation( lightDistance, spotLight.distance, 2.0 )");
{ const k = "lights_physical_pars_fragment", i = C[k].indexOf("vec3 BRDF_GGX( const"), a = "float alpha = pow2( roughness );"; const j = C[k].indexOf(a, i); if (i < 0 || j < 0) throw new Error("BRDF_GGX"); C[k] = C[k].slice(0, j) + "float alpha = min( 1.0, pow2( roughness ) + gWide );" + C[k].slice(j + a.length); }
const MU = { tMir: { value: null }, tMirD: { value: null }, mOn: { value: 0 }, mH: { value: 1.02 }, mRes: { value: new THREE.Vector2() }, mJ: { value: new THREE.Vector2() }, mF: { value: 1 } };
const MIRF = `uniform sampler2D tMir, tMirD; uniform float mOn, mH, mF; uniform vec2 mRes, mJ; float lz(float d) { return .02 * 200. / (200. - d * (200. - .02)); }
vec3 cermin(vec3 r0, float rough) { if (mOn < .5 || abs(vWP.z - mH) > .004) return r0; vec3 gn = normalize(cross(dFdx(vWP), dFdy(vWP))); if (abs(gn.z) < .95) return r0;
  vec2 q = gl_FragCoord.xy / mRes; float z0 = 1. / gl_FragCoord.w, z1 = lz(texture2D(tMirD, vec2(1. - q.x, q.y)).r), L = max(0., z1 - z0), al = mix(rough, .3, .6); al *= al; vec2 o = 2. * al * mJ * L / max(z1, .1) * mF * vec2(mRes.y / mRes.x, 1.); q = clamp(q + o, .002, .998); return min(texture2D(tMir, vec2(1. - q.x, q.y)).rgb, vec3(4.)); }
`;
const ENVV = `varying vec3 vWP;`, ENVF = `varying vec3 vWP; uniform vec3 eMin, eMax, ePos; uniform float eDif, eSpec;`;
function env(sh, U, mir) {
  if (mir) Object.assign(sh.uniforms, MU);
  Object.assign(sh.uniforms, U);
  sh.vertexShader = ENVV + "\n" + sh.vertexShader.replace("#include <worldpos_vertex>", "#include <worldpos_vertex>\nvec4 wq_ = vec4(transformed, 1.0);\n#ifdef USE_INSTANCING\nwq_ = instanceMatrix * wq_;\n#endif\nvWP = (modelMatrix * wq_).xyz;");
  const e = C.envmap_physical_pars_fragment.replace("return PI * envMapColor.rgb * envMapIntensity;", "return PI * envMapColor.rgb * eDif;")
    .replace("return envMapColor.rgb * envMapIntensity;", "return " + (mir ? "cermin(envMapColor.rgb * eSpec, roughness)" : "envMapColor.rgb * eSpec") + ";")
    .replace("vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec", "vec3 b1 = (eMax - vWP) / reflectVec, b2 = (eMin - vWP) / reflectVec, b3 = max(b1, b2); reflectVec = normalize(vWP + reflectVec * max(.01, min(min(b3.x, b3.y), b3.z)) - ePos);\n vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec");
  sh.fragmentShader = ENVF + "\n" + (mir ? MIRF : "") + sh.fragmentShader.replace("#include <envmap_physical_pars_fragment>", e);
}
const REALF = `
varying vec3 vOP, vON; varying vec2 vEU; uniform sampler2D tD, tRH; uniform mat3 tR; uniform float tS, tBump, tRo, tSat; uniform vec3 tMul;
float h3(vec3 p) { p = fract(p * .3183099 + .1); p *= 17.; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
float vn(vec3 x) { vec3 i = floor(x), f = fract(x); f = f * f * (3. - 2. * f); return mix(mix(mix(h3(i), h3(i + vec3(1,0,0)), f.x), mix(h3(i + vec3(0,1,0)), h3(i + vec3(1,1,0)), f.x), f.y), mix(mix(h3(i + vec3(0,0,1)), h3(i + vec3(1,0,1)), f.x), mix(h3(i + vec3(0,1,1)), h3(i + vec3(1,1,1)), f.x), f.y), f.z); }
vec2 bx(vec3 p, int a, vec3 s) { return a == 0 ? vec2(s.x < 0. ? 1. - p.y : p.y, p.z) : a == 1 ? vec2(s.y > 0. ? 1. - p.x : p.x, p.z) : vec2(s.z > 0. ? 1. - p.y : p.y, p.x); }
`;
export async function mesin(canvas, W, H, url, opt = {}) {
  const S = opt.S || 32, J = await (await fetch(url("data.json"))).json(), G = new Float32Array(await (await fetch(url("geo.bin"))).arrayBuffer()), K = new Float32Array(await (await fetch(url("gerak.bin"))).arrayBuffer());
  const nf = J.nf, nl = J.lights.length, nd = J.ndyn; let o = 0; const cut = (n) => K.subarray(o, (o += n)); const cam = cut(nf * 21), dof = cut(nf * 2), le = cut(nf * nl), lp = cut(nf * J.npt * 3), dm = cut(nf * nd * 16);
  const R = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true, powerPreference: "high-performance" }); R.setPixelRatio(1); R.setSize(W, H, false); R.outputColorSpace = THREE.LinearSRGBColorSpace; R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFShadowMap; R.shadowMap.autoUpdate = false;
  const gi = R.getContext().getExtension("WEBGL_debug_renderer_info"); const gpu = gi ? R.getContext().getParameter(gi.UNMASKED_RENDERER_WEBGL) : "?"; R.getContext().getExtension("EXT_float_blend");
  const TL = new THREE.TextureLoader(), T = {}, wait = [], tex = (p, srgb, repw = true) => { const k = p + srgb; if (!T[k]) { let t; wait.push(new Promise((ok, no) => { t = TL.load(url(p), ok, undefined, () => no(new Error("texture " + p))); })); t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.wrapS = t.wrapT = repw ? THREE.RepeatWrapping : THREE.ClampToEdgeWrapping; t.anisotropy = 8; T[k] = t; } return T[k]; };
  const sc = new THREE.Scene(), RM = J.rooms, NR = RM.length, RX = RM.map((q) => q.c[0]), EU = RM.map((q) => ({ eMin: { value: new THREE.Vector3(...q.box.slice(0, 3)) }, eMax: { value: new THREE.Vector3(...q.box.slice(3)) }, ePos: { value: new THREE.Vector3(...q.c) }, eDif: { value: 0 }, eSpec: { value: 0 } }));
  const col = (c) => new THREE.Color().setRGB(c[0], c[1], c[2]), MM = {}, side = THREE.DoubleSide;
  function mat(name, r) {
    const key = name + "|" + r; if (MM[key]) return MM[key]; const m = J.mats[name]; let q;
    if (m.k === "sky") q = new THREE.MeshBasicMaterial({ map: tex(m.map, true), side, color: new THREE.Color(opt.sky ?? 1, opt.sky ?? 1, opt.sky ?? 1) });
    else if (m.k === "ink") q = new THREE.MeshBasicMaterial({ color: col([.024, .0116, .016]), side });
    else if (m.k === "contact") { q = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, vertexShader: "varying vec2 u; void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}", fragmentShader: "varying vec2 u; void main(){float g=smoothstep(0.,1.,max(0.,1.-length(u)));gl_FragColor=vec4(.012,.004,.02,g*.62);}" }); }
    else if (m.k === "card") { const t = tex(m.map, true, false); q = new THREE.MeshLambertMaterial({ map: t, color: new THREE.Color(m.lit, m.lit, m.lit), emissiveMap: t, emissive: new THREE.Color(m.emit, m.emit, m.emit), alphaTest: .5, side }); }
    else {
      q = new THREE.MeshPhysicalMaterial({ side, roughness: m.rough ?? 1, metalness: m.metal ?? 0, specularIntensity: Math.min(1, (m.spec ?? .5) * 2) });
      if (m.k === "flat") { q.color = col(m.base); if (m.glow) { q.emissive = col(m.base); q.emissiveIntensity = m.glow; } }
      if (m.k === "pic") { q.map = tex(m.map, true); if (m.alpha) q.alphaTest = .5; if (m.glow) { q.emissive.set(1, 1, 1); q.emissiveMap = q.map; q.emissiveIntensity = m.glow; } }
      if (m.k === "gltf") { q.color = col(m.col); if (m.base) q.map = tex(m.base, true); if (m.cut) q.alphaTest = .45; if (m.arm) { q.roughnessMap = tex(m.arm, false); if (m.metal) q.metalnessMap = q.roughnessMap; } if (m.nor) q.normalMap = tex(m.nor, false); }
      if (m.k === "real") { q.roughness = 1; tex(m.map, true); tex(m.rh, false); }
      
      q.userData.room = r; q.onBeforeCompile = (sh) => {
        env(sh, EU[r], m.k === "real"); if (m.k !== "real") return;
        const a = m.rot, e = new THREE.Matrix4().makeRotationFromEuler(a < 0 ? new THREE.Euler(a, a, a, "ZYX") : new THREE.Euler(0, a, 0));
        Object.assign(sh.uniforms, { tD: { value: tex(m.map, true) }, tRH: { value: tex(m.rh, false) }, tR: { value: new THREE.Matrix3().setFromMatrix4(e) }, tS: { value: m.size }, tBump: { value: Math.min(1, m.bump) * .005 * m.size }, tRo: { value: m.rough }, tSat: { value: m.sat }, tMul: { value: new THREE.Vector3(...m.mul) } });
        sh.vertexShader = "attribute vec3 op, on; varying vec3 vOP, vON; varying vec2 vEU;\n" + sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\nvOP = op; vON = on; vEU = uv;");
        sh.fragmentShader = REALF + sh.fragmentShader.replace("#include <map_fragment>", `
          vec3 p_ = tR * (vOP / tS), an = abs(vON); int ax = an.x > an.y && an.x > an.z ? 0 : an.y > an.z ? 1 : 2; vec3 px = dFdx(p_), py = dFdy(p_); vec2 uv_ = bx(p_, ax, vON), ux = bx(p_ + px, ax, vON) - uv_, uy = bx(p_ + py, ax, vON) - uv_;
          vec3 c_ = textureGrad(tD, uv_, ux, uy).rgb; c_ = mix(vec3(dot(c_, vec3(.2126, .7152, .0722))), c_, tSat) * tMul; float ns = 0., am = .5; vec3 np = vOP * .7; for (int k = 0; k < 5; k++) { ns += am * vn(np); np = np * 2. + 7.3; am *= .5; }
          diffuseColor.rgb = min(vec3(1.), c_ * mix(.72, 1.12, clamp((ns / .97 - .3) / .4, 0., 1.))); vec4 rh_ = textureGrad(tRH, uv_, ux, uy);
          { vec3 q1 = dFdx(vOP), q2 = dFdy(vOP), n0 = cross(q1, q2), r1 = cross(q2, n0), r2 = cross(n0, q1); float dt = max(1e-20, dot(q1, r1)); vec2 e1 = dFdx(vEU), e2 = dFdy(vEU);
            float gu = length(e1.x * r1 + e2.x * r2) / dt, gv = length(e1.y * r1 + e2.y * r2) / dt;
            if (gu > 1e-4 && gv > 1e-4) { float m = min(1. / gu, 1. / gv), d = min(min(vEU.x, 1. - vEU.x) / gu, min(vEU.y, 1. - vEU.y) / gv), wb = vn(vOP * 7.) * .6 + vn(vOP * 26.) * .4;
              if (m < 2.6) { float w = clamp(m * .10, .0035, .020) * (.45 + 1.1 * wb), ln = (1. - smoothstep(w * .55, w, d)) * smoothstep(.22, .5, wb); diffuseColor.rgb *= mix(1., mix(.66, 1.08, smoothstep(0., .42, d / m + .10 * (wb - .5))), .8); diffuseColor.rgb = min(vec3(1.), mix(diffuseColor.rgb, diffuseColor.rgb * 1.75 + .035, ln * .85)); }
              else diffuseColor.rgb *= mix(.42, 1., smoothstep(0., 1.0, d + .35 * (wb - .5))); } }`)
          .replace("#include <roughnessmap_fragment>", "float roughnessFactor = clamp(rh_.g + tRo, .04, 1.);")
          .replace("#include <normal_fragment_maps>", `
          { float hx = textureGrad(tRH, uv_ + ux, ux, uy).b - rh_.b, hy = textureGrad(tRH, uv_ + uy, ux, uy).b - rh_.b; vec3 sx = dFdx(-vViewPosition), sy = dFdy(-vViewPosition), r1 = cross(sy, normal), r2 = cross(normal, sx); float dt = dot(sx, r1); normal = normalize(abs(dt) * normal - tBump * sign(dt) * (hx * r1 + hy * r2)); }`);
      };
      q.customProgramCacheKey = () => m.k === "real" ? "real" : "std";
    }
    return (MM[key] = q);
  }
  const ob = J.items.map((it) => {
    const g = new THREE.BufferGeometry(), n = it.n, a = (k, i, s) => g.setAttribute(k, new THREE.BufferAttribute(G.subarray(it.off + i * n, it.off + i * n + n * s), s)); a("position", 0, 3); a("normal", 3, 3); a("uv", 6, 2); if (J.mats[it.m].k === "real") { a("op", 8, 3); a("on", 11, 3); }
    const m = it.inst ? new THREE.InstancedMesh(g, mat(it.m, it.room), it.inst) : new THREE.Mesh(g, mat(it.m, it.room)); if (it.inst) { m.instanceMatrix.array.set(G.subarray(it.ioff, it.ioff + 16 * it.inst)); m.instanceMatrix.needsUpdate = true; m.computeBoundingSphere(); } m.castShadow = it.sh && !["contact", "sky"].includes(J.mats[it.m].k) && !(J.mats[it.m].glow > 1); m.receiveShadow = true; m.matrixAutoUpdate = false; m.userData = it; if (it.dyn >= 0) m.frustumCulled = false; sc.add(m); return m;
  });
  const SL = []; for (let i = 0; i < DS + VS; i++) { const l = new THREE.SpotLight(0xffffff, 0, 0, i < DS ? 1.19 : 1.36, .25, 2); l.castShadow = true; l.shadow.mapSize.setScalar(i < 1 ? 4096 : i < DS ? 2048 : 512); l.shadow.camera.near = i < DS ? .3 : .06; l.shadow.camera.far = i < DS ? 16 : 22; l.shadow.bias = i < DS ? -.0001 : -.002; l.shadow.normalBias = i < DS ? .004 : .05; l.shadow.radius = 1.1; sc.add(l, l.target); SL.push(l); }
  await Promise.all(wait); Object.values(T).forEach((t) => R.initTexture(t)); await Promise.all(wait);
  // ---- where the lamps hit: small bounce lamps
  const rnd = ((s) => () => ((s = (s * 16807) % 2147483647) - 1) / 2147483646)(77), V3 = (a) => new THREE.Vector3(...a), RC = new THREE.Raycaster(), VPL = RM.map(() => []); RC.firstHitOnly = true; sc.updateMatrixWorld(true);
  const Eref = J.lights.map((_, i) => { let m = 0; for (let f = 0; f < nf; f++) m = Math.max(m, le[f * nl + i]); return m; }), NV = 2 * S;
  const basis = (d) => { const z = d.clone().normalize(), x = new THREE.Vector3(0, 0, 1).cross(z); if (x.length() < 1e-3) x.set(1, 0, 0); x.normalize(); return [x, z.clone().cross(x), z]; };
  for (let r = 0; r < NR; r++) { if (RM[r].out) continue;
    const L = J.lights.map((l, i) => [l, i]).filter(([l, i]) => l.room === r && l.type === "area" && Eref[i] > 0), tot = L.reduce((a, [, i]) => a + Math.sqrt(Eref[i]), 0), W_ = ob.filter((m) => m.userData.room === r && m.userData.dyn < 0 && ["real", "flat", "pic", "gltf"].includes(J.mats[m.userData.m].k)); if (!L.length) continue;
    for (const [l, i] of L) { const n = Math.max(2, Math.round(NV * Math.sqrt(Eref[i]) / tot)), [x, y, z] = basis(V3(l.dir)); for (let k = 0; k < n; k++) { const u = (k + rnd()) / n, a = 2.39996 * k + rnd(), s = Math.sqrt(u) * .97, d = x.clone().multiplyScalar(s * Math.cos(a)).addScaledVector(y, s * Math.sin(a)).addScaledVector(z, Math.sqrt(1 - s * s)); RC.set(V3(l.pos), d); const h = RC.intersectObjects(W_, false)[0]; if (!h) continue; const nn = h.face.normal.clone(); if (nn.dot(d) > 0) nn.negate(); const al = J.mats[h.object.userData.m].avg; VPL[r].push({ p: h.point.addScaledVector(nn, .06), n: nn, i, c: l.col.map((q, j) => q * al[j] / n / Math.PI) }); } }
    for (let k = VPL[r].length - 1; k > 0; k--) { const q = Math.floor(rnd() * (k + 1)); [VPL[r][k], VPL[r][q]] = [VPL[r][q], VPL[r][k]]; }
  }
  // ---- fixed sample pattern, the same for every picture so nothing flickers
  const perm = () => { const p = [...Array(S).keys()]; for (let k = S - 1; k > 0; k--) { const q = Math.floor(rnd() * (k + 1)); [p[k], p[q]] = [p[q], p[k]]; } return p; }, g2 = (k, a) => (k * a) % 1, P1 = perm(), P2 = perm(), P3 = perm();
  const SM = [...Array(S).keys()].map((s) => { const r = Math.sqrt((s + .5) / S), a = s * 2.39996; return { lx: r * Math.cos(a), ly: r * Math.sin(a), ax: g2(P1[s] + .5, .7548777), ay: g2(P1[s] + .5, .5698403), tm: (P2[s] + .5) / S * 2 - 1, k: P3[s], u: (P3[s] + .5) / S }; });
  const lj = (s, i) => [((SM[s].k * .7548777 + i * .37) % 1) - .5, ((SM[s].k * .5698403 + i * .61) % 1) - .5];
  const hf = (w, h, type = THREE.HalfFloatType, d = false) => new THREE.WebGLRenderTarget(w, h, { type, depthBuffer: d, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }), RT = hf(W, H, THREE.HalfFloatType, true), AH = hf(W, H, THREE.HalfFloatType), MR = hf(W >> 1, H >> 1, THREE.HalfFloatType, true), AC = hf(W, H, THREE.FloatType), bw = W >> 3, bh = H >> 3, B1 = hf(bw, bh), B2 = hf(bw, bh);
  for (const t of [RT, MR]) { t.depthTexture = new THREE.DepthTexture(t.width, t.height, THREE.FloatType); } const nol = new THREE.DataTexture(new Uint8Array([0, 0, 0, 255]), 1, 1); nol.needsUpdate = true; MU.tMir.value = MU.tMirD.value = nol; MU.mRes.value.set(W, H); MU.mF.value = J.lens / 36;
  const FS = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)), FC = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), fsm = (f, u, x = {}) => new THREE.ShaderMaterial({ uniforms: u, depthTest: false, depthWrite: false, vertexShader: "varying vec2 u; void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}", fragmentShader: "varying vec2 u;" + f, ...x }); FS.frustumCulled = false; const pass = (m, t) => { FS.material = m; R.setRenderTarget(t); R.render(FS, FC); };
  const mAdd = fsm("uniform sampler2D t, z; uniform float k, fd, cr; void main(){float d=texture2D(z,u).r; d=.02*200./(200.-d*(200.-.02)); gl_FragColor=vec4(min(texture2D(t,u).rgb,vec3(6.)),min(cr*abs(1./fd-1./d),160.))*k;}", { t: { value: RT.texture }, z: { value: RT.depthTexture }, k: { value: 1 / S }, fd: { value: 1 }, cr: { value: 1 } }, { blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendEquation: THREE.AddEquation, transparent: true });
  const GR = [1.18, 1.0, -12, .22, .14], TOS = `uniform sampler2D t; vec3 tos(vec3 c){c=clamp(c,0.,1.);return mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c));} vec3 g0(vec2 q){vec3 a=1.-pow(1.-tos(texture2D(t,q).rgb),vec3(${GR[0]}));float y=dot(a,vec3(.2126,.7152,.0722));return y+(a-y)*1.22;}`;
  const mHal = fsm(`uniform sampler2D t; uniform vec2 px; uniform float sp; void main(){vec4 c=texture2D(t,u); float r=c.a*sp; if(r<.6){gl_FragColor=c;return;} vec3 s=c.rgb; float w=1.; for(int i=0;i<28;i++){float f=sqrt((float(i)+.5)/28.)*r, a=2.39996*float(i); vec4 q=texture2D(t,u+vec2(cos(a),sin(a))*f*px); float g=smoothstep(.25,.8,q.a*sp/max(r,.01)); s+=q.rgb*g; w+=g;} gl_FragColor=vec4(s/w,1.);}`, { t: { value: AC.texture }, px: { value: new THREE.Vector2(1 / W, 1 / H) }, sp: { value: 2.0 / Math.sqrt(S) } });
  const mBr = fsm(TOS + "uniform vec2 px; void main(){vec3 s=vec3(0.);for(int i=0;i<4;i++)for(int j=0;j<4;j++)s+=clamp(g0(u+(vec2(i,j)-1.5)*2.*px)-.72,0.,1.);gl_FragColor=vec4(s/16.,1.);}", { t: { value: AH.texture }, px: { value: new THREE.Vector2(1 / W, 1 / H) } });
  const mBl = fsm("uniform sampler2D t; uniform vec2 d; uniform float sg; void main(){vec3 s=vec3(0.);float w=0.;for(int i=-10;i<=10;i++){float g=exp(-.5*float(i*i)/(sg*sg));s+=g*texture2D(t,u+d*float(i)).rgb;w+=g;}gl_FragColor=vec4(s/w,1.);}", { t: { value: null }, d: { value: new THREE.Vector2() }, sg: { value: H * .012 / 8 } });
  const mF = fsm(TOS + `uniform sampler2D b; float hs(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);} void main(){vec3 a=g0(u);a+=texture2D(b,u).rgb*${GR[3]}*(1.-a)*3.;vec2 q=u*2.-1.;float d=length(q)/1.2;a*=1.-${GR[4]}*pow(clamp((d-.45)/.75,0.,1.),1.5);float l=${GR[2].toFixed(1)}/255.;gl_FragColor=vec4(clamp(l+a*(1.-l),0.,1.)+(hs(gl_FragCoord.xy)-.5)/255.,1.);}`, { t: { value: AH.texture }, b: { value: B2.texture } });
  const PLN = new THREE.Plane(new THREE.Vector3(0, 0, 1), 1e4); R.clippingPlanes = [PLN]; const m2 = new THREE.PerspectiveCamera(50, 1, .02, FAR); m2.matrixAutoUpdate = false; m2.matrixWorldAutoUpdate = false;
  const cm = new THREE.PerspectiveCamera(2 * Math.atan(18 / J.lens) * 57.29578, W / H, .02, FAR); cm.matrixAutoUpdate = true; sc.add(cm); const qa = new THREE.Quaternion(), qb = new THREE.Quaternion(), va = new THREE.Vector3(), vb = new THREE.Vector3();
  const seti = (l, p, d, c, k) => { l.position.copy(p); l.target.position.copy(p).add(d); l.color.setRGB(c[0], c[1], c[2]); l.intensity = k; };
  function lampu(f, only) {      // lamps of this picture: which ones, how strong
    const A = J.lights.map((l, i) => ({ l, i, e: le[f * nl + i] })).filter((q) => q.e > 0 && (only === undefined || q.l.room === only)).map((q) => ({ ...q, d: V3(q.l.dir || [0, .8, -.6]), p: q.l.type === "area" ? V3(q.l.pos) : V3(lp.subarray((f * J.npt + q.i - (nl - J.npt)) * 3, (f * J.npt + q.i - (nl - J.npt)) * 3 + 3)), I: q.l.type === "area" ? q.e / Math.PI : 1.5 * q.e / 4 / Math.PI })); A.forEach((q) => { q.b = basis(q.d); }); 
    return A;
  }
  function pilih(A, cx, nS) {      // slots for every sample: strongest lamps always, the others take turns
    const w = (q) => (q.l.type === "area" ? 1 : 40) * q.e * (Math.abs(q.p.x - cx) < 6.2 ? 4 : 1), B = [...A].sort((a, b) => w(b) - w(a)), al = B.length <= DS ? B : B.slice(0, 3), rest = B.length <= DS ? [] : B.slice(3), cnt = rest.map(() => 0), out = []; for (let s = 0; s < nS; s++) { const r = []; for (let k = 0; k < Math.min(DS - al.length, rest.length); k++) { const j = (s * (DS - al.length) + k) % rest.length; cnt[j]++; r.push(j); } out.push(r); } return out.map((r) => [...al.map((q) => [q, 1]), ...r.map((j) => [rest[j], nS / cnt[j]])]);
  }
  function terang(f, s, slots, vp, nS) {
    for (let i = 0; i < DS; i++) { const q = slots[s][i]; if (!q) { SL[i].intensity = 0; SL[i].position.set(0, 0, -50); SL[i].target.position.set(0, 0, -51); continue; } const [L, k] = q, [jx, jy] = lj(s % S, L.i), z = L.l.size; const pt = L.l.type !== "area"; SL[i].angle = pt ? 1.45 : L.l.ang ?? 1.19; const sn = L.l.sun; SL[i].shadow.bias = sn ? -.0003 : -.0001; SL[i].shadow.normalBias = sn ? .025 : .004; seti(SL[i], L.p.clone().addScaledVector(L.b[0], jx * z).addScaledVector(L.b[1], jy * z), pt ? new THREE.Vector3(0, .15, s % 2 ? -1 : 1).normalize() : L.d, L.l.col, L.I * k * 1.18 * (pt ? 2 : 1)); const cs = SL[i].shadow.camera; cs.near = L.l.near ?? (pt ? .02 : .3); cs.far = L.l.far ?? 16; SL[i].decay = 2 + .42 * z * Math.sqrt(k / nS); }
    for (let i = 0; i < VS; i++) { const q = vp[s * VS + i]; if (!q) { SL[DS + i].intensity = 0; continue; } seti(SL[DS + i], q.v.p, q.v.n, q.v.c, q.k * le[f * nl + q.v.i] * (opt.gi ?? 2.6)); }
  }
  function pantul(f, cx, act, nS) {
    const n = nS * VS, main = act.reduce((a, r) => (Math.abs(RX[r] - cx) < Math.abs(RX[a] - cx) ? r : a), act[0]), oth = act.filter((r) => r !== main), nm = oth.length ? Math.round(n * .7) : n, out = []; const take = (r, m) => { const v = VPL[r], c = Math.min(m, v.length); for (let k = 0; k < c; k++) out.push({ v: v[k], k: v.length / c }); }; take(main, nm); oth.forEach((r) => take(r, Math.floor((n - nm) / oth.length))); for (let k = out.length - 1; k > 0; k--) { const q = (k * 7919) % (k + 1); [out[k], out[q]] = [out[q], out[k]]; } return out;
  }
  function tampil(f, only) { for (const m of ob) { const it = m.userData; m.visible = only === undefined ? J.vis[it.vis][f] === "1" : it.room === only && it.dyn < 0 && J.vis[it.vis].includes("1"); if (it.dyn >= 0 && m.visible) { m.matrix.fromArray(dm, (f * nd + it.dyn) * 16); m.matrixWorldNeedsUpdate = true; } } }
  // ---- one reflection picture per room
  const PG = new THREE.PMREMGenerator(R);
  for (let r = 0; r < NR; r++) {
    let f = 0; const on = J.lights.map((l, i) => i).filter((i) => J.lights[i].room === r && J.lights[i].type === "area"); if (!on.length) continue; { let b = 0; for (let g = 0; g < nf; g++) { const e = on.reduce((a, i) => a + le[g * nl + i] / (Eref[i] || 1), 0); if (e > b * 1.02) { b = e; f = g; } } if (!b) continue; } tampil(f, r); const A = lampu(f, r), sl = pilih(A, RX[r], 1), v = pantul(f, RX[r], [r], 1).map((q) => ({ ...q })); terang(f, 0, sl, v, 1); const cr = new THREE.WebGLCubeRenderTarget(256, { type: THREE.HalfFloatType, generateMipmaps: false }), cc = new THREE.CubeCamera(.05, FAR, cr); cc.position.copy(EU[r].ePos.value); if (!RM[r].out) for (const o of ob) if (o.visible) { const bb = new THREE.Box3().setFromObject(o), sz = bb.getSize(new THREE.Vector3()), ce = bb.getCenter(new THREE.Vector3()); if (Math.max(sz.x, sz.y, sz.z) < 1.6 && ce.distanceTo(cc.position) < 2.9) o.visible = false; }      // things close to the middle would show up on the far walls
    sc.add(cc); cc.updateMatrixWorld(true); R.shadowMap.needsUpdate = true; cc.update(R, sc); sc.remove(cc); const e = PG.fromCubemap(cr.texture).texture; EU[r].eDif.value = opt.eDif ?? .40; EU[r].eSpec.value = opt.eSpec ?? 1; Object.values(MM).forEach((m) => { if (m.userData.room === r) { m.envMap = e; m.needsUpdate = true; } });
  }
  async function render(f) {
    if (f + 1 < nf && cam[f * 21 + 8] > 125 && !J.lights.some((l, i) => l.room === NR - 1 && le[f * nl + i] > 0)) f++; tampil(f); const c = cam.subarray(f * 21, f * 21 + 21), d = dof[f * 2], rad = .018 / dof[f * 2 + 1], A = lampu(f), act = [...new Set(A.map((q) => q.l.room))].filter((r) => VPL[r] && VPL[r].length), sl = pilih(A, c[7], S), vp = act.length ? pantul(f, c[7], act, S) : [];
    R.setRenderTarget(AC); R.setClearColor(0, 0); R.clear(); mAdd.uniforms.fd.value = d; mAdd.uniforms.cr.value = 2 * rad * H * J.lens / 36;
    const HB = J.hb ? J.hb[f] : -9, mir = HB > -1 && c[9] > HB + .02 && (opt.mir ?? 1); MU.mH.value = HB; PLN.constant = 1e4;
    for (let s = 0; s < S; s++) {
      const q = SM[s], h = (opt.diam ? 0 : q.tm) < 0 ? 0 : 14, u = Math.abs((opt.diam ? 0 : q.tm)); va.fromArray(c, 7).lerp(vb.fromArray(c, h), u); qa.set(c[11], c[12], c[13], c[10]).slerp(qb.set(c[h + 4], c[h + 5], c[h + 6], c[h + 3]), u); cm.quaternion.copy(qa); const ox = q.lx * rad, oy = q.ly * rad; cm.position.copy(va).add(vb.set(ox, oy, 0).applyQuaternion(qa));
      cm.setViewOffset(W, H, q.ax - .5, q.ay - .5, W, H); const e = cm.projectionMatrix.elements; e[8] -= e[0] * ox / d; e[9] -= e[5] * oy / d; cm.projectionMatrixInverse.copy(cm.projectionMatrix).invert(); terang(f, s, sl, vp, S); R.shadowMap.needsUpdate = true; R.autoClear = true; R.setClearColor(0, 1);
      if (mir) {      // same eye mirrored at the desk top; the picture comes out left-right swapped
        cm.updateMatrixWorld(true); const M = cm.matrixWorld.elements; m2.matrixWorld.set(-M[0], M[4], M[8], M[12], -M[1], M[5], M[9], M[13], M[2], -M[6], -M[10], 2 * HB - M[14], 0, 0, 0, 1); m2.matrixWorldInverse.copy(m2.matrixWorld).invert(); m2.projectionMatrix.copy(cm.projectionMatrix); m2.projectionMatrix.elements[8] *= -1; m2.projectionMatrixInverse.copy(m2.projectionMatrix).invert();
        MU.mOn.value = 0; MU.tMir.value = MU.tMirD.value = nol; PLN.constant = -(HB + .0015); R.setRenderTarget(MR); R.render(sc, m2); PLN.constant = 1e4; MU.mOn.value = 1; MU.tMir.value = MR.texture; MU.tMirD.value = MR.depthTexture; const g = Math.sqrt(q.u / (1.06 - q.u)), a = 2.39996 * q.k; MU.mJ.value.set(g * Math.cos(a), g * Math.sin(a));
      } else MU.mOn.value = 0;
      R.setRenderTarget(RT); R.render(sc, cm); R.autoClear = false; pass(mAdd, AC); R.autoClear = true;
    }
    pass(mHal, AH); pass(mBr, B1); mBl.uniforms.t.value = B1.texture; mBl.uniforms.d.value.set(1 / bw, 0); pass(mBl, B2); mBl.uniforms.t.value = B2.texture; mBl.uniforms.d.value.set(0, 1 / bh); pass(mBl, B1); mF.uniforms.b.value = B1.texture; pass(mF, null); const px = new Uint8Array(4); R.getContext().readPixels(0, 0, 1, 1, 6408, 5121, px);
  }
  return { render, gpu, info: () => R.info.render, nv: VPL.map((v) => v.length) };
}
