import React, { useEffect, useRef, useState } from "react";
import { registerRoot, Composition, Html5Audio, staticFile, useCurrentFrame, useVideoConfig, delayRender, continueRender, cancelRender } from "remotion";
import { panggung } from "./adegan.js";
import KATA from "./kata.json";
// captions: 1-2 words, fixed place (71.7 %)
const CAP = (() => { const o = []; let a = null; for (const k of KATA) { const w = k.w.replace(/[.,?:]$/, ""); if (a && !a.stop && (a.t + " " + w).length <= 13 && a.n < 2) { a.t += " " + w; a.n++; a.b = k.e; } else { a = { t: w, a: k.s, b: k.e, n: 1 }; o.push(a); } a.stop = /[.,?:]$/.test(k.w); } o.forEach((q, i) => { const n = o[i + 1]; q.b = n && n.a - q.b < .5 ? n.a : q.b + .15; }); return o; })();
const Film = ({ S, teks, suara, daftar, coba }) => {
  const f = useCurrentFrame(), { width, height, fps } = useVideoConfig(), cv = useRef(null), ov = useRef(null), [m, setM] = useState(null), [h0] = useState(() => delayRender("siap", { timeoutInMilliseconds: 240000 })), t = daftar ? daftar[Math.min(f, daftar.length - 1)] : f / fps;
  useEffect(() => { panggung(cv.current, width, height, S, coba, staticFile).then((x) => { console.log("SIAP", x.gpu); if (coba === "lacak") { x.lacak().forEach((e) => console.log("TABRAK " + JSON.stringify(e))); } setM(x); continueRender(h0); }).catch((e) => { console.log("GAGAL " + e.stack); cancelRender(e); }); }, []);
  useEffect(() => { if (!m) return; const h = delayRender("g" + f, { timeoutInMilliseconds: 120000 }), t0 = performance.now(); try { const q = m.larut(t), o = ov.current; o.style.opacity = q; if (q > 0) { m.render(t, 1); const g = o.getContext("2d"); g.clearRect(0, 0, width, height); g.drawImage(cv.current, 0, 0, width, height); } m.render(t); if (daftar || f % 60 === 0) console.log("GAMBAR", f, t.toFixed(2), (performance.now() - t0).toFixed(0) + "ms"); requestAnimationFrame(() => continueRender(h)); } catch (e) { console.log("GAGAL " + e.stack); cancelRender(e); } }, [m, f]);
  const c = teks && CAP.find((q) => t >= q.a && t < q.b);
  return <div style={{ width, height, position: "relative", background: "#000" }}><canvas ref={cv} width={width} height={height} style={{ width: "100%", height: "100%" }} /><canvas ref={ov} width={width} height={height} style={{ position: "absolute", left: 0, top: 0, width: "100%", height: "100%", opacity: 0 }} />
    {c && <div style={{ position: "absolute", left: 0, right: 0, top: "71.7%", transform: "translateY(-50%)", textAlign: "center", fontFamily: "'Segoe UI Black','Segoe UI'", fontWeight: 900, fontSize: 82, lineHeight: 1.05, color: "#fff", WebkitTextStroke: "15px #000", paintOrder: "stroke fill", textShadow: "0 5px 7px rgba(0,0,0,.45)" }}>{c.t}</div>}
    {suara && <Html5Audio src={staticFile("suara.wav")} />}</div>;
};
const LAMA = 70.6;
registerRoot(() => <Composition id="film" component={Film} width={1080} height={1920} fps={60} durationInFrames={Math.round(LAMA * 60)} calculateMetadata={({ props }) => (props.daftar ? { durationInFrames: props.daftar.length } : props.laju ? { fps: props.laju, durationInFrames: Math.round(LAMA * props.laju) } : {})} defaultProps={{ S: 16, teks: true, suara: true, daftar: null, coba: null }} />);
