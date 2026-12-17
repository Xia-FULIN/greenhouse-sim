import { isEn } from "./i18n.js?v=1";

/**
 * Kassim-style Real-Time 2D Energy/Mass Balance Schematic,
 * 3D Floating Flux Overlay, and A/B Difference (Diff) Comparator.
 */

// Missing telemetry is different from zero, especially in difference mode.
const hasNumber = value => value != null && value !== "" && Number.isFinite(Number(value));

function diffValue(val, baseVal, digits) {
  if (!hasNumber(val) || !hasNumber(baseVal)) return null;
  // Round once at display precision so sign and color agree, including zero.
  return Number((Number(val) - Number(baseVal)).toFixed(digits));
}

function fmtVal(val, baseVal, diffMode, digits = 1, unit = "") {
  if (!hasNumber(val)) return "—";
  const suffix = unit ? ` <small>${unit}</small>` : "";
  if (!diffMode) return Number(val).toFixed(digits) + suffix;
  const delta = diffValue(val, baseVal, digits);
  if (delta === null) return "—";
  const sign = delta > 0 ? "+" : "";
  const cls = delta === 0 ? "diff-zero" : delta > 0 ? "diff-pos" : "diff-neg";
  return `<span class="${cls}">${sign}${delta.toFixed(digits)}</span>${suffix}`;
}

function fmtSvg(val, baseVal, diffMode, digits = 1) {
  if (!hasNumber(val)) return "—";
  if (!diffMode) return Number(val).toFixed(digits);
  const delta = diffValue(val, baseVal, digits);
  return delta === null ? "—" : (delta > 0 ? "+" : "") + delta.toFixed(digits);
}

function diffColor(val, baseVal, diffMode, fallback = "#0f172a") {
  if (!diffMode) return fallback;
  if (!hasNumber(val) || !hasNumber(baseVal)) return "#64748b";
  const delta = Number(val) - Number(baseVal);
  if (Math.abs(delta) < 0.05) return "#64748b";
  return delta > 0 ? "#dc2626" : "#0284c7";
}

export function renderKassim2DSchematic(container, st, wth, hwCfg, baseline = null, diffMode = false) {
  if (!container || !st || !st.fluxes) return;
  const f = st.fluxes;
  const bf = baseline?.fluxes || null;
  const bs = baseline?.st || null;
  const bw = baseline?.wth || null;
  const isDiff = Boolean(diffMode);

  const sunElev = wth?.sun?.elevationDeg ?? 0;
  const isNight = sunElev < 0;
  const skyTop = isNight ? "#0f172a" : wth.cloud > 0.65 ? "#94a3b8" : "#60a5fa";
  const skyBot = isNight ? "#1e293b" : wth.cloud > 0.65 ? "#cbd5e1" : "#dbeafe";
  const leePct = Math.round(st.ventLee || 0);
  const windPct = Math.round(st.ventWind || 0);
  const esPct = Math.round(st.es || 0);
  const bsPct = Math.round(st.bs || 0);
  const ledPct = Math.round(st.led || 0);
  const whitewash = Math.round(hwCfg?.whitewashPct || 0);
  const coverLabel = {
    single_glass: "单层玻璃",
    double_glass: "双层中空玻璃",
    poly_film: "PO 农膜",
    pc_sheet: "PC 阳光板",
  }[hwCfg?.coverMaterial] || "单层玻璃";
  const arLabel = hwCfg?.arCoating === "double" ? "双面AR" : hwCfg?.arCoating === "single" ? "单面AR" : "无镀膜";

  // Dynamic roof glass opacity/tint for whitewash & condensation
  const roofStroke = whitewash > 5 ? "#e2e8f0" : "#334155";
  const roofFill = whitewash > 5
    ? `rgba(255,255,255,${(0.25 + whitewash / 100 * 0.7).toFixed(2)})`
    : f.roofWet ? "rgba(186,230,253,0.45)" : "rgba(224,242,254,0.22)";

  const layerRows = (f.canopyLayers || []).map((ly, i) => {
    const bly = bf?.canopyLayers?.[i];
    const y = 398 + i * 26;
    return `
      <rect x="308" y="${y - 16}" width="388" height="22" rx="4" fill="${i % 2 === 0 ? "rgba(255,255,255,0.92)" : "rgba(241,245,249,0.92)"}" stroke="#cbd5e1" stroke-width="0.8"/>
      <text x="316" y="${y}" font-size="11" font-weight="700" fill="#15803d">${ly.name}</text>
      <text x="368" y="${y}" font-size="11" font-family="monospace" font-weight="700" fill="${diffColor(ly.tLeafC, bly?.tLeafC, isDiff)}" text-anchor="end">${fmtSvg(ly.tLeafC, bly?.tLeafC, isDiff, 1)}</text>
      <text x="430" y="${y}" font-size="11" font-family="monospace" font-weight="700" fill="${diffColor(ly.par, bly?.par, isDiff)}" text-anchor="end">${fmtSvg(ly.par, bly?.par, isDiff, 0)}</text>
      <text x="492" y="${y}" font-size="11" font-family="monospace" font-weight="700" fill="${diffColor(ly.trGm2h, bly?.trGm2h, isDiff)}" text-anchor="end">${fmtSvg(ly.trGm2h, bly?.trGm2h, isDiff, 1)}</text>
      <text x="554" y="${y}" font-size="11" font-family="monospace" font-weight="700" fill="${diffColor(ly.latentWm2, bly?.latentWm2, isDiff)}" text-anchor="end">${fmtSvg(ly.latentWm2, bly?.latentWm2, isDiff, 1)}</text>
      <text x="614" y="${y}" font-size="11" font-family="monospace" font-weight="700" fill="${diffColor(ly.vpdKpa, bly?.vpdKpa, isDiff)}" text-anchor="end">${fmtSvg(ly.vpdKpa, bly?.vpdKpa, isDiff, 2)}</text>
      <text x="646" y="${y}" font-size="10.5" font-weight="700" fill="${ly.wet ? "#0284c7" : "#64748b"}" text-anchor="middle">${ly.wet ? "湿润" : "干燥"}</text>
      <text x="690" y="${y}" font-size="11" font-family="monospace" font-weight="700" fill="${diffColor(ly.grossPhotGm2h, bly?.grossPhotGm2h, isDiff)}" text-anchor="end">${fmtSvg(ly.grossPhotGm2h, bly?.grossPhotGm2h, isDiff, 2)}</text>
    `;
  }).join("");

  // Screen fill width in schematic
  const esW = (esPct / 100) * 696;
  const bsW = (bsPct / 100) * 696;
  const pipeHeatGlow = Math.min(1, (f.qPipeWm2 || 0) / 80);
  const pipeCol = pipeHeatGlow > 0.08 ? `rgb(${Math.round(140 + 115 * pipeHeatGlow)}, ${Math.round(90 - 40 * pipeHeatGlow)}, 55)` : "#64748b";

  container.innerHTML = `
  <svg viewBox="0 0 1000 620" width="100%" height="100%" preserveAspectRatio="xMidYMid meet" style="display:block; background:#e2e8f0;">
    <defs>
      <linearGradient id="kSky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="${skyTop}"/>
        <stop offset="100%" stop-color="${skyBot}"/>
      </linearGradient>
      <linearGradient id="kInside" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#f8fafc"/>
        <stop offset="100%" stop-color="#eef5f0"/>
      </linearGradient>
      <linearGradient id="kFloor" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#475569"/>
        <stop offset="100%" stop-color="#1e293b"/>
      </linearGradient>
    </defs>

    <!-- Sky Background -->
    <rect x="0" y="0" width="1000" height="235" fill="url(#kSky)"/>
    <!-- Greenhouse Interior -->
    <polygon points="150,235 325,152 500,235 675,152 850,235 850,555 150,555" fill="url(#kInside)"/>
    <!-- Exterior ground sides -->
    <rect x="0" y="235" width="150" height="320" fill="#cbd5e1"/>
    <rect x="850" y="235" width="150" height="320" fill="#cbd5e1"/>
    <!-- Concrete Floor -->
    <rect x="0" y="555" width="1000" height="65" fill="url(#kFloor)"/>

    <!-- Venlo Roof Glazing & Structural Trusses -->
    <polygon points="150,235 325,152 500,235" fill="${roofFill}" stroke="${roofStroke}" stroke-width="3.5"/>
    <polygon points="500,235 675,152 850,235" fill="${roofFill}" stroke="${roofStroke}" stroke-width="3.5"/>
    <line x1="150" y1="235" x2="150" y2="555" stroke="#475569" stroke-width="4"/>
    <line x1="850" y1="235" x2="850" y2="555" stroke="#475569" stroke-width="4"/>
    <!-- Lattice Truss Beam -->
    <rect x="152" y="235" width="696" height="22" fill="rgba(148,163,184,0.22)" stroke="#64748b" stroke-width="1.2"/>
    <path d="M152 257 L176 235 L200 257 L224 235 L248 257 L272 235 L296 257 L320 235 L344 257 L368 235 L392 257 L416 235 L440 257 L464 235 L488 257 L512 235 L536 257 L560 235 L584 257 L608 235 L632 257 L656 235 L680 257 L704 235 L728 257 L752 235 L776 257 L800 235 L824 257 L848 235" fill="none" stroke="#94a3b8" stroke-width="1"/>

    <!-- Hinged Vents Visual -->
    ${leePct > 1 ? `<line x1="325" y1="152" x2="${325 + 48}" y2="${152 + 22 - leePct * 0.25}" stroke="#0284c7" stroke-width="4.5" stroke-linecap="round"/>` : ""}
    ${windPct > 1 ? `<line x1="675" y1="152" x2="${675 - 48}" y2="${152 + 22 - windPct * 0.25}" stroke="#38bdf8" stroke-width="4.5" stroke-linecap="round"/>` : ""}

    <!-- Dual Screens Visual -->
    ${esW > 4 ? `<rect x="152" y="260" width="${esW.toFixed(0)}" height="6" fill="rgba(148,163,184,0.85)" rx="2"/>` : ""}
    ${bsW > 4 ? `<rect x="152" y="269" width="${bsW.toFixed(0)}" height="6" fill="rgba(30,41,59,0.9)" rx="2"/>` : ""}

    <!-- Top LED Fixtures & Glow -->
    ${ledPct >= 10 ? `
      <rect x="240" y="280" width="120" height="7" rx="3" fill="#a855f7"/>
      <rect x="440" y="280" width="120" height="7" rx="3" fill="#a855f7"/>
      <rect x="640" y="280" width="120" height="7" rx="3" fill="#a855f7"/>
      <polygon points="240,287 360,287 400,365 200,365" fill="rgba(192,132,252,0.16)"/>
      <polygon points="440,287 560,287 600,365 400,365" fill="rgba(192,132,252,0.16)"/>
      <polygon points="640,287 760,287 800,365 600,365" fill="rgba(192,132,252,0.16)"/>
    ` : ""}

    <!-- Inter-Lighting Glow (when installed & active) -->
    ${f.interLightActive ? `
      <rect x="305" y="425" width="390" height="5" rx="2.5" fill="#e879f9" opacity="0.9"/>
      <rect x="305" y="421" width="390" height="13" rx="6" fill="rgba(232,121,249,0.22)"/>
    ` : ""}

    <!-- Forced Ventilation Fan Icon on Right Gable -->
    ${(f.forcedVentM3M2H || 0) > 0.1 ? `
      <circle cx="850" cy="335" r="18" fill="#0ea5e9" stroke="#fff" stroke-width="2.5"/>
      <text x="850" y="340" font-size="14" font-weight="800" fill="#fff" text-anchor="middle">✳</text>
      <text x="850" y="366" font-size="10" font-weight="700" fill="#0369a1" text-anchor="middle">风机 ${f.forcedVentM3M2H} m³/m²h</text>
    ` : ""}

    <!-- Stylized 3-Row Canopy Silhouette -->
    <g opacity="0.22">
      <ellipse cx="360" cy="430" rx="52" ry="72" fill="#16a34a"/>
      <ellipse cx="500" cy="430" rx="56" ry="74" fill="#15803d"/>
      <ellipse cx="640" cy="430" rx="52" ry="72" fill="#16a34a"/>
    </g>

    <!-- Heating Pipes at Floor -->
    <circle cx="430" cy="540" r="10" fill="${pipeCol}" stroke="#1e293b" stroke-width="2"/>
    <circle cx="570" cy="540" r="10" fill="${pipeCol}" stroke="#1e293b" stroke-width="2"/>

    <!-- ========= TOP ROW TELEMETRY CARDS ========= -->
    <!-- 1. Solar & Astro -->
    <g transform="translate(14, 12)">
      <rect width="198" height="106" rx="8" fill="rgba(255,255,255,0.92)" stroke="#cbd5e1"/>
      <text x="10" y="18" font-size="11.5" font-weight="800" fill="#0f172a">☀️ 太阳辐射与天文</text>
      <text x="10" y="38" font-size="11" fill="#475569">总辐射</text>
      <text x="188" y="38" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(wth.rad, bw?.rad, isDiff)}" text-anchor="end">${fmtSvg(wth.rad, bw?.rad, isDiff, 0)} W/m²</text>
      <text x="10" y="56" font-size="11" fill="#475569">室外 PAR</text>
      <text x="188" y="56" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(wth.parOut, bw?.parOut, isDiff)}" text-anchor="end">${fmtSvg(wth.parOut, bw?.parOut, isDiff, 0)} μmol</text>
      <text x="10" y="74" font-size="11" fill="#475569">太阳高度角</text>
      <text x="188" y="74" font-size="11.5" font-family="monospace" font-weight="700" fill="#0f172a" text-anchor="end">${sunElev.toFixed(1)}°</text>
      <text x="10" y="92" font-size="11" fill="#475569">天空辐射温 T_sky</text>
      <text x="188" y="92" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.tSkyC, bf?.tSkyC, isDiff, "#0284c7")}" text-anchor="end">${fmtSvg(f.tSkyC, bf?.tSkyC, isDiff, 1)} °C</text>
    </g>

    <!-- 2. Ventilation Fluxes -->
    <g transform="translate(556, 12)">
      <rect width="218" height="106" rx="8" fill="rgba(255,255,255,0.92)" stroke="#cbd5e1"/>
      <text x="10" y="18" font-size="11.5" font-weight="800" fill="#0369a1">💨 通风与换气通量</text>
      <text x="10" y="36" font-size="11" fill="#475569">换气流量 (背${leePct}%/迎${windPct}%)</text>
      <text x="208" y="36" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.ventFlowM3M2h, bf?.ventFlowM3M2h, isDiff)}" text-anchor="end">${fmtSvg(f.ventFlowM3M2h, bf?.ventFlowM3M2h, isDiff, 1)} m³/m²h</text>
      <text x="10" y="54" font-size="11" fill="#475569">通风显热损失</text>
      <text x="208" y="54" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.qVentSensWm2, bf?.qVentSensWm2, isDiff)}" text-anchor="end">${fmtSvg(f.qVentSensWm2, bf?.qVentSensWm2, isDiff, 1)} W/m²</text>
      <text x="10" y="72" font-size="11" fill="#475569">通风排湿 / 潜热</text>
      <text x="208" y="72" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.ventMoistGm2h, bf?.ventMoistGm2h, isDiff)}" text-anchor="end">${fmtSvg(f.ventMoistGm2h, bf?.ventMoistGm2h, isDiff, 1)} g · ${fmtSvg(f.qVentLatWm2, bf?.qVentLatWm2, isDiff, 1)} W</text>
      <text x="10" y="90" font-size="11" fill="#475569">CO₂ 通风损失</text>
      <text x="208" y="90" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.co2VentLossGm2h, bf?.co2VentLossGm2h, isDiff)}" text-anchor="end">${fmtSvg(f.co2VentLossGm2h, bf?.co2VentLossGm2h, isDiff, 2)} g/m²h</text>
    </g>

    <!-- 3. Outside Air -->
    <g transform="translate(786, 12)">
      <rect width="200" height="106" rx="8" fill="rgba(255,255,255,0.92)" stroke="#cbd5e1"/>
      <text x="10" y="18" font-size="11.5" font-weight="800" fill="#0f172a">🌤️ 室外空气</text>
      <text x="10" y="36" font-size="11" fill="#475569">气温 / 湿度</text>
      <text x="190" y="36" font-size="11.5" font-family="monospace" font-weight="700" fill="#0f172a" text-anchor="end">${wth.tOut.toFixed(1)}°C · ${wth.rhOut.toFixed(0)}%</text>
      <text x="10" y="54" font-size="11" fill="#475569">绝对湿度</text>
      <text x="190" y="54" font-size="11.5" font-family="monospace" font-weight="700" fill="#0f172a" text-anchor="end">${f.ahOutGm3.toFixed(1)} g/m³</text>
      <text x="10" y="72" font-size="11" fill="#475569">室外风速</text>
      <text x="190" y="72" font-size="11.5" font-family="monospace" font-weight="700" fill="#0f172a" text-anchor="end">${wth.wind.toFixed(1)} m/s</text>
      <text x="10" y="90" font-size="11" fill="#475569">室外焓值</text>
      <text x="190" y="90" font-size="11.5" font-family="monospace" font-weight="700" fill="#0f172a" text-anchor="end">${f.enthalpyOutKjKg.toFixed(1)} kJ/kg</text>
    </g>

    <!-- ========= COVER & SCREEN NODE (LEFT ROOF) ========= -->
    <g transform="translate(14, 132)">
      <rect width="224" height="142" rx="8" fill="rgba(255,255,255,0.94)" stroke="${f.roofWet ? "#0284c7" : "#cbd5e1"}" stroke-width="${f.roofWet ? 2 : 1}"/>
      <text x="10" y="18" font-size="11.5" font-weight="800" fill="#0f172a">🪟 屋面覆盖 (${coverLabel})</text>
      <text x="10" y="36" font-size="10.5" fill="#64748b">${arLabel} · 刷白 ${whitewash}% · 幕 ${esPct}%/${bsPct}%</text>
      <text x="10" y="54" font-size="11" fill="#475569">屋面温度 T_cover</text>
      <text x="214" y="54" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.tCoverC, bf?.tCoverC, isDiff)}" text-anchor="end">${fmtSvg(f.tCoverC, bf?.tCoverC, isDiff, 1)} °C</text>
      <text x="10" y="72" font-size="11" fill="#475569">长波辐射 / 对流热损</text>
      <text x="214" y="72" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.qCovLwWm2 + f.qCovConvWm2, bf ? bf.qCovLwWm2 + bf.qCovConvWm2 : null, isDiff)}" text-anchor="end">${fmtSvg(f.qCovLwWm2, bf?.qCovLwWm2, isDiff, 0)} / ${fmtSvg(f.qCovConvWm2, bf?.qCovConvWm2, isDiff, 0)} W</text>
      <text x="10" y="90" font-size="11" fill="#475569">综合传热 U-value</text>
      <text x="214" y="90" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.uEffWm2K, bf?.uEffWm2K, isDiff)}" text-anchor="end">${fmtSvg(f.uEffWm2K, bf?.uEffWm2K, isDiff, 2)} W/m²K</text>
      <text x="10" y="108" font-size="11" fill="#475569">PAR 有效透光率</text>
      <text x="214" y="108" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.trParPct, bf?.trParPct, isDiff)}" text-anchor="end">${fmtSvg(f.trParPct, bf?.trParPct, isDiff, 1)} %</text>
      <text x="10" y="128" font-size="11" font-weight="700" fill="${f.roofWet ? "#0284c7" : "#475569"}">屋面结露 (${f.roofWet ? "湿润" : "干燥"})</text>
      <text x="214" y="128" font-size="11.5" font-family="monospace" font-weight="800" fill="${diffColor(f.roofCondGm2h, bf?.roofCondGm2h, isDiff, f.roofWet ? "#0284c7" : "#64748b")}" text-anchor="end">${fmtSvg(f.roofCondGm2h, bf?.roofCondGm2h, isDiff, 1)} g/m²h</text>
    </g>

    <!-- ========= CROP SUMMARY CARD (LEFT INSIDE) ========= -->
    <g transform="translate(14, 300)">
      <rect width="224" height="138" rx="8" fill="rgba(255,255,255,0.94)" stroke="${f.leafWet ? "#dc2626" : "#86efac"}" stroke-width="${f.leafWet ? 2 : 1.2}"/>
      <text x="10" y="18" font-size="11.5" font-weight="800" fill="#15803d">🌿 作物冠层 (LAI ${st.lai.toFixed(2)})</text>
      <text x="10" y="38" font-size="11" fill="#475569">冠层叶温 T_leaf</text>
      <text x="214" y="38" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.tLeafC, bf?.tLeafC, isDiff)}" text-anchor="end">${fmtSvg(f.tLeafC, bf?.tLeafC, isDiff, 1)} °C</text>
      <text x="10" y="56" font-size="11" fill="#475569">吸收短波 / LED 热</text>
      <text x="214" y="56" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.cropSwrAbsWm2, bf?.cropSwrAbsWm2, isDiff)}" text-anchor="end">${fmtSvg(f.cropSwrAbsWm2, bf?.cropSwrAbsWm2, isDiff, 1)} / ${fmtSvg(f.qLedWm2, bf?.qLedWm2, isDiff, 0)} W</text>
      <text x="10" y="74" font-size="11" fill="#475569">作物蒸腾</text>
      <text x="214" y="74" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.trGm2h, bf?.trGm2h, isDiff)}" text-anchor="end">${fmtSvg(f.trGm2h, bf?.trGm2h, isDiff, 1)} g/m²h</text>
      <text x="10" y="92" font-size="11" fill="#475569">总光合 / 净光合</text>
      <text x="214" y="92" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.co2UptakeGm2h, bf?.co2UptakeGm2h, isDiff, "#15803d")}" text-anchor="end">${fmtSvg(f.grossPhotGm2h, bf?.grossPhotGm2h, isDiff, 2)} / ${fmtSvg(f.co2UptakeGm2h, bf?.co2UptakeGm2h, isDiff, 2)} g</text>
      <text x="10" y="112" font-size="11" font-weight="700" fill="${f.leafWet ? "#dc2626" : "#15803d"}">叶片结露风险</text>
      <text x="214" y="112" font-size="11.5" font-weight="800" fill="${f.leafWet ? "#dc2626" : "#15803d"}" text-anchor="end">${f.leafWet ? "⚠️ 易结露(防灰霉)" : "✓ 干燥安全"}</text>
    </g>

    <!-- Non-plant evaporation is a separate source, not a canopy layer. -->
    <g transform="translate(14, 464)">
      <rect width="224" height="63" rx="8" fill="rgba(255,255,255,0.94)" stroke="#bae6fd"/>
      <text x="10" y="17" font-size="11.5" font-weight="800" fill="#0369a1">非作物水汽来源</text>
      <text x="10" y="37" font-size="11" fill="#475569">水培水面蒸发</text>
      <text x="214" y="37" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.hydroEvapGm2h, bf?.hydroEvapGm2h, isDiff)}" text-anchor="end">${fmtSvg(f.hydroEvapGm2h, bf?.hydroEvapGm2h, isDiff, 1)} g/(m²·h)</text>
      <text x="10" y="53" font-size="10.5" fill="#475569">蒸腾＋蒸发合计潜热</text>
      <text x="214" y="53" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.qLatCropWm2, bf?.qLatCropWm2, isDiff)}" text-anchor="end">${fmtSvg(f.qLatCropWm2, bf?.qLatCropWm2, isDiff, 1)} W/m²</text>
    </g>

    <!-- ========= 3-LAYER CANOPY TABLE (CENTER) ========= -->
    <g>
      <rect x="302" y="346" width="400" height="122" rx="8" fill="rgba(255,255,255,0.88)" stroke="#94a3b8"/>
      <text x="502" y="364" font-size="11.5" font-weight="800" fill="#14532d" text-anchor="middle">冠层垂直分层估算 (PAR ${fmtSvg(st.par, bs?.par, isDiff, 0)} μmol${f.interParNow > 0 ? ` · 株间+${f.interParNow}` : ""})</text>
      <text x="368" y="378" font-size="9.5" fill="#64748b" text-anchor="end">叶温°C</text>
      <text x="430" y="378" font-size="9.5" fill="#64748b" text-anchor="end">PAR</text>
      <text x="492" y="378" font-size="9.5" fill="#64748b" text-anchor="end">蒸腾 g/(m²·h)</text>
      <text x="554" y="378" font-size="9.5" fill="#64748b" text-anchor="end">潜热 W/m²</text>
      <text x="614" y="378" font-size="9.5" fill="#64748b" text-anchor="end">VPD</text>
      <text x="646" y="378" font-size="9.5" fill="#64748b" text-anchor="middle">叶面</text>
      <text x="690" y="378" font-size="9.5" fill="#64748b" text-anchor="end">光合 g/(m²·h)</text>
      ${layerRows}
    </g>

    <!-- ========= INDOOR AIR PSYCHROMETRICS (RIGHT INSIDE) ========= -->
    <g transform="translate(766, 300)">
      <rect width="220" height="170" rx="8" fill="rgba(255,255,255,0.94)" stroke="#cbd5e1"/>
      <text x="10" y="18" font-size="11.5" font-weight="800" fill="#0f172a">🌡️ 室内空气与湿空气参数</text>
      <text x="10" y="38" font-size="11" fill="#475569">室内气温</text>
      <text x="210" y="38" font-size="12" font-family="monospace" font-weight="800" fill="${diffColor(st.t, bs?.t, isDiff, "#15803d")}" text-anchor="end">${fmtSvg(st.t, bs?.t, isDiff, 1)} °C</text>
      <text x="10" y="56" font-size="11" fill="#475569">相对湿度 RH</text>
      <text x="210" y="56" font-size="12" font-family="monospace" font-weight="800" fill="${diffColor(st.rh, bs?.rh, isDiff, "#0284c7")}" text-anchor="end">${fmtSvg(st.rh, bs?.rh, isDiff, 1)} %</text>
      <text x="10" y="74" font-size="11" fill="#475569">绝对湿度 / VD</text>
      <text x="210" y="74" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.ahInGm3, bf?.ahInGm3, isDiff)}" text-anchor="end">${fmtSvg(f.ahInGm3, bf?.ahInGm3, isDiff, 1)} / ${fmtSvg(f.vdGm3, bf?.vdGm3, isDiff, 1)} g/m³</text>
      <text x="10" y="92" font-size="11" fill="#475569">露点温度 T_dew</text>
      <text x="210" y="92" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.tDewC, bf?.tDewC, isDiff, "#0369a1")}" text-anchor="end">${fmtSvg(f.tDewC, bf?.tDewC, isDiff, 1)} °C</text>
      <text x="10" y="110" font-size="11" fill="#475569">CO₂ 浓度</text>
      <text x="210" y="110" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(st.co2, bs?.co2, isDiff, "#b45309")}" text-anchor="end">${fmtSvg(st.co2, bs?.co2, isDiff, 0)} ppm</text>
      <text x="10" y="128" font-size="11" fill="#475569">室内空气焓值</text>
      <text x="210" y="128" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.enthalpyInKjKg, bf?.enthalpyInKjKg, isDiff)}" text-anchor="end">${fmtSvg(f.enthalpyInKjKg, bf?.enthalpyInKjKg, isDiff, 1)} kJ/kg</text>
      <text x="10" y="148" font-size="11" fill="#475569">冠层 VPD</text>
      <text x="210" y="148" font-size="11.5" font-family="monospace" font-weight="700" fill="${diffColor(f.vpdKpa, bf?.vpdKpa, isDiff)}" text-anchor="end">${fmtSvg(f.vpdKpa, bf?.vpdKpa, isDiff, 2)} kPa</text>
    </g>

    <!-- ========= BOTTOM ROW: CO2 SUPPLY | HEATING PIPES | FLOOR ========= -->
    <g transform="translate(14, 562)">
      <rect width="230" height="46" rx="7" fill="rgba(255,255,255,0.95)"/>
      <text x="10" y="18" font-size="11" font-weight="700" fill="#b45309">CO₂ 实时施用</text>
      <text x="220" y="36" font-size="13" font-family="monospace" font-weight="800" fill="${diffColor(f.co2SupplyGm2h, bf?.co2SupplyGm2h, isDiff, "#b45309")}" text-anchor="end">${fmtSvg(f.co2SupplyGm2h, bf?.co2SupplyGm2h, isDiff, 2)} g/m²h</text>
    </g>

    <g transform="translate(360, 562)">
      <rect width="280" height="46" rx="7" fill="rgba(255,255,255,0.95)"/>
      <text x="10" y="17" font-size="11" font-weight="700" fill="#ea580c">🔥 加热管道 (供水 / 回水)</text>
      <text x="10" y="36" font-size="12" font-family="monospace" font-weight="800" fill="${diffColor(f.pipeSupplyC, bf?.pipeSupplyC, isDiff, "#ea580c")}">${fmtSvg(f.pipeSupplyC, bf?.pipeSupplyC, isDiff, 1)}° / ${fmtSvg(f.pipeReturnC, bf?.pipeReturnC, isDiff, 1)}°C</text>
      <text x="270" y="36" font-size="13" font-family="monospace" font-weight="800" fill="${diffColor(f.qPipeWm2, bf?.qPipeWm2, isDiff, "#ea580c")}" text-anchor="end">${fmtSvg(f.qPipeWm2, bf?.qPipeWm2, isDiff, 1)} W/m²</text>
    </g>

    <g transform="translate(756, 562)">
      <rect width="230" height="46" rx="7" fill="rgba(255,255,255,0.95)"/>
      <text x="10" y="17" font-size="11" font-weight="700" fill="#334155">🧱 蓄热地坪</text>
      <text x="10" y="36" font-size="12" font-family="monospace" font-weight="700" fill="${diffColor(f.tFloorC, bf?.tFloorC, isDiff)}">${fmtSvg(f.tFloorC, bf?.tFloorC, isDiff, 1)} °C</text>
      <text x="220" y="36" font-size="12" font-family="monospace" font-weight="700" fill="${diffColor(f.qFloorWm2, bf?.qFloorWm2, isDiff)}" text-anchor="end">换热 ${fmtSvg(f.qFloorWm2, bf?.qFloorWm2, isDiff, 1)} W/m²</text>
    </g>

    ${isDiff ? `
      <rect x="255" y="12" width="286" height="32" rx="16" fill="#0f172a" opacity="0.92"/>
      <text x="398" y="32" font-size="11.5" font-weight="700" fill="#fde047" text-anchor="middle">同一时刻单步 Δ（B − A）；图形为 B</text>
    ` : ""}
  </svg>`;
}

const ROOF_ICON_SVG = `<svg width="13" height="13" viewBox="0 0 16 16" style="vertical-align:-2px;margin-right:3px;"><path d="M1.5 7.5L8 2l6.5 5.5M3 7.5v6h10v-6M8 2v11.5M3 10.5h10" fill="none" stroke="#0369a1" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>`;

export function render3DFluxOverlay(container, st, wth, baseline = null, diffMode = false, cumCur = null, cumBase = null) {
  if (!container || !st || !st.fluxes) return;
  const en = isEn();
  const f = st.fluxes;
  const bf = baseline?.fluxes || null;
  const isDiff = Boolean(diffMode);
  const cDiff = Boolean(diffMode && cumBase && cumCur);

  const cumHtml = diffMode && !cDiff ? `
    <div class="flux-cum-bar" style="max-width:calc(100% - 24px);flex-wrap:wrap;justify-content:center;gap:4px 14px;">
      <span class="fc-tag">${en ? "Cycle A/B" : "全周期 A/B"}</span><span>${en ? "Pending matched run" : "暂无同条件结果"}</span>
    </div>` : cumCur ? `
    <div class="flux-cum-bar" style="max-width:calc(100% - 24px);flex-wrap:wrap;justify-content:center;gap:4px 14px;">
      <span class="fc-tag">${cDiff ? (en ? "Cycle Δ (B−A)" : "全周期 Δ (B−A)") : (en ? "Full-Cycle Est." : "全周期预测")}</span>
      <span>${en ? "Heat" : "供热"} <b>${fmtVal(cumCur.heatKwhM2, cumBase?.heatKwhM2, cDiff, 1, "kWh/m²")}</b></span>
      <span>${en ? "Total Elec" : "总电耗"} <b>${fmtVal(cumCur.totalElecKwhM2, cumBase?.totalElecKwhM2, cDiff, 1, "kWh/m²")}</b></span>
      <span>${en ? "Est. Yield" : "估算产量"} <b>${fmtVal(cumCur.yieldKgM2, cumBase?.yieldKgM2, cDiff, 2, "kg/m²")}</b></span>
      <span title="${en ? "Est. revenue minus heating, electricity & CO₂ cost (excludes labor/CapEx)" : "模型估算产值减供热、电力与 CO₂ 成本；未扣人工、种苗、折旧等，不是利润"}">${en ? "Rev − Energy/CO₂" : "产值减能源与 CO₂ 成本"} <small>${en ? "(gross)" : "（非利润）"}</small> <b>${fmtVal(cumCur.netReturnEurM2, cumBase?.netReturnEurM2, cDiff, 2, "€/m²")}</b></span>
    </div>
  ` : "";

  container.innerHTML = `
    <div class="flux-badge" style="top:13%; left:44%; transform:translateX(-50%); border-color:${f.roofWet ? "#0284c7" : "#94a3b8"};">
      <div class="fb-title">${ROOF_ICON_SVG}${en ? "Cover" : "屋面"} ${fmtVal(f.tCoverC, bf?.tCoverC, isDiff, 1, "°C")} · U=${fmtVal(f.uEffWm2K, bf?.uEffWm2K, isDiff, 2)}</div>
      <div class="fb-sub">${en ? "LW" : "长波"} ${fmtVal(f.qCovLwWm2, bf?.qCovLwWm2, isDiff, 0, "W/m²")} · ${en ? "Conv" : "对流"} ${fmtVal(f.qCovConvWm2, bf?.qCovConvWm2, isDiff, 0, "W/m²")} · ${en ? "Cond" : "结露"} ${fmtVal(f.roofCondGm2h, bf?.roofCondGm2h, isDiff, 1, "g/(m²·h)")} ${f.roofWet ? "💧" : ""}</div>
    </div>
    <div class="flux-badge" style="top:34%; left:18%;">
      <div class="fb-title">☀️ ${en ? "Solar Gain" : "太阳得热"} ${fmtVal(f.qSunWm2, bf?.qSunWm2, isDiff, 0, "W/m²")}</div>
      <div class="fb-sub">${en ? "LED Heat" : "LED 显热"} ${fmtVal(f.qLedWm2, bf?.qLedWm2, isDiff, 0, "W/m²")} · ${en ? "PAR τ" : "透光"} ${fmtVal(f.trParPct, bf?.trParPct, isDiff, 1, "%")}</div>
    </div>
    <div class="flux-badge" style="top:34%; right:20%;">
      <div class="fb-title">💨 ${en ? "Ventilation" : "通风"} ${fmtVal(f.ventFlowM3M2h, bf?.ventFlowM3M2h, isDiff, 1, "m³/m²h")}</div>
      <div class="fb-sub">${en ? "Sens" : "显热"} ${fmtVal(f.qVentSensWm2, bf?.qVentSensWm2, isDiff, 0, "W/m²")} · ${en ? "Lat" : "潜热"} ${fmtVal(f.qVentLatWm2, bf?.qVentLatWm2, isDiff, 0, "W/m²")}</div>
    </div>
    <div class="flux-badge" style="bottom:23%; left:clamp(9%, calc(40% - 168px), 22%); border-color:${f.leafWet ? "#dc2626" : "#22c55e"};">
      <div class="fb-title">🌿 ${en ? "Leaf" : "叶温"} ${fmtVal(f.tLeafC, bf?.tLeafC, isDiff, 1, "°C")} · ${en ? "Dew" : "露点"} ${fmtVal(f.tDewC, bf?.tDewC, isDiff, 1, "°C")} ${f.leafWet ? "⚠️" : ""}</div>
      <div class="fb-sub">${en ? "Transpiration" : "作物蒸腾"} ${fmtVal(f.trGm2h, bf?.trGm2h, isDiff, 1, "g/(m²·h)")}</div>
      <div class="fb-sub">${en ? "CO₂ Uptake" : "CO₂ 吸收"} ${fmtVal(f.co2UptakeGm2h, bf?.co2UptakeGm2h, isDiff, 2, "g/(m²·h)")}</div>
    </div>
    <div class="flux-badge" style="bottom:23%; right:clamp(4%, calc(13% - 51px), 9%); border-color:#7dd3fc;">
      <div class="fb-title">${en ? "Hydro Evap" : "水培水面蒸发"} ${fmtVal(f.hydroEvapGm2h, bf?.hydroEvapGm2h, isDiff, 1, "g/(m²·h)")}</div>
      <div class="fb-sub">${en ? "Total Latent" : "蒸腾＋蒸发潜热"} ${fmtVal(f.qLatCropWm2, bf?.qLatCropWm2, isDiff, 0, "W/m²")}</div>
    </div>
    <div class="flux-badge" style="bottom:14%; left:50%; transform:translateX(-50%); border-color:#f97316;">
      <div class="fb-title">🔥 ${en ? "Pipe" : "管温"} ${fmtVal(f.pipeSupplyC, bf?.pipeSupplyC, isDiff, 1)}/${fmtVal(f.pipeReturnC, bf?.pipeReturnC, isDiff, 1, "°C")} · ${en ? "Heat" : "供热"} ${fmtVal(f.qPipeWm2, bf?.qPipeWm2, isDiff, 1, "W/m²")}</div>
      <div class="fb-sub">${en ? "Floor" : "地坪"} ${fmtVal(f.tFloorC, bf?.tFloorC, isDiff, 1, "°C")} · ${en ? "Enthalpy" : "焓值"} ${fmtVal(f.enthalpyInKjKg, bf?.enthalpyInKjKg, isDiff, 1, "kJ/kg")}</div>
    </div>
    ${cumHtml}
  `;
}
