// traffic: the car bodies and painted skins of the older videos (sedan, suv, van, pickup); paint, glass, lamps and seams come from the pictures
import * as THREE from "three"; import { V, mat, Rakit } from "./alat.js"; import { plat } from "./mobil.js"; import J from "./mobil2.json";
const B = {}, S = .82, W = 1.075;
export async function muatMobil(sf) {
  const tl = new THREE.TextureLoader(), tx = async (n, c) => { const t = await tl.loadAsync(sf("c/" + n + ".png")); t.anisotropy = 12; if (c) t.colorSpace = THREE.SRGBColorSpace; return t; };
  await Promise.all(Object.keys(J).map(async (n) => { const [b, d, p, g] = await Promise.all([fetch(sf("c/" + n + ".bin")).then((r) => r.arrayBuffer()), tx(n + "_d", 1), tx(n + "_p"), tx(n + "_g")]); const I = new THREE.InterleavedBuffer(new Float32Array(b), 8), G = new THREE.BufferGeometry(); G.setAttribute("position", new THREE.InterleavedBufferAttribute(I, 3, 0)); G.setAttribute("normal", new THREE.InterleavedBufferAttribute(I, 3, 3)); G.setAttribute("uv", new THREE.InterleavedBufferAttribute(I, 2, 6)); B[n] = { G, d, p, g }; }));
}
function cat(n, warna, kilau, nyala) {
  const j = J[n], b = B[n], m = new THREE.MeshPhysicalMaterial({ color: warna, map: b.d, roughness: 1, metalness: 1, clearcoat: 1, clearcoatRoughness: .04, specularIntensity: .4, emissive: 0xffffff, emissiveMap: b.g, side: THREE.DoubleSide });
  m.onBeforeCompile = (s) => { Object.assign(s.uniforms, { tP: { value: b.p }, mW: { value: new THREE.Vector4(j.wy[0], j.wy[1], j.wz, j.wr + .078) }, mK: { value: kilau }, mN: { value: nyala } });
    s.vertexShader = "varying vec3 vOP;\n" + s.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\nvOP=position;");
    s.fragmentShader = "varying vec3 vOP; uniform sampler2D tP; uniform vec4 mW; uniform float mK,mN; float kh(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);} float kv(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(kh(i),kh(i+vec2(1,0)),f.x),mix(kh(i+vec2(0,1)),kh(i+vec2(1,1)),f.x),f.y);}\n" + s.fragmentShader.replace("#include <map_fragment>", `if(abs(vOP.x)>.55&&vOP.y<1.&&min(length(vOP.zy-mW.xz),length(vOP.zy-mW.yz))<mW.w-.012) discard;
 vec3 dc=texture2D(map,vMapUv).rgb, pr=texture2D(tP,vMapUv).rgb; float db=smoothstep(.85,.25,vOP.y)*.30+.04; float k1=kv(vOP.xz*1.4+vOP.y*2.)*.6+kv(vOP.xz*6.+vOP.y*7.)*.4, k2=smoothstep(.55,.85,kv(vec2((vOP.x+vOP.z)*19.,vOP.y*1.7))), k3=step(.985,kh(floor((vOP.xz+vOP.y*1.7)*55.))); db=clamp(db+.30*smoothstep(.4,.8,k1)+.22*k2,0.,1.); diffuseColor.rgb=mix(mix(diffuseColor.rgb*(1.-.18*k2),vec3(.24,.20,.155),db*.55),dc*(.86+.2*k1),pr.b); diffuseColor.rgb*=1.-.35*k3*(1.-pr.b);`)
      .replace("#include <roughnessmap_fragment>", "float roughnessFactor=mix(.38+db*.5,pr.r,pr.b);").replace("#include <metalnessmap_fragment>", "float metalnessFactor=mix(mK,pr.g,pr.b);").replace("#include <emissivemap_fragment>", "totalEmissiveRadiance=dc*texture2D(emissiveMap,vMapUv).r*mN;"); };
  m.customProgramCacheKey = () => "mobil2"; return m;
}
const RD = {};
function roda(r) { // tyre with rounded shoulders, alloy rim, ten thin spokes
  if (RD[r]) return RD[r]; const R = new Rakit(), k = mat("#26262a", { r: .85, f: ["jok", { u: .25, c: 1, n: 1, b: .3 }] }), al = mat("#c3c5ca", { r: .28, m: .85 }), g = mat("#17171a", { r: .7, f: 0 }), t = .115, q = r * .66;
  R.add(new THREE.LatheGeometry([[q * .98, -t], [r * .9, -t * 1.02], [r * .985, -t * .82], [r, -t * .5], [r, t * .5], [r * .985, t * .82], [r * .9, t * 1.02], [q * .98, t]].map(([a, b]) => new THREE.Vector2(a, b)), 36), k, 0, 0, 0, 0, 0, Math.PI / 2); R.cyl(g, q * .95, .07, 0, 0, 0, { rz: Math.PI / 2, n: 28 });
  for (const s of [-1, 1]) { R.add(new THREE.TorusGeometry(q * .98, .013, 8, 36), al, s * t * .92, 0, 0, 0, Math.PI / 2); R.cyl(al, q * .25, .03, s * t * .8, 0, 0, { rz: Math.PI / 2, r2: q * .2 }); for (let i = 0; i < 5; i++) for (const e of [-.13, .13]) { const a = i / 5 * 6.2832 + e; R.box(al, .022, q * .74, .030, s * t * .78, Math.cos(a) * q * .56, Math.sin(a) * q * .56, { r: .006, rx: a }); } }
  return (RD[r] = R.jadi());
}
const NP = {};
export function mobil2(n, { warna = "#aeb2b6", kilau = .45, nomor = "B 1234 KS", malam = 0 } = {}) {
  const j = J[n], b = B[n], G = new THREE.Group(), m = cat(n, warna, kilau, malam ? 5 : 1.5), o = new THREE.Mesh(b.G, m); o.castShadow = o.receiveShadow = true; G.add(o); const R = new Rakit(), g = mat("#050506", { r: .95, f: 0 }), hit = mat("#18181b", { r: .6, f: 0 }), cm = mat("#8fa0ac", { r: .06, m: .9 }), pl = (NP[nomor] ??= plat(nomor)), cw = mat(warna, { r: .38, m: kilau, c: 1, f: 0 }), yk = n === "van" ? 1.12 : .86, zk = { suv: 1.27, van: 1.29, pikap: 1.27 }[n] ?? 1.12;
  for (const z of j.wy) for (const s of [-1, 1]) { const a = j.wr + .075; R.add(new THREE.CylinderGeometry(a, a, .42, 28, 1, true), g, s * (W - .25), j.wz, z, 0, 0, Math.PI / 2); R.add(new THREE.CircleGeometry(a, 28), g, s * (W - .45), j.wz, z, 0, Math.PI / 2); }
  for (const s of [-1, 1]) { R.box(cw, .24, .16, .13, s * 1.17, zk + .075, yk + .02, { r: .055, ry: s * .12 }); R.box(cm, .19, .115, .006, s * 1.17, zk + .075, yk - .048, { r: .002, ry: s * .12 }); R.box(hit, .14, .035, .05, s * 1.04, zk + .02, yk, { r: .012 }); }
  if (j.lub) R.box(hit, 1.88, .02, 1.9, 0, 1.185, -1.79, { r: 0 }); R.box(hit, 1.7, .1, 4.6, 0, .30, 0, { r: .03 });
  R.box(hit, .54, .17, .02, 0, j.bemper - .035, 2.90, { r: .006 }); R.add(new THREE.PlaneGeometry(.5, .155), pl, 0, j.bemper - .035, 2.914); R.box(hit, .54, .17, .02, 0, j.plat, -2.89, { r: .006 }); R.add(new THREE.PlaneGeometry(.5, .155), pl, 0, j.plat, -2.904, 0, Math.PI); G.add(...R.jadi().children);
  for (const s of [-1, 1]) for (const z of j.wy) { const w = roda(j.wr).clone(); w.userData = { roda: 1 }; w.position.set(s * (W - .125), j.wz, z); G.add(w); } G.scale.setScalar(S); return G;
}
export const badanMobil = (n) => [B[n].G, cat(n, "#ffffff", 0, 2)];
