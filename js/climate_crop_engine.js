/**
 * Dynamic Greenhouse Climate, CO2, Crop Growth & Yield Simulation Engine
 * Supports multi-region astronomical solar geometry, date/duration selection,
 * multi-strategy climate control, and full-cycle tomato growth & resource accounting.
 */

export const REGIONS = {
  wageningen: {
    name: "荷兰 · 瓦赫宁根",
    lat: 52.0,
    lon: 5.7,
    tMean: 10.5,
    tAmp: 8.0,
    tDiurnal: 6.5,
    rhBase: 81.0,
    cloudBase: 0.42,
    windBase: 4.0,
  },
  beijing: {
    name: "中国 · 北京",
    lat: 39.9,
    lon: 116.4,
    tMean: 12.8,
    tAmp: 15.0,
    tDiurnal: 10.0,
    rhBase: 55.0,
    cloudBase: 0.25,
    windBase: 3.4,
  },
  shanghai: {
    name: "中国 · 上海",
    lat: 31.2,
    lon: 121.5,
    tMean: 16.5,
    tAmp: 12.0,
    tDiurnal: 6.8,
    rhBase: 76.0,
    cloudBase: 0.40,
    windBase: 3.6,
  },
  kunming: {
    name: "中国 · 昆明",
    lat: 25.0,
    lon: 102.7,
    tMean: 15.5,
    tAmp: 5.5,
    tDiurnal: 9.5,
    rhBase: 66.0,
    cloudBase: 0.28,
    windBase: 2.8,
  },
  almeria: {
    name: "西班牙 · 阿尔梅里亚",
    lat: 36.8,
    lon: -2.5,
    tMean: 19.2,
    tAmp: 7.5,
    tDiurnal: 7.5,
    rhBase: 64.0,
    cloudBase: 0.16,
    windBase: 4.2,
  },
  leamington: {
    name: "加拿大 · 利明顿",
    lat: 42.0,
    lon: -82.6,
    tMean: 9.8,
    tAmp: 13.5,
    tDiurnal: 8.5,
    rhBase: 72.0,
    cloudBase: 0.36,
    windBase: 4.5,
  },
};

export const STRATEGIES = {
  balanced: {
    name: "平衡稳健策略",
    desc: "兼顾产量与能耗，温湿平滑控制、适度补光与 CO₂ 施肥",
    dayHeatC: 19.5,
    nightHeatC: 17.5,
    ventC: 23.0,
    maxRh: 84,
    co2Target: 750,
    ledMaxPct: 60,
    ledMinRad: 140,
    nightEnergyScreen: 80,
    useBlackout: true,
    minVentLeePct: 2,
    minPipeTempC: 24,
    hdSetpoint: 4.0,
    irrigIntervalMin: 180,
  },
  high_yield: {
    name: "高产强化策略",
    desc: "较高白昼温度、强化 LED 延长补光、高浓度 CO₂ 追肥，追求最高鲜果产量",
    dayHeatC: 21.5,
    nightHeatC: 18.5,
    ventC: 25.0,
    maxRh: 82,
    co2Target: 950,
    ledMaxPct: 100,
    ledMinRad: 260,
    nightEnergyScreen: 70,
    useBlackout: true,
    minVentLeePct: 0,
    minPipeTempC: 28,
    hdSetpoint: 3.5,
    irrigIntervalMin: 120,
  },
  eco_saving: {
    name: "节能低碳策略",
    desc: "保守供热、夜间充分闭合保温幕、减少人工补光与 CO₂ 投入，能耗最低",
    dayHeatC: 17.5,
    nightHeatC: 15.5,
    ventC: 24.5,
    maxRh: 87,
    co2Target: 550,
    ledMaxPct: 20,
    ledMinRad: 60,
    nightEnergyScreen: 95,
    useBlackout: false,
    minVentLeePct: 0,
    minPipeTempC: 0,
    hdSetpoint: 5.5,
    irrigIntervalMin: 240,
  },
  custom: {
    name: "自定义策略",
    desc: "自由调节各项环控设定点，实时测试不同管理方案效果",
    dayHeatC: 19.5,
    nightHeatC: 17.5,
    ventC: 23.0,
    maxRh: 84,
    co2Target: 750,
    ledMaxPct: 60,
    ledMinRad: 140,
    nightEnergyScreen: 80,
    useBlackout: true,
    minVentLeePct: 2,
    minPipeTempC: 24,
    hdSetpoint: 4.0,
    irrigIntervalMin: 180,
  },
};

// Deterministic pseudo-random helper for reproducible weather per region/date
function hash01(seed) {
  const x = Math.sin(seed * 12.9898 + 78.233) * 43758.5453;
  return x - Math.floor(x);
}

export function dayOfYear(dateObj) {
  const start = new Date(Date.UTC(dateObj.getUTCFullYear(), 0, 0));
  return Math.floor((dateObj - start) / 86400000);
}

/**
 * True astronomical solar position (elevation & azimuth in radians).
 * Azimuth: 0 = South, -PI/2 = East, +PI/2 = West.
 */
export function solarPosition(latDeg, doy, localHour) {
  const rad = Math.PI / 180;
  const lat = latDeg * rad;
  const decl = 23.44 * rad * Math.sin(((2 * Math.PI) / 365) * (doy - 81));
  const hourAngle = (localHour - 12.0) * 15.0 * rad;
  const sinElev = Math.sin(lat) * Math.sin(decl) + Math.cos(lat) * Math.cos(decl) * Math.cos(hourAngle);
  const elev = Math.asin(Math.max(-1, Math.min(1, sinElev)));
  const cosElev = Math.max(1e-5, Math.cos(elev));
  const sinAz = (Math.cos(decl) * Math.sin(hourAngle)) / cosElev;
  const cosAz = (Math.sin(elev) * Math.sin(lat) - Math.sin(decl)) / (cosElev * Math.max(1e-5, Math.cos(lat)));
  const az = Math.atan2(sinAz, cosAz);
  return { elevation: elev, azimuth: az, elevationDeg: elev / rad, azimuthDeg: az / rad };
}

/**
 * Generate realistic outdoor weather for (regionKey, dateObj, localHour).
 */
export function outdoorWeatherAt(regionKey, dateObj, localHour) {
  const reg = REGIONS[regionKey] || REGIONS.wageningen;
  const year = dateObj.getUTCFullYear();
  const doy = dayOfYear(dateObj);
  const sun = solarPosition(reg.lat, doy, localHour);

  // Smooth multi-day synoptic weather wave (deterministic for year + doy + region)
  const regHash = regionKey.split("").reduce((a, c) => a + c.charCodeAt(0), 0);
  const dayKey = year * 400 + doy + regHash * 17;
  const synTemp = (hash01(Math.floor(dayKey / 3)) - 0.5) * 5.0 + (hash01(dayKey) - 0.5) * 2.5;
  const cloud = Math.max(0.05, Math.min(0.92, reg.cloudBase + (hash01(dayKey + 31) - 0.45) * 0.65 + 0.12 * Math.sin(localHour * 0.5 + doy)));

  // Seasonal & diurnal temperature
  const seasonPhase = ((doy - 108) / 365) * Math.PI * 2; // warmest ~late July (doy ~200)
  const tSeason = reg.tMean + reg.tAmp * Math.sin(seasonPhase);
  const diurnal = -0.5 * reg.tDiurnal * (1.0 - 0.45 * cloud) * Math.cos(((localHour - 3.5) / 24) * Math.PI * 2);
  const tOut = tSeason + synTemp + diurnal;

  // Clear-sky global horizontal radiation * cloud attenuation
  const sinE = Math.max(0, Math.sin(sun.elevation));
  const clearSkyRad = sinE > 0 ? 1020.0 * Math.pow(sinE, 1.15) : 0.0;
  const rad = clearSkyRad * (1.0 - 0.72 * cloud * cloud);

  // Outdoor RH (inversely correlated with diurnal heating + higher on cloudy days)
  const rhOut = Math.max(25, Math.min(98, reg.rhBase + 16 * (cloud - 0.35) - 1.4 * diurnal));

  // Wind speed (m/s)
  const wind = Math.max(0.4, reg.windBase * (0.65 + 0.75 * hash01(dayKey + 97)) + 1.2 * Math.sin((localHour - 8) * 0.26));

  // Weather condition classification (晴天 / 多云 / 阴天 / 雨天)
  let weatherType = "sunny";
  let weatherLabel = "☀️ 晴天";
  let rainIntensity = 0.0;
  if (cloud > 0.72 && rhOut > 76) {
    weatherType = "rainy";
    weatherLabel = "🌧️ 雨天";
    rainIntensity = Math.min(1.0, (cloud - 0.65) * 3.0);
  } else if (cloud > 0.56) {
    weatherType = "overcast";
    weatherLabel = "☁️ 阴天";
  } else if (cloud > 0.28) {
    weatherType = "partly_cloudy";
    weatherLabel = "⛅ 多云";
  }

  const parOut = Math.max(0, rad * 2.05);
  return { tOut, rhOut, rad, parOut, wind, cloud, sun, weatherType, weatherLabel, rainIntensity };
}

// Psychrometrics
const AIR_RHO = 1.2, AIR_CP = 1005.0, LV = 2450000.0, P_ATM = 101325.0;
const G_ACC = 9.81, CD = 0.75, CW = 0.09, HEAT_MAX = 250.0 * 0.95, HEAT_TAU = 900.0;
const CO2_CAP_KG_M2_PPM = 1.8e-6;

export function satPa(t) { return 610.78 * Math.exp((17.2694 * t) / (t + 237.29)); }
export function wFromRh(t, rh) {
  const r = Math.max(0, Math.min(100, rh));
  const vp = (r * 0.01) * satPa(t);
  return (0.62198 * vp) / Math.max(1.0, P_ATM - vp);
}
export function rhFromW(t, w) {
  if (w <= 0) return 0;
  const vp = (P_ATM * w) / (0.62198 + w);
  return Math.max(0, Math.min(100, (100.0 * vp) / satPa(t)));
}
export function vpdKpa(t, w) {
  const vp = w > 0 ? (P_ATM * w) / (0.62198 + w) : 0;
  return Math.max(0, satPa(t) - vp) / 1000.0;
}

export function createInitialState(startDate, regionKey, densityPlantsM2 = 24) {
  const w0 = outdoorWeatherAt(regionKey, startDate, 0);
  const initT = Math.max(17.5, Math.min(21.5, w0.tOut + 6.0));
  const initRh = 76.0;
  const dens = Math.max(10, Math.min(60, densityPlantsM2));
  return {
    elapsedHours: 0,
    t: initT,
    w: wFromRh(initT, initRh),
    rh: initRh,
    co2: 520.0,
    par: 0.0,
    hReq: 0.0,
    pipeTempC: initT,
    es: 0.0,
    bs: 0.0,
    ventLee: 0.0,
    ventWind: 0.0,
    led: 0.0,
    co2DoseRate: 0.0,
    ach: 0.0,
    // Dwarf Tomato crop growth & yield states (compact potted plants on rolling benches)
    densityPlantsM2: dens,
    gdd: 0.0,
    lai: Math.min(0.6, 0.012 * dens),
    plantHeightM: 0.09,
    growthProgress: 0.02,
    stage: "幼苗定植期",
    dryBiomassKgM2: 0.02,
    onPlantFruitKgM2: 0.0,
    harvestedYieldKgM2: 0.0,
    yieldFreshKgM2: 0.0,
    harvestCount: 0,
    // Cumulative resources & quality
    heatMjM2: 0.0,
    ledKwhM2: 0.0,
    co2KgM2: 0.0,
    totalSteps: 0,
    inBandSteps: 0,
  };
}

/**
 * Calibrated Hoogendoorn IISI climate-computer controller (Setpoints -> Actuators).
 * Incorporates:
 * - Outdoor temperature & wind P-band compensation for roof vents
 * - Humidity Deficit (HD) dehumidification venting + official 2.5 g/m3 fogging deadzone
 * - Rain protection vent cap
 * - Minimum pipe temperature direct pump override & boiler hysteresis
 */
export function computeStrategyAction(st, wth, localHour, strat, hwOpts = {}) {
  const isDay = wth.rad > 25.0 || (localHour >= 7 && localHour <= 19);
  const heatTarget = isDay ? strat.dayHeatC : strat.nightHeatC;
  const maxPipeT = Math.max(45.0, Math.min(95.0, hwOpts.maxPipeTempC ?? 75.0));
  const fogMaxKgM2S = Math.max(20, Math.min(600, hwOpts.fogMaxRate ?? 220)) / 3600000.0;
  const co2MaxKgM2S = Math.max(1.0, Math.min(20.0, hwOpts.co2MaxRate ?? 7.5)) / 3600000.0;

  // Humidity Deficit (g/m3)
  const ahSat = (satPa(st.t) * 2.16679) / (st.t + 273.15);
  const hd = Math.max(0, ahSat * (1.0 - st.rh / 100.0));
  const hdSp = strat.hdSetpoint ?? 4.0;

  // Outdoor temperature & wind P-band compensation (calibrated on AGC #4 IISI data)
  const dTOut = Math.max(1.0, st.t - wth.tOut);
  const compT = 1.0 / (1.0 + 0.0938 * Math.max(0.0, dTOut - 6.0) + 0.065 * Math.max(0.0, wth.wind));
  const compHd = 1.0 / (1.0 + 0.15 * Math.max(0.0, wth.wind));

  // 1. Heating pipe (calibrated PI-like response + minPipe override + pump threshold)
  const errP = heatTarget - st.t;
  const minPipe = strat.minPipeTempC || 0;
  const tpPi = st.t + 5.75 + 24.0 * Math.max(-0.25, errP);
  const minActive = minPipe >= 18.0;
  const pumpOn = minActive || (tpPi >= 30.5 && errP > -0.15) || (st.hReq > 0.05 && tpPi >= 21.5 && errP > -0.8);
  let heat = 0.0;
  if (pumpOn) {
    const tpTarget = Math.min(maxPipeT, Math.max(minActive ? minPipe : 22.0, tpPi));
    heat = Math.max(0.0, Math.min(1.0, (tpTarget - st.t) / 48.0));
  }

  // 2. Lee-side & wind-side roof vents (temp + HD dehumidification + minLee + wind/rain cap)
  const uTemp = Math.max(0.0, 14.0 * Math.max(0.0, st.t - strat.ventC)) * compT;
  const uHd = Math.max(0.0, 20.0 * Math.max(0.0, hdSp - hd)) * compHd;
  const uRh = st.rh > strat.maxRh ? Math.min(55.0, (st.rh - strat.maxRh) * 6.0) * compHd : 0.0;
  const minLee = strat.minVentLeePct || 0;
  let ventLee = Math.max(minLee, uTemp, uHd, uRh);
  let ventWind = Math.max(0.0, 22.0 * Math.max(0.0, st.t - (strat.ventC + 1.5))) * compT;
  if (wth.wind > 1.0) {
    ventWind = Math.min(ventWind, Math.max(0.0, 100.0 - 6.0 * wth.wind));
  }
  if ((wth.rainIntensity || 0) > 0.2 || (wth.snowIntensity || 0) > 0.2) {
    ventLee = Math.min(ventLee, Math.max(minLee * 0.5, 2.5));
    ventWind = Math.min(ventWind, 2.0);
  }
  ventLee = Math.max(0.0, Math.min(100.0, ventLee));
  ventWind = Math.max(0.0, Math.min(100.0, ventWind));

  // 3. Energy screen (closes at night / cold to save heat; cracks if very humid)
  let es = 0.0;
  if (wth.rad < 35.0 && wth.tOut < heatTarget - 2.0) {
    es = strat.nightEnergyScreen;
    if (st.rh > strat.maxRh) es = Math.max(0.0, es - 20.0);
  } else if (wth.rad > 620.0 && st.t > strat.ventC + 2.0) {
    es = Math.min(strat.nightEnergyScreen, 55.0);
  }

  // 4. LEDs (0 or 10-100%) & Blackout screen (closed at night when LEDs are on)
  const isNightDark = wth.rad < 5.0;
  let led = 0.0;
  if (localHour >= 5.0 && localHour <= 21.0 && wth.rad < strat.ledMinRad) {
    led = strat.ledMaxPct >= 10.0 ? strat.ledMaxPct : 0.0;
  }
  const blackoutMax = strat.blackoutMaxPct ?? 98.0;
  const bs = strat.useBlackout && isNightDark && led >= 10.0 ? blackoutMax : 0.0;

  // 5. Fogging with official 2.5 g/m3 deadzone above HD setpoint
  const fogRate = hd > hdSp + 2.5 ? Math.min(fogMaxKgM2S, (hd - (hdSp + 2.5)) * (fogMaxKgM2S / 5.5)) : 0.0;

  // 6. CO2 dosing (default max 7.5 g/m2/h = 2.08e-6 kg/m2/s when lit & vents not wide open)
  let co2DoseRate = 0.0;
  const lightingActive = wth.rad > 35.0 || led >= 10.0;
  if (lightingActive && st.co2 < strat.co2Target && ventLee < 60.0) {
    const gap = Math.min(1.0, (strat.co2Target - st.co2) / 180.0);
    co2DoseRate = co2MaxKgM2S * gap;
  }

  return { heat, ventLee, ventWind, es, bs, led, co2DoseRate, fogRate };
}

/**
 * Advance climate, CO2, and crop growth by dt_s (default 900s = 15 min, or 300s = 5 min).
 */
export function resolveDensityAtDay(dayNum, cropOpts = {}) {
  if (Array.isArray(cropOpts.densitySchedule) && cropOpts.densitySchedule.length > 0) {
    const sorted = [...cropOpts.densitySchedule].sort((a, b) => a.day - b.day);
    let chosen = sorted[0].density;
    for (const item of sorted) {
      if (dayNum + 1 >= item.day) chosen = item.density;
    }
    return Math.max(10, Math.min(60, chosen));
  }
  return Math.max(10, Math.min(60, cropOpts.densityPlantsM2 ?? 42));
}

export function stepGreenhouse(st, wth, act, dt_s = 900.0, cropOpts = {}, hwOpts = {}) {
  const curDayEst = st.elapsedHours / 24.0;
  const density = Math.max(10, Math.min(60, resolveDensityAtDay(curDayEst, cropOpts)));
  const harvestMode = cropOpts.harvestMode || "once";
  const harvestDay = cropOpts.harvestDay || 60;
  const pipeScale = hwOpts.pipeDiameterMm === 38 ? 0.76 : hwOpts.pipeDiameterMm === 63 ? 1.26 : 1.0;
  const ledMaxPar = Math.max(20, Math.min(400, hwOpts.ledMaxPar ?? 200));
  const ledEfficacy = Math.max(1.8, Math.min(4.2, hwOpts.ledEfficacy ?? 3.2));
  const ledElecMaxW = ledMaxPar / ledEfficacy; // official 3.2 umol/J -> 62.5 W/m2 at 200 umol/m2/s
  const esTransPct = Math.max(25, Math.min(92, hwOpts.esTransmittancePct ?? 68));
  const esShade = 1.0 - esTransPct / 100.0;
  const bsOpacity = Math.max(0.70, Math.min(1.0, (hwOpts.bsOpacityPct ?? 98) / 100.0));
  const ventAreaMult = Math.max(0.5, Math.min(1.8, hwOpts.ventAreaScale ?? 1.0));
  const gutterH = Math.max(3.2, Math.min(6.5, hwOpts.gutterHeightM ?? 4.5));

  const cap = 450000.0 * (gutterH / 4.5);
  const vEff = gutterH * 0.93;
  const mAir = AIR_RHO * vEff;
  const invM = 1.0 / mAir, invC = 1.0 / cap;
  const ventScale = 0.010 * ventAreaMult;
  const uEnv = 4.6;
  const solF = 0.34;
  const trCoeff = 2.6e-9 * Math.max(0.35, Math.min(2.2, st.lai / 1.4));

  const es = Math.max(0, Math.min(100, act.es));
  const bs = Math.max(0, Math.min(100, act.bs));
  const ledFrac = Math.max(0, Math.min(100, act.led)) / 100.0;
  const trans = Math.max(0, (1.0 - esShade * (es / 100.0)) * (1.0 - bsOpacity * (bs / 100.0)));
  const qSun = solF * Math.max(0, wth.rad) * trans;
  const qLed = ledElecMaxW * 0.72 * ledFrac;
  const par = 0.56 * Math.max(0, wth.parOut ?? wth.rad * 2.05) * trans + ledMaxPar * ledFrac;

  const ow = wFromRh(wth.tOut, wth.rhOut);
  const wind = Math.max(0, wth.wind);
  const windP = CW * wind * wind;
  const leak = Math.max(wind, 0.25) * 2.0e-5;
  const leeFrac = Math.max(0, Math.min(1, act.ventLee / 100.0));
  const windFrac = Math.max(0, Math.min(1, act.ventWind / 100.0));
  const openCoeff = 0.5 * CD * ventScale * (0.08 * leeFrac + 0.12 * windFrac);

  const nSub = Math.max(3, Math.round(dt_s / 100.0));
  const subDt = dt_s / nSub;
  const hAlpha = 1.0 - Math.exp(-subDt / HEAT_TAU);

  let t = st.t, w = st.w, co2 = st.co2, hReq = st.hReq, oldEs = st.es;
  let heatJ = 0.0, lastAch = 0.0;

  for (let i = 0; i < nSub; i++) {
    hReq += hAlpha * (act.heat - hReq);
    const qHeat = HEAT_MAX * 0.55 * pipeScale * hReq;
    heatJ += qHeat * subDt;

    const meanK = Math.max(1.0, 0.5 * (t + wth.tOut) + 273.15);
    const buoy = G_ACC * 0.7 * 0.5 * Math.abs(t - wth.tOut) / meanK;
    const mFlow = AIR_RHO * (openCoeff * Math.sqrt(windP + buoy) + leak);
    const vf = mFlow * invM;
    lastAch = vf * 3600.0;

    const uEff = uEnv * (1.0 - 0.35 * (oldEs / 100.0));
    const vp = w > 0 ? (P_ATM * w) / (0.62198 + w) : 0;
    const vpd = Math.max(0, satPa(t) - vp);
    const tr = trCoeff * 0.5 * vpd + (act.fogRate || 0);
    const qLat = tr * LV;

    // Exact exponential integration (unconditionally stable)
    const kT = (uEff + mFlow * AIR_CP) * invC;
    const srcT = (qSun + qLed + qHeat - qLat) * invC;
    let nt = kT > 1e-12 ? (wth.tOut + srcT / kT) + (t - (wth.tOut + srcT / kT)) * Math.exp(-kT * subDt) : t + subDt * srcT;

    const srcW = tr * invM;
    let rawW = vf > 1e-12 ? (ow + srcW / vf) + (w - (ow + srcW / vf)) * Math.exp(-vf * subDt) : w + subDt * srcW;
    if (rawW < 0) rawW = 0;

    let satW = wFromRh(nt, 100.0);
    if (rawW > satW) {
      const tBase = nt;
      for (let it = 0; it < 6; it++) {
        satW = wFromRh(nt, 100.0);
        const cond = Math.max(0, rawW - satW);
        nt = tBase + (cond * mAir * LV) * invC;
      }
      satW = wFromRh(nt, 100.0);
      w = Math.min(rawW, satW);
    } else {
      w = rawW;
    }
    t = nt;
    oldEs = es;

    // CO2 balance (shared airflow exchange + dosing - crop photosynthesis)
    const absorbedPar = par * (1.0 - Math.exp(-0.7 * st.lai));
    const photoPpmS = 0.00055 * absorbedPar * (co2 / (co2 + 300.0));
    const injPpmS = (act.co2DoseRate * 0.55) / CO2_CAP_KG_M2_PPM;
    const srcCo2 = injPpmS - photoPpmS;
    if (vf > 1e-12) {
      const co2Eq = 420.0 + srcCo2 / vf;
      co2 = Math.max(250.0, Math.min(1500.0, co2Eq + (co2 - co2Eq) * Math.exp(-vf * subDt)));
    } else {
      co2 = Math.max(250.0, Math.min(1500.0, co2 + subDt * srcCo2));
    }
  }

  const rh = rhFromW(t, w);
  const vpd = vpdKpa(t, w);

  // Dynamic Dwarf Tomato Crop Growth, Density Effect & Harvest Accounting
  const dtDays = dt_s / 86400.0;
  const gddInc = Math.max(0, t - 10.0) * dtDays;
  const newGdd = st.gdd + gddInc;
  const progress = Math.min(1.0, 0.02 + newGdd / 780.0);

  const densityNorm = density / 24.0;
  const crowdingPenalty = 1.0 / (1.0 + 0.14 * Math.max(0, densityNorm - 1.0));
  const fTemp = Math.exp(-Math.pow((t - 22.0) / 8.5, 2));
  const fCo2 = (co2 / (co2 + 320.0)) / (600.0 / 920.0);
  const fVpd = (vpd >= 0.4 && vpd <= 1.5) ? 1.0 : Math.max(0.55, 1.0 - 0.35 * Math.min(Math.abs(vpd - 0.4), Math.abs(vpd - 1.5)));
  const absorbedPar = par * (1.0 - Math.exp(-0.72 * st.lai));
  const dDry = 2.45e-9 * absorbedPar * fTemp * fCo2 * fVpd * crowdingPenalty * dt_s;
  const maint = 0.012 * st.dryBiomassKgM2 * dtDays;
  const newDry = Math.max(0.02, st.dryBiomassKgM2 + Math.max(0, dDry - maint));

  const fruitFrac = progress < 0.26 ? 0.0 : Math.min(0.66, (progress - 0.26) * 1.5);
  const freshFruitInc = Math.max(0, dDry) * fruitFrac / 0.068;
  let onPlant = st.onPlantFruitKgM2 + freshFruitInc;
  let harvested = st.harvestedYieldKgM2;
  let harvestCount = st.harvestCount;
  const nextElapsedHours = st.elapsedHours + dt_s / 3600.0;
  const curDay = nextElapsedHours / 24.0;

  if (harvestMode === "batch" && progress >= 0.62 && onPlant >= 0.35) {
    const pick = onPlant * 0.65;
    harvested += pick;
    onPlant -= pick;
    harvestCount += 1;
  } else if (harvestMode === "once" && harvestCount === 0 && curDay >= harvestDay && onPlant > 0.01) {
    harvested += onPlant;
    onPlant = 0.0;
    harvestCount += 1;
  }

  const newLai = Math.min(4.0, (0.28 + 2.75 * Math.pow(progress, 0.72)) * Math.pow(densityNorm, 0.45));
  const newHeight = 0.09 + 0.33 * Math.pow(progress, 0.75) * (1.0 + 0.08 * Math.max(0, densityNorm - 1.0));
  let stage = "幼苗定植期";
  if (harvestCount > 0 && harvestMode === "once") stage = "已清园采收";
  else if (progress >= 0.62) stage = "成熟红果期";
  else if (progress >= 0.36) stage = "开花坐果期";
  else if (progress >= 0.14) stage = "分枝封行期";

  const inBand = t >= 16.5 && t <= 27.0 && rh >= 45.0 && rh <= 88.0;

  return {
    elapsedHours: nextElapsedHours,
    t,
    w,
    rh,
    co2,
    par,
    hReq,
    pipeTempC: t + hReq * 48.0,
    es,
    bs,
    ventLee: act.ventLee,
    ventWind: act.ventWind,
    led: act.led,
    co2DoseRate: act.co2DoseRate,
    ach: lastAch,
    densityPlantsM2: density,
    gdd: newGdd,
    lai: newLai,
    plantHeightM: newHeight,
    growthProgress: progress,
    stage,
    dryBiomassKgM2: newDry,
    onPlantFruitKgM2: onPlant,
    harvestedYieldKgM2: harvested,
    yieldFreshKgM2: harvested + onPlant,
    harvestCount,
    heatMjM2: st.heatMjM2 + heatJ / 1e6,
    ledKwhM2: st.ledKwhM2 + (ledElecMaxW * ledFrac * dt_s) / 3600000.0,
    co2KgM2: st.co2KgM2 + act.co2DoseRate * dt_s,
    totalSteps: st.totalSteps + 1,
    inBandSteps: st.inBandSteps + (inBand ? 1 : 0),
  };
}

export function runFullSimulation(regionKey, startDateStr, durationDays, stratObj, cropOpts = {}, hwOpts = {}, stopAtHours = null) {
  const startDate = new Date(startDateStr + "T00:00:00Z");
  const initDens = resolveDensityAtDay(0, cropOpts);
  let st = createInitialState(startDate, regionKey, initDens);
  const dtMin = durationDays <= 7 ? 5 : durationDays <= 21 ? 15 : 30;
  const dtS = dtMin * 60;
  const maxHours = stopAtHours != null ? Math.max(0, Math.min(durationDays * 24, stopAtHours)) : durationDays * 24;
  const totalSteps = Math.round((maxHours * 60) / dtMin);
  const stride = Math.max(1, Math.floor(Math.max(1, totalSteps) / 240));

  const history = { hours: [], tIn: [], tOut: [], rh: [], rhOut: [], par: [], parOut: [], co2: [], heat: [], vent: [] };
  let lastWth = outdoorWeatherAt(regionKey, startDate, 0);
  let lastAct = { heat: 0, ventLee: 0, ventWind: 0, es: 0, bs: 0, led: 0, co2DoseRate: 0, fogRate: 0 };
  for (let i = 0; i < totalSteps; i++) {
    const curMs = startDate.getTime() + i * dtS * 1000;
    const curDate = new Date(curMs);
    const localHour = curDate.getUTCHours() + curDate.getUTCMinutes() / 60.0;
    const wth = outdoorWeatherAt(regionKey, curDate, localHour);
    const act = computeStrategyAction(st, wth, localHour, stratObj, hwOpts);
    st = stepGreenhouse(st, wth, act, dtS, cropOpts, hwOpts);
    lastWth = wth;
    lastAct = act;
    if (i % stride === 0 || i === totalSteps - 1) {
      history.hours.push(st.elapsedHours);
      history.tIn.push(st.t);
      history.tOut.push(wth.tOut);
      history.rh.push(st.rh);
      history.rhOut.push(wth.rhOut);
      history.par.push(st.par);
      history.parOut.push(wth.parOut);
      history.co2.push(st.co2);
      history.heat.push(act.heat * 100);
      history.vent.push(0.5 * (act.ventLee + act.ventWind));
    }
  }
  const heatKwh = st.heatMjM2 / 3.6;
  const gasM3 = st.heatMjM2 / 31.65;
  const revenue = st.yieldFreshKgM2 * 3.2;
  const energyCost = heatKwh * 0.09 + st.ledKwhM2 * 0.26 + st.co2KgM2 * 0.30;
  return {
    finalState: st,
    lastWth,
    lastAct,
    history,
    summary: {
      yieldKgM2: st.yieldFreshKgM2,
      harvestedKgM2: st.harvestedYieldKgM2,
      onPlantKgM2: st.onPlantFruitKgM2,
      heatMjM2: st.heatMjM2,
      heatKwhM2: heatKwh,
      gasM3M2: gasM3,
      ledKwhM2: st.ledKwhM2,
      co2KgM2: st.co2KgM2,
      comfortPct: st.totalSteps > 0 ? (100.0 * st.inBandSteps) / st.totalSteps : 100.0,
      netReturnEurM2: revenue - energyCost,
      stage: st.stage,
      heightM: st.plantHeightM,
    },
  };
}
