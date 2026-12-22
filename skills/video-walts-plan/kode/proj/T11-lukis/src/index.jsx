import React, { useCallback, useEffect, useRef, useState } from "react";
import { registerRoot, Composition, Html5Audio, staticFile, useCurrentFrame, useVideoConfig, delayRender, continueRender, cancelRender, getInputProps } from "remotion";
import { mesin } from "./mesin.js";
import CAP from "./teks.json";
const Adegan = ({ S, teks, suara, opt }) => {
  const f = useCurrentFrame(), { width, height, fps } = useVideoConfig(), cv = useRef(null), [m, setM] = useState(null), [h0] = useState(() => delayRender("siap", { timeoutInMilliseconds: 240000 }));
  useEffect(() => { const t = performance.now(); mesin(cv.current, width, height, staticFile, { S, ...opt }).then((x) => { console.log("SIAP", ((performance.now() - t) / 1000).toFixed(1) + "s", x.gpu, JSON.stringify(x.nv)); setM(x); continueRender(h0); }).catch((e) => cancelRender(e)); }, []);
  useEffect(() => { if (!m) return; const h = delayRender("gambar " + f, { timeoutInMilliseconds: 120000 }), t = performance.now(); m.render(f).then(() => { if (f % 20 === 0) console.log("GAMBAR", f, (performance.now() - t).toFixed(0) + "ms"); requestAnimationFrame(() => continueRender(h)); }).catch((e) => cancelRender(e)); }, [m, f]);
  const s = (f + (opt.f0 || 0)) / fps, c = teks && CAP.find((q) => s >= q.a && s < q.b);
  return <div style={{ width, height, position: "relative", background: "#000" }}><canvas ref={cv} width={width} height={height} style={{ width: "100%", height: "100%" }} />
    {c && <div style={{ position: "absolute", left: 0, right: 0, top: 1345, transform: "translateY(-50%)", textAlign: "center", fontFamily: "'Segoe UI Black','Segoe UI'", fontWeight: 900, fontSize: 78, lineHeight: 1.05, color: "#fff", WebkitTextStroke: "14px #000", paintOrder: "stroke fill", textShadow: "0 4px 6px rgba(0,0,0,.5)" }}>{c.t}</div>}
    {suara && <Html5Audio src={staticFile("suara.wav")} />}</div>;
};
registerRoot(() => <Composition id="uji" component={Adegan} width={1080} height={1920} fps={30} durationInFrames={2106} defaultProps={{ S: 32, teks: true, suara: true, opt: {} }} />);
