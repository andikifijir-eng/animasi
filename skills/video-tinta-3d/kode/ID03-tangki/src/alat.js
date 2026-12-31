import * as THREE from "three";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
export const V = (x, y, z) => new THREE.Vector3(x, y, z);
export const rnd = (s) => () => ((s = (s * 16807) % 2147483647) - 1) / 2147483646;
import { foto, T, M3 } from "./bahan.js";
const MM = {};
// one colour, soft paint; k: r roughness, m metal, c clearcoat, e glow, o opacity
export function mat(c, k = {}) {
  const key = c + JSON.stringify(k); if (MM[key]) return MM[key];
  const m = new THREE.MeshPhysicalMaterial({ color: c, roughness: k.r ?? .75, metalness: k.m ?? 0, clearcoat: k.c ?? 0, clearcoatRoughness: .08, side: THREE.DoubleSide, envMapIntensity: k.env ?? 1 });
  if (k.e) { m.emissive.set(k.ec ?? c); m.emissiveIntensity = k.e; } if (k.o) { m.transparent = true; m.opacity = k.o; m.depthWrite = false; m.userData.kaca = 1; } if (k.v) m.vertexColors = true;
  if (k.f) foto(m, ...[k.f].flat()); else if (k.f !== 0 && !k.o && !k.e && !k.c && !k.m) (k.r ?? .75) >= .93 ? foto(m, "kain", { u: .35, c: .9, n: .7, b: .12 }) : (k.r ?? .75) >= .7 && foto(m, "plester2", { u: .9, c: .55, n: .5, b: .16 });
  return (MM[key] = m);
}
// drawn label: f(ctx, w, h)
export function gambar(w, h, f, k = {}) {
  const c = document.createElement("canvas"); c.width = w; c.height = h; const x = c.getContext("2d"); f(x, w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (k.ulang) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...k.ulang); }
  return new THREE.MeshPhysicalMaterial({ map: t, roughness: k.r ?? .5, clearcoat: k.e ? 0 : .25, clearcoatRoughness: .3, side: THREE.DoubleSide, ...(k.e ? { emissive: 0xffffff, emissiveMap: t, emissiveIntensity: k.e } : {}), ...(k.a ? { alphaTest: .5 } : {}) });
}
// the same label, but weathered: scratches, rust spots, rain streaks
export const lusuh = (w, h, f, k = {}) => { const m = gambar(w, h, f, k); m.clearcoat = 0; return foto(m, "green_metal_rust", { u: 1.3, c: .35, n: .35, b: .3, d: .6, du: 1.3, s: .55, ...(k.t || {}) }); };
// collects parts and joins them per material: few draw calls
export class Rakit {
  constructor() { this.p = new Map(); }
  add(g, m, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, s = 1) {
    g = g.index ? g.toNonIndexed() : g.clone(); for (const k of Object.keys(g.attributes)) if (!["position", "normal", "uv", "color"].includes(k)) g.deleteAttribute(k); if (!g.attributes.uv) g.setAttribute("uv", new THREE.BufferAttribute(new Float32Array(g.attributes.position.count * 2), 2));
    const S = Array.isArray(s) ? V(...s) : V(s, s, s); g.applyMatrix4(new THREE.Matrix4().compose(V(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz, "YXZ")), S)); const k = m; if (!this.p.has(k)) this.p.set(k, []); this.p.get(k).push(g); return this;
  }
  box(m, w, h, d, x, y, z, k = {}) { const r = Math.min(k.r ?? .02, w / 2.01, h / 2.01, d / 2.01); return this.add(r > .0005 ? new RoundedBoxGeometry(w, h, d, 2, r) : new THREE.BoxGeometry(w, h, d), m, x, y, z, k.rx, k.ry, k.rz); }
  cyl(m, r, h, x, y, z, k = {}) { return this.add(new THREE.CylinderGeometry(k.r2 ?? r, r, h, k.n ?? 20), m, x, y, z, k.rx, k.ry, k.rz); }
  model(n, x, y, z, ry = 0, s = 1) { for (const [g, m] of M3[n]) this.add(g, m, x, y, z, 0, ry, 0, s); return this; }
  bola(m, r, x, y, z, s = 1, k = {}) { return this.add(new THREE.SphereGeometry(r, k.n ?? 20, k.n2 ?? 14), m, x, y, z, k.rx, k.ry, k.rz, s); }
  pipa(m, pts, r, k = {}) { const c = new THREE.CatmullRomCurve3(pts.map((p) => V(...p)), !!k.tutup, "catmullrom", k.t ?? .5); return this.add(new THREE.TubeGeometry(c, k.n ?? pts.length * 6, r, 6, !!k.tutup), m); }
  jadi(sh = true) { const G = new THREE.Group(); for (const [m, L] of this.p) { const o = new THREE.Mesh(mergeGeometries(L), m); o.castShadow = sh && !m.userData.kaca; o.receiveShadow = true; G.add(o); } return G; }
}
