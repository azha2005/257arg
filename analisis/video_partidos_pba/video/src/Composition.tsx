import React from "react";
import {
  AbsoluteFill,
  Composition,
  Easing,
  interpolate,
  Sequence,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { loadFont as loadSerif } from "@remotion/google-fonts/SourceSerif4";
import { loadFont as loadSans } from "@remotion/google-fonts/Inter";
import datosRaw from "./datos.json";

const { fontFamily: SERIF } = loadSerif("normal", { weights: ["600", "700"], subsets: ["latin"] });
const { fontFamily: SANS } = loadSans("normal", { weights: ["400", "500", "700"], subsets: ["latin"] });

type Unidad = {
  n: string;
  d: string;
  a: string;
  c: [number, number];
  ca: [number, number] | null;
  nuevo: boolean;
  madres: string[];
  o: number;
};
type Anio = {
  anio: number;
  total: number;
  unidades: Unidad[];
  capital: string;
  capitalA: string;
  nuevos: { n: string; madres: string[] }[];
};
const DATOS = datosRaw as unknown as Anio[];

// Colores (papel y tinta, como el índice del sitio)
const PAPEL = "#f4f0e6";
const TINTA = "#1f1d1a";
const GRIS = "#6b665d";
const BASE = "#dcd5c4";
const BORDE = "#fbf9f4";
const NUEVO = "#d9480f";
const CAPITAL = "#a9a294";

// Una línea de contexto por censo (fechas de creación entre censos)
const NOTAS: Record<number, string> = {
  1869: "Primer censo nacional. «Frontera»: tierras al sur de la línea de fortines.",
  1895: "Tras 1879 la frontera se reparte en partidos nuevos. La Plata es capital desde 1882.",
  1914: "Más subdivisiones en el oeste y el primer quiebre del norte del conurbano.",
  1947: "Avellaneda cede Lanús; Bahía Blanca cede Coronel Rosales.",
  1960: "Berisso y Ensenada se separan de La Plata (1957).",
  1970: "Berazategui se separa de Quilmes (1960).",
  1980: "La costa atlántica: La Costa, Pinamar, Villa Gesell (1978) y Monte Hermoso (1979).",
  1991: "Florentino Ameghino y Tres Lomas, en el oeste.",
  2001: "1994: Morón, General Sarmiento y Esteban Echeverría se dividen.",
  2010: "Sin partidos nuevos entre 2001 y 2010.",
  2022: "Lezama se separa de Chascomús (2009). 135 partidos.",
};

const FPS = 30;
const INTRO = 4 * FPS;
const OUTRO = 9 * FPS;
const ENTRA = 18; // fundido del mapa nuevo
const PASO = 6; // frames entre partidos nuevos
const durAnio = (a: Anio, i: number) =>
  i === 0 ? 4 * FPS : Math.max(3 * FPS, ENTRA + a.nuevos.length * PASO + 2.5 * FPS);
const INICIOS: number[] = [];
let acc = INTRO;
DATOS.forEach((a, i) => {
  INICIOS.push(acc);
  acc += durAnio(a, i);
});
export const DURACION = acc + OUTRO;

// Geometría: el mapa principal se dibujó en una caja de 900 × 900; el AMBA en 640 × 600
const MAPA = { x: -60, y: 110, s: 0.98 };
const AMBA = { x: 735, y: 455, w: 540, h: 506 };

// Corrimientos verticales de rótulos que se pisan en el recuadro
const AJUSTE: Record<string, number> = { "José C. Paz": 14, "Malvinas Argentinas": -10 };

const ordenNuevos = (a: Anio) => {
  const orden = new Map(a.nuevos.map((n, i) => [n.n, i]));
  return (u: Unidad) => (u.nuevo ? orden.get(u.n) ?? 0 : -1);
};

const fillUnidad = (frame: number, idx: number) => {
  if (idx < 0) return BASE;
  const t0 = ENTRA + idx * PASO;
  if (frame < t0) return BASE;
  const k = interpolate(frame, [t0, t0 + 8, t0 + 40], [0, 1, 0.55], {
    extrapolateRight: "clamp",
  });
  return mezcla(BASE, k > 0.99 ? NUEVO : NUEVO, k);
};

function mezcla(a: string, b: string, t: number) {
  const pa = [1, 3, 5].map((i) => parseInt(a.slice(i, i + 2), 16));
  const pb = [1, 3, 5].map((i) => parseInt(b.slice(i, i + 2), 16));
  return (
    "#" +
    pa
      .map((v, i) => Math.round(v + (pb[i] - v) * t).toString(16).padStart(2, "0"))
      .join("")
  );
}

const MapaAnio: React.FC<{ a: Anio; previo?: Anio; modo: "main" | "amba"; todos?: boolean }> = ({
  a,
  previo,
  modo,
  todos,
}) => {
  const frame = useCurrentFrame();
  const idx = ordenNuevos(a);
  const op = interpolate(frame, [0, ENTRA], [0, 1], { extrapolateRight: "clamp" });
  const capa = (an: Anio, opacity: number, colorear: boolean) => (
    <g opacity={opacity}>
      {an.unidades.map((u) => {
        const d = modo === "main" ? u.d : u.a;
        if (!d) return null;
        return (
          <path
            key={u.n}
            d={d}
            fill={colorear ? fillUnidad(frame, idx(u)) : BASE}
            stroke={BORDE}
            strokeWidth={modo === "main" ? 0.9 : 1.4}
            strokeLinejoin="round"
          />
        );
      })}
      <path d={modo === "main" ? an.capital : an.capitalA} fill={CAPITAL} stroke={BORDE} strokeWidth={0.8} />
    </g>
  );
  // Rótulos de los partidos nuevos
  const rotulos = a.unidades
    .filter((u) => u.nuevo)
    .map((u) => {
      const i = idx(u);
      const pos = modo === "main" ? (u.ca ? null : u.c) : u.ca;
      if (!pos) return null;
      const t0 = ENTRA + i * PASO;
      const o = interpolate(frame, [t0 + 2, t0 + 10], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
      const fs = modo === "main" ? 15 : 19;
      const dy = modo === "amba" ? (AJUSTE[u.n] ?? 0) : 0;
      return (
        <text
          key={u.n}
          x={pos[0]}
          y={pos[1] + dy}
          opacity={o}
          fontFamily={SANS}
          fontWeight={700}
          fontSize={fs}
          textAnchor="middle"
          dominantBaseline="middle"
          fill={TINTA}
          stroke={PAPEL}
          strokeWidth={4}
          paintOrder="stroke"
        >
          {u.n}
        </text>
      );
    });
  return (
    <g>
      {previo ? capa(previo, 1, false) : null}
      {capa(a, previo ? op : 1, true)}
      {rotulos}
    </g>
  );
};

const Contador: React.FC<{ de: number; a: number }> = ({ de, a }) => {
  const frame = useCurrentFrame();
  const v = Math.round(
    interpolate(frame, [ENTRA, ENTRA + 40], [de, a], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
      easing: Easing.out(Easing.cubic),
    }),
  );
  return <>{v}</>;
};

const EscenaAnio: React.FC<{ i: number }> = ({ i }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const a = DATOS[i];
  const previo = i > 0 ? DATOS[i - 1] : undefined;
  const entrada = spring({ frame, fps, config: { damping: 200 }, durationInFrames: 20 });
  const n = a.nuevos.length;
  const ancha = n > 14; // muchos nuevos: lista en dos columnas y sin recuadro del conurbano
  const fsLista = ancha ? 27 : n > 8 ? 27 : 33;
  const dosLineas = n <= 8;
  const paso = dosLineas ? 78 : fsLista * 1.36;
  const filas = ancha ? Math.ceil(n / 2) : n;
  const delta = previo ? a.total - previo.total : 0;
  return (
    <AbsoluteFill>
      <svg width={1920} height={1080} style={{ position: "absolute" }}>
        <g transform={`translate(${MAPA.x},${MAPA.y}) scale(${MAPA.s})`}>
          <MapaAnio a={a} previo={previo} modo="main" todos={ancha} />
        </g>
        {ancha ? null : (<>
        <g transform={`translate(${AMBA.x},${AMBA.y}) scale(${AMBA.w / 640})`}>
          <clipPath id={`clip${i}`}>
            <rect width={640} height={600} />
          </clipPath>
          <g clipPath={`url(#clip${i})`}>
            <rect width={640} height={600} fill="#e9e3d5" />
            <MapaAnio a={a} previo={previo} modo="amba" />
          </g>
          <rect width={640} height={600} fill="none" stroke={TINTA} strokeWidth={1.5} />
        </g>
        <text x={AMBA.x} y={AMBA.y - 14} fontFamily={SANS} fontSize={22} fontWeight={700} fill={GRIS} letterSpacing={2}>
          CONURBANO
        </text>
        </>)}
      </svg>
      {/* Encabezado */}
      <div style={{ position: "absolute", left: 735, top: 70, width: 1100, fontFamily: SERIF, color: TINTA }}>
        <div style={{ display: "flex", alignItems: "baseline", gap: 36 }}>
          <div style={{ fontSize: 190, fontWeight: 700, lineHeight: 1, letterSpacing: -4, opacity: entrada, transform: `translateY(${(1 - entrada) * 30}px)` }}>
            {a.anio}
          </div>
          <div style={{ fontFamily: SANS, fontSize: 46, fontWeight: 500, color: TINTA }}>
            <span style={{ fontWeight: 700, fontSize: 74 }}>
              <Contador de={previo ? previo.total : a.total} a={a.total} />
            </span>{" "}
            partidos
            {previo ? (
              <span style={{ color: delta > 0 ? NUEVO : GRIS, fontWeight: 700, marginLeft: 18 }}>
                {delta > 0 ? `+${delta}` : "="}
              </span>
            ) : null}
          </div>
        </div>
        <div style={{ fontFamily: SANS, fontSize: 30, color: GRIS, marginTop: 18, maxWidth: 1080, lineHeight: 1.3, opacity: interpolate(frame, [10, 30], [0, 1], { extrapolateRight: "clamp" }) }}>
          {NOTAS[a.anio]}
        </div>
      </div>
      {/* Lista de partidos nuevos */}
      <div style={{ position: "absolute", left: ancha ? 735 : 1310, top: ancha ? 430 : 455, width: 560, fontFamily: SANS }}>
        {a.nuevos.map((nv, k) => {
          const t0 = ENTRA + k * PASO;
          const o = interpolate(frame, [t0, t0 + 8], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          return (
            <div
              key={nv.n}
              style={{
                position: "absolute",
                top: (k % filas) * paso,
                left: Math.floor(k / filas) * 580,
                opacity: o,
                transform: `translateX(${(1 - o) * 24}px)`,
                fontSize: fsLista,
                whiteSpace: "nowrap",
                color: TINTA,
              }}
            >
              <span style={{ display: "inline-block", width: fsLista * 0.62, height: fsLista * 0.62, background: NUEVO, marginRight: 12, borderRadius: 2 }} />
              <b>{nv.n}</b>
              {dosLineas ? (
                <div style={{ color: GRIS, fontSize: 25, marginLeft: fsLista * 0.62 + 12, marginTop: 2 }}>
                  de {nv.madres.join(", ")}
                </div>
              ) : (
                <span style={{ color: GRIS }}> ← {nv.madres.join(", ")}</span>
              )}
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

const Fuente: React.FC = () => (
  <div style={{ position: "absolute", left: 70, bottom: 30, fontFamily: SANS, fontSize: 19, color: GRIS }}>
    Partidos según los SHP censales de G. M. Rodríguez (CEUR-CONICET), 1869-2010, e INDEC 2022. Partido madre = el que cedió más superficie. Capital en gris.
  </div>
);

const Intro: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame, fps, config: { damping: 200 } });
  const fuera = interpolate(frame, [INTRO - 15, INTRO], [1, 0], { extrapolateLeft: "clamp" });
  return (
    <AbsoluteFill style={{ justifyContent: "center", paddingLeft: 160, fontFamily: SERIF, color: TINTA, opacity: fuera }}>
      <div style={{ fontFamily: SANS, fontSize: 34, fontWeight: 700, color: NUEVO, letterSpacing: 3, opacity: s }}>
        PROVINCIA DE BUENOS AIRES
      </div>
      <div style={{ fontSize: 120, fontWeight: 700, lineHeight: 1.02, marginTop: 20, letterSpacing: -2, transform: `translateY(${(1 - s) * 40}px)`, opacity: s }}>
        Cómo se partieron
        <br />
        los partidos
      </div>
      <div style={{ fontFamily: SANS, fontSize: 44, color: GRIS, marginTop: 34, opacity: interpolate(frame, [20, 45], [0, 1], { extrapolateRight: "clamp" }) }}>
        De 75 a 135, censo por censo · 1869-2022
      </div>
    </AbsoluteFill>
  );
};

// Final: el mapa de 2022 coloreado por el censo en que apareció cada partido
const ERAS = [1869, 1895, 1914, 1947, 1960, 1970, 1980, 1991, 2001, 2022];
const ERA_COL: Record<number, string> = {
  1869: "#d8d1bf",
  1895: "#fbd38d",
  1914: "#f6ad55",
  1947: "#ed8936",
  1960: "#dd6b20",
  1970: "#c05621",
  1980: "#9c4221",
  1991: "#7b341e",
  2001: "#5a1f10",
  2022: "#2b0d06",
};
const Outro: React.FC = () => {
  const frame = useCurrentFrame();
  const a = DATOS[DATOS.length - 1];
  const tEra = (o: number) => 10 + ERAS.indexOf(o) * 12;
  const col = (u: Unidad) => {
    const t = tEra(u.o);
    const k = interpolate(frame, [t, t + 10], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
    return mezcla(BASE, ERA_COL[u.o], k);
  };
  return (
    <AbsoluteFill>
      <svg width={1920} height={1080} style={{ position: "absolute" }}>
        <g transform={`translate(${MAPA.x},${MAPA.y}) scale(${MAPA.s})`}>
          {a.unidades.map((u) => (
            <path key={u.n} d={u.d} fill={col(u)} stroke={BORDE} strokeWidth={0.9} />
          ))}
          <path d={a.capital} fill={CAPITAL} />
        </g>
        <g transform={`translate(${AMBA.x},${AMBA.y}) scale(${AMBA.w / 640})`}>
          <clipPath id="clipfin">
            <rect width={640} height={600} />
          </clipPath>
          <g clipPath="url(#clipfin)">
            <rect width={640} height={600} fill="#e9e3d5" />
            {a.unidades.map((u) => (u.a ? <path key={u.n} d={u.a} fill={col(u)} stroke={BORDE} strokeWidth={1.4} /> : null))}
            <path d={a.capitalA} fill={CAPITAL} />
          </g>
          <rect width={640} height={600} fill="none" stroke={TINTA} strokeWidth={1.5} />
        </g>
      </svg>
      <div style={{ position: "absolute", left: 735, top: 80, fontFamily: SERIF, color: TINTA, fontSize: 84, fontWeight: 700, lineHeight: 1.05, letterSpacing: -1 }}>
        135 partidos,
        <br />
        según cuándo aparecieron
      </div>
      <div style={{ position: "absolute", left: 1310, top: 470, fontFamily: SANS, fontSize: 30, color: TINTA }}>
        {ERAS.map((e, k) => {
          const cuenta = a.unidades.filter((u) => u.o === e).length;
          const o = interpolate(frame, [tEra(e), tEra(e) + 10], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          return (
            <div key={e} style={{ display: "flex", alignItems: "center", height: 48, opacity: o }}>
              <span style={{ width: 34, height: 34, background: ERA_COL[e], marginRight: 18, borderRadius: 3, border: `1px solid ${GRIS}` }} />
              <b style={{ width: 230 }}>{e === 1869 ? "1869 o antes" : e}</b>
              <span style={{ color: GRIS, marginLeft: 26 }}>{cuenta}</span>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

export const VideoPartidos: React.FC = () => (
  <AbsoluteFill style={{ background: PAPEL }}>
    <Sequence durationInFrames={INTRO} name="Intro">
      <Intro />
    </Sequence>
    {DATOS.map((a, i) => (
      <Sequence key={a.anio} from={INICIOS[i]} durationInFrames={durAnio(a, i)} name={`Censo ${a.anio}`}>
        <EscenaAnio i={i} />
        <Fuente />
      </Sequence>
    ))}
    <Sequence from={DURACION - OUTRO} durationInFrames={OUTRO} name="Final">
      <Outro />
      <Fuente />
    </Sequence>
  </AbsoluteFill>
);

export const MyComposition = () => {
  return (
    <Composition
      id="PartidosPBA"
      component={VideoPartidos}
      durationInFrames={DURACION}
      fps={FPS}
      width={1920}
      height={1080}
    />
  );
};
