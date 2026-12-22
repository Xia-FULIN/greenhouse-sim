/**
 * Dynamic Greenhouse Climate, CO2, Crop Growth & Yield Simulation Engine
 * Supports multi-region astronomical solar geometry, date/duration selection,
 * multi-strategy climate control, and full-cycle tomato growth & resource accounting.
 */

// Single-source calibrated physical constants kept in sync with Python MicroclimateParams
// (enforced automatically by tests/test_python_js_physics_parity.py in CI).
export const SHARED_PHYSICS_PARAMS = Object.freeze({
  capTh: 84000.0,
  capMass: 197500.0,
  hMass: 1.80,
  hMean: 4.20,
  uCov: 3.875,
  uCovScale: 1.28,
  uAdj: 2.85,
  kVent: 0.0060,
  tauSol: 0.466,
  kCo2V: 0.835,
  luxousSaving: 0.47,
  obscuraSaving: 0.50,
});

export const COVER_MATERIALS = {
  single_glass: { name: "单层浮法玻璃", uMult: 1.00, tauMult: 1.00, eps: 0.85, haze: 0.04 },
  double_glass: { name: "双层中空玻璃", uMult: 0.62, tauMult: 0.88, eps: 0.85, haze: 0.08 },
  poly_film:    { name: "PO 防滴农膜",  uMult: 1.08, tauMult: 0.92, eps: 0.72, haze: 0.22 },
  pc_sheet:     { name: "中空 PC 阳光板", uMult: 0.66, tauMult: 0.82, eps: 0.82, haze: 0.35 },
};

export const AR_COATINGS = {
  none:   { name: "无镀膜",   tauBonus: 1.000 },
  single: { name: "单面 AR 增透", tauBonus: 1.035 },
  double: { name: "双面 AR 增透", tauBonus: 1.065 },
};

export const CROPS = {
  dwarf_tomato: {
    key: "dwarf_tomato",
    name: "矮生番茄",
    defaultDurationDays: 60,
    defaultHarvestMode: "once",
    defaultHarvestDay: 60,
    defaultDensityPlan: [
      { offsetDays: 0, density: 48 },
      { offsetDays: 20, density: 32 },
      { offsetDays: 40, density: 22 },
    ],
    minDens: 10, maxDens: 60,
    tBase: 10.0, tOpt: 21.5, gddMature: 780.0,
    maxHeightM: 0.42, minHeightM: 0.09,
    priceEurKg: 3.2,
    trMult: 1.0,
    hydroEvap: 0.0,
    stages: ["幼苗定植期", "分枝封行期", "开花坐果期", "成熟红果期"],
  },
  cherry_tomato: {
    key: "cherry_tomato",
    name: "樱桃番茄",
    defaultDurationDays: 120,
    defaultHarvestMode: "batch",
    defaultHarvestDay: 90,
    defaultDensityPlan: [{ offsetDays: 0, density: 5 }],
    minDens: 2, maxDens: 8,
    tBase: 10.0, tOpt: 21.5, gddMature: 1450.0,
    maxHeightM: 2.55, minHeightM: 0.25,
    priceEurKg: 4.5,
    trMult: 1.35,
    hydroEvap: 0.0,
    stages: ["吊蔓定植期", "花序现蕾期", "坐果膨大期", "连续采收期"],
  },
  cucumber: {
    key: "cucumber",
    name: "黄瓜",
    defaultDurationDays: 90,
    defaultHarvestMode: "batch",
    defaultHarvestDay: 60,
    defaultDensityPlan: [{ offsetDays: 0, density: 2 }],
    minDens: 1, maxDens: 5,
    tBase: 10.0, tOpt: 23.0, gddMature: 1050.0,
    maxHeightM: 2.75, minHeightM: 0.28,
    priceEurKg: 1.45,
    trMult: 1.55,
    hydroEvap: 0.0,
    stages: ["引蔓定植期", "快速伸长期", "初花结瓜期", "盛瓜连续采收"],
  },
  lettuce: {
    key: "lettuce",
    name: "水培生菜",
    defaultDurationDays: 45,
    defaultHarvestMode: "once",
    defaultHarvestDay: 45,
    defaultDensityPlan: [
      { offsetDays: 0, density: 45 },
      { offsetDays: 18, density: 25 },
    ],
    minDens: 12, maxDens: 60,
    tBase: 4.0, tOpt: 19.5, gddMature: 620.0,
    maxHeightM: 0.22, minHeightM: 0.05,
    priceEurKg: 2.6,
    trMult: 0.72,
    hydroEvap: 5.5e-7,
    stages: ["育苗移栽期", "莲座展叶期", "快速膨大期", "结球采收期"],
  },
};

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
    tMean: 12.2,
    tAmp: 16.5,
    tDiurnal: 11.2,
    rhBase: 52.0,
    cloudBase: 0.24,
    windBase: 3.6,
  },
  shanghai: {
    name: "中国 · 上海",
    lat: 31.2,
    lon: 121.5,
    tMean: 16.5,
    tAmp: 13.0,
    tDiurnal: 7.2,
    rhBase: 78.0,
    cloudBase: 0.42,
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
    tMean: 9.2,
    tAmp: 14.5,
    tDiurnal: 9.0,
    rhBase: 72.0,
    cloudBase: 0.36,
    windBase: 4.6,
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
  ideas_champion: {
    name: "IDEAS 冠军策略",
    desc: "移植自 AGC #4 冠军 IDEAS 真实控制程序，按生育期×四时段动态调控，并针对所选气候区自动优化光热资源利用",
    isIdeasChampion: true,
    dayHeatC: 20.0,
    nightHeatC: 17.5,
    ventC: 23.0,
    maxRh: 84,
    co2Target: 850,
    ledMaxPct: 100,
    ledMinRad: 120,
    nightEnergyScreen: 95,
    useBlackout: true,
    minVentLeePct: 0,
    minPipeTempC: 0,
    hdSetpoint: 5.0,
    irrigIntervalMin: 180,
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
export const SIM_STEP_S = 300; // Same integration step for every cycle length.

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

export const IDEAS_CLIMATE_PROFILES = {
  wageningen: {
    label: "荷兰阴凉海洋气候（原版冠军 + 谷电补光）",
    desc: "谷电时段 (23:00–07:00) 按自然光 DLI 缺口精准补光并回收灯具余热；白昼充分开幕采光、日落即 95% 锁幕保温；熊蜂授粉期 (09:30–13:30) 禁灯禁幕。",
    ventOffsetC: 0.5,
    nightHeatOffsetC: -0.5,
    hdOffset: -0.8,
    esDayOpenRad: 55,
    esColdCloseT: 8.0,
    shadeRadW: 850,
    shadePct: 30,
    dliTargetMult: 1.15,
    co2DayTarget: 950,
    winterVentCap: 12,
  },
  beijing: {
    label: "北京温带大陆气候（白昼蓄热 + 严寒锁幕）",
    desc: "白昼辐射 >45 W/m² 即全开幕吸纳华北免费太阳热、通风滞后 +2.2°C 存入温室蓄热体；充分利用华北充足自然光仅做少量谷电补光，日落立即 95% 锁幕保温、严寒期抑制冷风排湿。",
    ventOffsetC: 2.2,
    nightHeatOffsetC: -1.0,
    hdOffset: -1.2,
    esDayOpenRad: 45,
    esColdCloseT: 4.0,
    shadeRadW: 880,
    shadePct: 30,
    dliTargetMult: 0.95,
    co2DayTarget: 950,
    winterVentCap: 8,
  },
  shanghai: {
    label: "上海湿润季风气候（晴日追肥 + 阴雨谷电补光）",
    desc: "晴天充分利用自然光配合高 CO₂ 增产，阴雨低光日自动触发谷电 DLI 补光；黄昏与高湿期适度微通风防露，夏季强光 >780 W/m² 适度遮阳。",
    ventOffsetC: 0.5,
    nightHeatOffsetC: -0.5,
    hdOffset: -0.4,
    esDayOpenRad: 50,
    esColdCloseT: 7.0,
    shadeRadW: 780,
    shadePct: 35,
    dliTargetMult: 1.10,
    co2DayTarget: 950,
    winterVentCap: 15,
  },
  kunming: {
    label: "昆明高原暖阳气候（零冗余能耗 + 高原强光满载）",
    desc: "白昼全开幕满载高原免费光照、通风滞后 +1.8°C 蓄热抵御夜间温差；自然光 DLI 充足时自动大幅压减 LED，仅连续阴天谷电补齐，实现极低能耗高产。",
    ventOffsetC: 1.8,
    nightHeatOffsetC: -1.5,
    hdOffset: -1.0,
    esDayOpenRad: 40,
    esColdCloseT: 5.0,
    shadeRadW: 860,
    shadePct: 30,
    dliTargetMult: 1.00,
    co2DayTarget: 1000,
    winterVentCap: 10,
  },
  almeria: {
    label: "阿尔梅里亚干热气候（早通风降温 + 免费光热）",
    desc: "白昼提前自然通风并配合高 CO₂ 放大强日照光合效益，午间极端辐射 >760 W/m² 启动遮阳防热害，夜间开幕自然散热，全周期近零供暖。",
    ventOffsetC: -0.2,
    nightHeatOffsetC: -2.0,
    hdOffset: -1.5,
    esDayOpenRad: 35,
    esColdCloseT: 3.0,
    shadeRadW: 760,
    shadePct: 40,
    dliTargetMult: 0.95,
    co2DayTarget: 1000,
    winterVentCap: 35,
  },
  leamington: {
    label: "莱明顿高纬寒冷气候（极限锁温 + 谷电光热联用）",
    desc: "高纬严寒期日落与低温立即 95% 严密锁幕、大风压制冷风排湿避免失热；谷电 LED 补光同时回收 72% 灯具余热直接抵消夜间供暖。",
    ventOffsetC: 2.0,
    nightHeatOffsetC: -1.0,
    hdOffset: -1.2,
    esDayOpenRad: 60,
    esColdCloseT: 6.0,
    shadeRadW: 880,
    shadePct: 25,
    dliTargetMult: 1.15,
    co2DayTarget: 950,
    winterVentCap: 8,
  },
};

/**
 * Crop-specific 4-stage x 4-moment agronomic schedules for the IDEAS Champion controller.
 * Stages: 0=seeding/establishment, 1=vegetative/flowering, 2=fruiting/bulking, 3=maturing/harvest.
 * Moments: 0=DROP(07:00-09:00), 1=daytime(09:00-17:00), 2=night(17:00-22:30), 3=fill_light(22:30-07:00).
 */
export const IDEAS_CROP_PROFILES = {
  dwarf_tomato: {
    // Authentic AGC #4 winning schedule (2024)
    tempTable: [
      [19.0, 22.0, 17.5, 19.5],
      [19.0, 21.5, 18.0, 19.5],
      [19.0, 21.5, 17.5, 19.5],
      [21.0, 22.5, 19.0, 21.0],
    ],
    hdTable: [
      [4.5, 3.8, 4.2, 4.0],
      [4.5, 4.0, 4.2, 4.0],
      [4.5, 4.2, 4.5, 4.0],
      [4.0, 4.0, 4.5, 4.0],
    ],
    ventTable: [24.0, 24.0, 24.0, 25.0],
    dliTargets: [16.5, 20.0, 19.5, 18.5],
    co2Mult: 1.0,
    bumblebee: true,
    maxHeatC: 25.0,
    overheatVentStages: 1, // active overheat guard for stageIdx <= 1
  },
  cherry_tomato: {
    // AGC #2 high-wire cherry tomato: generative truss balance, drier HD for high Brix & Botrytis guard, high fruiting DLI
    tempTable: [
      [19.5, 22.0, 17.0, 19.0],
      [18.5, 21.5, 16.5, 18.5],
      [19.0, 22.0, 17.0, 19.5],
      [19.5, 22.0, 17.5, 19.5],
    ],
    hdTable: [
      [4.5, 4.2, 4.4, 4.2],
      [4.6, 4.4, 4.6, 4.4],
      [4.8, 4.5, 4.8, 4.5],
      [4.8, 4.6, 4.8, 4.5],
    ],
    ventTable: [23.5, 23.5, 23.8, 24.0],
    dliTargets: [18.0, 21.5, 23.0, 22.0],
    co2Mult: 1.05,
    bumblebee: true,
    maxHeatC: 25.0,
    overheatVentStages: 2, // protect multi-truss flowering & fruit set
  },
  cucumber: {
    // AGC #1 parthenocarpic high-wire cucumber: warm-day / energy-smart night DIF, humid-loving (low HD), high fruiting DLI, no bumblebee blackout
    tempTable: [
      [19.5, 23.0, 17.5, 19.5],
      [20.0, 23.5, 17.5, 20.0],
      [20.0, 23.5, 17.5, 20.0],
      [19.5, 23.0, 17.0, 19.5],
    ],
    hdTable: [
      [3.6, 3.2, 3.6, 3.4],
      [3.8, 3.4, 3.8, 3.5],
      [3.8, 3.5, 3.8, 3.5],
      [3.8, 3.5, 3.8, 3.5],
    ],
    ventTable: [24.0, 24.5, 24.5, 24.5],
    dliTargets: [18.0, 21.5, 22.5, 21.0],
    co2Mult: 1.05,
    bumblebee: false,
    maxHeatC: 25.0,
    overheatVentStages: 2,
  },
  lettuce: {
    // AGC #3 hydroponic butterhead lettuce: cool-loving (tOpt=19.5C), cooler head closure to prevent tipburn & cut heating
    tempTable: [
      [17.5, 19.5, 14.5, 16.5],
      [17.0, 19.5, 14.0, 16.0],
      [16.5, 19.0, 13.5, 15.5],
      [15.5, 18.0, 12.5, 14.5],
    ],
    hdTable: [
      [3.5, 3.2, 3.5, 3.3],
      [3.6, 3.4, 3.6, 3.4],
      [3.8, 3.6, 3.8, 3.6],
      [4.0, 3.8, 4.0, 3.8],
    ],
    ventTable: [21.5, 21.5, 21.0, 20.5],
    dliTargets: [13.5, 16.5, 17.5, 15.5],
    co2Mult: 0.90,
    bumblebee: false,
    maxHeatC: 19.5,
    overheatVentStages: -1, // no fruiting overheat branch
  },
};

export function applyWeatherMode(wth, weatherMode = "auto") {
  if (!wth || !weatherMode || weatherMode === "auto") return wth;
  if (weatherMode === "sunny") {
    const rad = Math.max(wth.rad, wth.sun?.elevation > 0 ? 860 * Math.sin(wth.sun.elevation) : 0);
    return { ...wth, cloud: 0.08, rainIntensity: 0.0, snowIntensity: 0.0, fogDensity: 0.0, weatherType: "sunny", weatherLabel: "☀️ 晴天", rad, parOut: rad * 2.05 };
  }
  if (weatherMode === "partly_cloudy") {
    const rad = wth.rad * 0.78;
    return { ...wth, cloud: 0.42, rainIntensity: 0.0, snowIntensity: 0.0, fogDensity: 0.0, weatherType: "partly_cloudy", weatherLabel: "⛅ 多云", rad, parOut: rad * 2.05 };
  }
  if (weatherMode === "overcast") {
    const rad = wth.rad * 0.45;
    return { ...wth, cloud: 0.74, rainIntensity: 0.0, snowIntensity: 0.0, fogDensity: 0.0, weatherType: "overcast", weatherLabel: "☁️ 阴天", rad, parOut: rad * 2.05, rhOut: Math.max(wth.rhOut, 80) };
  }
  if (weatherMode === "rainy") {
    const rad = wth.rad * 0.25;
    return { ...wth, cloud: 0.90, rainIntensity: 0.85, snowIntensity: 0.0, fogDensity: 0.0, weatherType: "rainy", weatherLabel: "🌧️ 雨天", rad, parOut: rad * 2.05, rhOut: Math.max(wth.rhOut, 90) };
  }
  if (weatherMode === "snowy") {
    const rad = wth.rad * 0.30;
    return { ...wth, tOut: Math.min(wth.tOut, -2.5), cloud: 0.85, rainIntensity: 0.0, snowIntensity: 0.92, fogDensity: 0.011, weatherType: "snowy", weatherLabel: "❄️ 下雪", rad, parOut: rad * 2.05, rhOut: Math.max(wth.rhOut, 88) };
  }
  if (weatherMode === "windy") {
    return { ...wth, wind: Math.max(wth.wind, 11.5), cloud: Math.max(0.35, wth.cloud), rainIntensity: 0.0, snowIntensity: 0.0, fogDensity: 0.0, weatherType: "windy", weatherLabel: "💨 大风" };
  }
  if (weatherMode === "foggy") {
    const rad = wth.rad * 0.38;
    return { ...wth, cloud: 0.78, rainIntensity: 0.0, snowIntensity: 0.0, fogDensity: 0.016, weatherType: "foggy", weatherLabel: "🌫️ 雾天", rad, parOut: rad * 2.05, rhOut: Math.max(wth.rhOut, 93), wind: Math.min(wth.wind, 1.5) };
  }
  return wth;
}

// The physical lower limit for an evaporative pad is isenthalpic saturation.
export function evaporativePadSupply(tOut, rhOut, effectiveness) {
  const inletW = wFromRh(tOut, rhOut);
  const h = 1.006 * tOut + inletW * (2501 + 1.86 * tOut);
  let lo = -60, hi = tOut;
  for (let i = 0; i < 18; i++) {
    const mid = (lo + hi) / 2;
    if (1.006 * mid + wFromRh(mid, 100) * (2501 + 1.86 * mid) > h) hi = mid;
    else lo = mid;
  }
  const t = tOut - Math.max(0, Math.min(1, effectiveness)) * Math.max(0, tOut - hi);
  const w = Math.max(inletW, (h - 1.006 * t) / (2501 + 1.86 * t));
  return { t, w, rh: rhFromW(t, w) };
}

export function createInitialState(startDate, regionKey, densityPlantsM2 = 24, cropKey = "dwarf_tomato", initialWeather = null) {
  const cropSpec = CROPS[cropKey] || CROPS.dwarf_tomato;
  const w0 = initialWeather ?? outdoorWeatherAt(regionKey, startDate, 0);
  const initT = Math.max(15.5, Math.min(22.0, cropKey === "lettuce" ? 17.5 : w0.tOut + 6.0));
  const initRh = 76.0;
  const dens = Math.max(cropSpec.minDens, Math.min(cropSpec.maxDens, densityPlantsM2));
  return {
    regionKey: regionKey || "wageningen",
    cropKey: cropSpec.key,
    elapsedHours: 0,
    daylightSumMol: 0.0,
    prevDaylightSumMol: 9.0,
    lastDliResetDay: 0,
    t: initT,
    tMass: initT,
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
    // Multi-crop growth & yield states (supports Van Henten 2-state lettuce & fruiting crops)
    densityPlantsM2: dens,
    gdd: 0.0,
    lai: cropKey === "lettuce" ? 0.08 : Math.min(0.6, 0.012 * dens + 0.18),
    plantHeightM: cropSpec.minHeightM,
    growthProgress: 0.02,
    stage: cropSpec.stages[0],
    dryBiomassKgM2: 0.02,
    lettuceXns: 0.04,
    lettuceXs: 0.12,
    lettuceDmFrac: 0.042,
    onPlantFruitKgM2: 0.0,
    harvestedYieldKgM2: 0.0,
    yieldFreshKgM2: 0.0,
    harvestCount: 0,
    cropCleared: false,
    // Cumulative resources & quality
    heatMjM2: 0.0,
    ledKwhM2: 0.0,
    equipKwhM2: 0.0,
    co2KgM2: 0.0,
    totalSteps: 0,
    inBandSteps: 0,
    heatStressFactor: 1.0,
    highTempHours: 0.0,
    highRhHours: 0.0,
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
  const maxPipeT = Math.max(45.0, Math.min(95.0, hwOpts.maxPipeTempC ?? 75.0));
  const fogMaxKgM2S = Math.max(20, Math.min(600, hwOpts.fogMaxRate ?? 220)) / 3600000.0;
  const co2MaxKgM2S = Math.max(1.0, Math.min(20.0, hwOpts.co2MaxRate ?? 7.5)) / 3600000.0;

  // Humidity Deficit (g/m3)
  const ahSat = (satPa(st.t) * 2.16679) / (st.t + 273.15);
  const hd = Math.max(0, ahSat * (1.0 - st.rh / 100.0));

  // Outdoor temperature & wind P-band compensation (calibrated on AGC #4 IISI data)
  const dTOut = Math.max(1.0, st.t - wth.tOut);
  const compT = 1.0 / (1.0 + 0.0938 * Math.max(0.0, dTOut - 6.0) + 0.065 * Math.max(0.0, wth.wind));
  const compHd = 1.0 / (1.0 + 0.15 * Math.max(0.0, wth.wind));

  // Real IDEAS Champion Strategy (from AGC #4 winning main.py) + 4 Crop x 6 Climate-Zone Adaptations
  if (strat && strat.isIdeasChampion) {
    const regKey = strat.regionKey || st.regionKey || "wageningen";
    const prof = IDEAS_CLIMATE_PROFILES[regKey] || IDEAS_CLIMATE_PROFILES.wageningen;
    const cropKeyNow = st.cropKey || "dwarf_tomato";
    const cropProf = IDEAS_CROP_PROFILES[cropKeyNow] || IDEAS_CROP_PROFILES.dwarf_tomato;
    const isLettuce = cropKeyNow === "lettuce";

    // 4 stages: 0=seeding, 1=flowering/vegetative, 2=fruiting/bulking, 3=maturing/harvest
    const prog = st.growthProgress ?? 0.02;
    const stageIdx = prog < 0.16 ? 0 : prog < 0.42 ? 1 : prog < 0.72 ? 2 : 3;

    // 4 moments: 0=DROP(7-9), 1=daytime(9-17), 2=night(17-22.5), 3=fill_light(22.5-7)
    let momentIdx = 3;
    if (localHour >= 7.0 && localHour < 9.0) momentIdx = 0;
    else if (localHour >= 9.0 && localHour < 17.0) momentIdx = 1;
    else if (localHour >= 17.0 && localHour < 22.5) momentIdx = 2;

    // Crop-specific 4-stage x 4-moment schedule + climate-zone adaptation
    const tempTable = cropProf.tempTable;
    const hdTable = cropProf.hdTable;
    const ventTable = cropProf.ventTable;
    const dliTargets = cropProf.dliTargets;

    let heatTarget = tempTable[stageIdx][momentIdx];
    if (momentIdx === 2) heatTarget += prof.nightHeatOffsetC;
    else if (momentIdx === 3) heatTarget += prof.nightHeatOffsetC * 0.4;
    heatTarget = Math.min(heatTarget, cropProf.maxHeatC);

    let ventTarget = ventTable[stageIdx] + prof.ventOffsetC;
    // In sunny/cold climates during daytime, store free solar heat in tMass before venting
    if (momentIdx === 1 && wth.rad > 180 && wth.tOut < 16.0 && prof.ventOffsetC > 0) {
      ventTarget += 0.8;
    }

    const hdSp = Math.max(1.8, Math.min(6.0, hdTable[stageIdx][momentIdx] + prof.hdOffset));

    // 1. Heating pipe (IDEAS uses demand-only heating, no wasteful min_pipe_temp floor)
    const errP = heatTarget - st.t;
    const tpPi = st.t + 5.75 + 24.0 * Math.max(-0.25, errP);
    const pumpOn = (tpPi >= 30.5 && errP > -0.15) || (st.hReq > 0.05 && tpPi >= 21.5 && errP > -0.8);
    let heat = 0.0;
    if (pumpOn) {
      const tpTarget = Math.min(maxPipeT, Math.max(22.0, tpPi));
      heat = Math.max(0.0, Math.min(1.0, (tpTarget - st.t) / 48.0));
    }

    // 2. Vents: IDEAS active overheating protection + energy-aware dehumidification (don't vent while heating!)
    let minLee = 0.0;
    if (cropProf.overheatVentStages >= 0 && stageIdx <= cropProf.overheatVentStages && wth.tOut > 8.0) {
      if (st.t >= ventTarget + 2.5) minLee = 75.0;
      else if (st.t >= ventTarget + 0.8) minLee = 45.0;
    } else if (!isLettuce && stageIdx >= 2 && localHour >= 18.0 && localHour < 19.5 && wth.tOut > 8.0 && st.rh > 82.0) {
      minLee = 4.0; // IDEAS dusk humidity purge only when actually humid & mild outside
    }

    const uTemp = Math.max(0.0, 14.0 * Math.max(0.0, st.t - ventTarget)) * compT;
    let uHd = Math.max(0.0, 16.0 * Math.max(0.0, hdSp - hd)) * compHd;
    const uRh = st.rh > 87.0 ? Math.min(45.0, (st.rh - 87.0) * 5.0) * compHd : 0.0;
    // Prevent simultaneously heating and dumping warm air via dehumidification venting
    if (heat > 0.08 && st.rh < 88.0) {
      uHd = Math.min(uHd, 3.0);
    }
    if (wth.tOut < 6.0) {
      uHd = Math.min(uHd, prof.winterVentCap);
    }
    let ventLee = Math.max(minLee, uTemp, uHd, uRh);
    let ventWind = Math.max(0.0, 22.0 * Math.max(0.0, st.t - (ventTarget + 1.5))) * compT;
    if (wth.wind > 1.0) {
      ventWind = Math.min(ventWind, Math.max(0.0, 100.0 - 6.0 * wth.wind));
    }
    if ((wth.rainIntensity || 0) > 0.2 || (wth.snowIntensity || 0) > 0.2) {
      ventLee = Math.min(ventLee, Math.max(minLee * 0.5, 2.5));
      ventWind = Math.min(ventWind, 2.0);
    }
    ventLee = Math.max(0.0, Math.min(100.0, ventLee));
    ventWind = Math.max(0.0, Math.min(100.0, ventWind));

    // 3. Energy Screen: full daytime solar harvesting, immediate 95% lock at sunset/cold, midday shade only at extreme rad
    let es = 0.0;
    if (wth.rad < 20.0) {
      es = wth.tOut < heatTarget - 1.0 ? 95.0 : 0.0;
      if (st.rh > 90.0 && wth.tOut > 8.0) es = Math.max(0.0, es - 15.0);
    } else if (wth.rad > prof.shadeRadW && st.t > ventTarget + 2.0) {
      es = prof.shadePct;
    } else if (wth.rad < prof.esDayOpenRad && wth.tOut < prof.esColdCloseT) {
      es = 90.0;
    } else {
      es = 0.0;
    }

    // 4. LEDs: IDEAS off-peak (23:00-07:00) DLI-deficit top-up + bumblebee pollination window (tomatoes only)
    const ledMaxPar = Math.max(0, Math.min(500, hwOpts.ledMaxPar ?? 200));
    const isBumblebee = cropProf.bumblebee && localHour >= 9.5 && localHour <= 13.5;
    const isOffPeak = localHour >= 23.0 || localHour < 7.0;
    const isNightDark = wth.rad < 5.0;
    const dliTarget = dliTargets[stageIdx] * prof.dliTargetMult;
    const prevDli = st.prevDaylightSumMol ?? 9.0;
    const curDayDli = st.daylightSumMol ?? 0.0;

    let led = 0.0;
    if (ledMaxPar > 0 && !isBumblebee) {
      if (isOffPeak) {
        const deficitMol = Math.max(0.0, dliTarget - prevDli);
        if (deficitMol > 0.6) {
          // Spread deficit across 8 off-peak hours (23:00 - 07:00); LED heat offsets night heating!
          const reqPar = deficitMol / (8.0 * 3600.0 * 1e-6);
          led = Math.min(100.0, Math.max(20.0, (reqPar / ledMaxPar) * 100.0));
        }
      } else if (localHour >= 16.0 && localHour < 18.5 && curDayDli < dliTarget * 0.55 && wth.rad < 90.0) {
        led = 80.0; // IDEAS cloudy-afternoon top-up
      }
    }
    const bs = (!isBumblebee && isNightDark && led >= 10.0) ? 98.0 : 0.0;

    // 5. Fogging with official 2.5 g/m3 deadzone
    const fogRate = hd > hdSp + 2.5 ? Math.min(fogMaxKgM2S, (hd - (hdSp + 2.5)) * (fogMaxKgM2S / 5.5)) : 0.0;

    // 6. CO2: IDEAS active high-efficiency dosing during light, scaled by crop demand
    let co2DoseRate = 0.0;
    const lightingActive = wth.rad > 30.0 || led >= 10.0;
    const co2Target = momentIdx === 2 ? 300.0 : Math.min(1150.0, prof.co2DayTarget * cropProf.co2Mult);
    if (lightingActive && momentIdx !== 2 && st.co2 < co2Target && ventLee < 55.0) {
      const gap = Math.min(1.0, (co2Target - st.co2) / 160.0);
      co2DoseRate = co2MaxKgM2S * gap;
    }

    return { heat, ventLee, ventWind, es, bs, led, co2DoseRate, fogRate };
  }

  const isDay = wth.rad > 25.0 || (localHour >= 7 && localHour <= 19);
  const heatTarget = isDay ? strat.dayHeatC : strat.nightHeatC;
  const hdSp = strat.hdSetpoint ?? 4.0;

  // 1. Heating pipe (calibrated PI-like response + minPipe override + pump threshold)
  const errP = heatTarget - st.t;
  const minPipe = strat.minPipeTempC || 0;
  const tpPi = st.t + 5.75 + 24.0 * Math.max(-0.25, errP);
  const minActive = minPipe >= 23.0 && minPipe > st.t + 2.0;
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

  // 4. LEDs (0 or 10-100%, forced 0 if no top LED installed) & Blackout screen (closed at night when LEDs are on)
  const topLedInstalled = (hwOpts.ledMaxPar ?? 200) > 0;
  const isNightDark = wth.rad < 5.0;
  let led = 0.0;
  if (topLedInstalled && localHour >= 5.0 && localHour <= 21.0 && wth.rad < strat.ledMinRad) {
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
  const cropSpec = CROPS[cropOpts.cropKey || "dwarf_tomato"] || CROPS.dwarf_tomato;
  if (Array.isArray(cropOpts.densitySchedule) && cropOpts.densitySchedule.length > 0) {
    const sorted = [...cropOpts.densitySchedule].sort((a, b) => a.day - b.day);
    let chosen = sorted[0].density;
    for (const item of sorted) {
      if (dayNum + 1 >= item.day) chosen = item.density;
    }
    return Math.max(cropSpec.minDens, Math.min(cropSpec.maxDens, chosen));
  }
  return Math.max(cropSpec.minDens, Math.min(cropSpec.maxDens, cropOpts.densityPlantsM2 ?? cropSpec.defaultDensityPlan[0].density));
}

/**
 * Unified physical layout & hardware constraint solver shared by UI, 3D scene, and climate/crop physics.
 * Enforces real Dutch Venlo greenhouse constraints:
 * - Minimum side clearance (0.55 m each side), minimum inter-bench aisle (0.50 m), minimum corridor (1.60 m)
 * - Roof span width in [3.0 m, 6.4 m]
 * - LED rows automatically adapt to 1 / 2 / 3 / 4 rows based on fixture count & greenhouse width/length
 * - Calculates physical cover-to-floor heat loss ratio & effective bench cultivation area ratio
 */
export function resolveGreenhouseLayout(raw = {}, changedField = "") {
  const MIN_SIDE = 0.55;
  const MIN_AISLE = 0.50;
  const MIN_CORRIDOR = 1.60;
  const MIN_BW = 1.00;
  const MAX_BW = 2.40;
  const BASE_BENCH_RATIO = (3 * 1.62 * 6.12) / (9.6 * 10.0); // 0.309825 (AGC #4 Bleiswijk)
  const BASE_COVER_RATIO = 1.0 + (2 * (9.6 + 10.0) * 4.5) / (9.6 * 10.0); // 2.8375

  // Normalize to the UI/scene precision before fitting geometry or calculating areas.
  const quantize = (x, digits) => +x.toFixed(digits);
  const roundDownCm = x => Math.floor((x + 1e-9) * 100) / 100;
  let W = quantize(Math.max(6.0, Math.min(24.0, Number(raw.widthM) || 9.6)), 1);
  let L = quantize(Math.max(8.0, Math.min(30.0, Number(raw.lengthM) || 10.0)), 1);
  let H = quantize(Math.max(3.2, Math.min(6.5, Number(raw.gutterHeightM) || 4.5)), 1);
  let nBenches = Math.max(1, Math.min(14, Math.round(Number(raw.benchCount) || 3)));
  let bw = quantize(Math.max(MIN_BW, Math.min(MAX_BW, Number(raw.benchWidthM) || 1.62)), 2);
  let bl = quantize(Math.max(3.5, Math.min(30.0, Number(raw.benchLengthM) || 6.12)), 2);

  // 1. Bench length <-> Greenhouse length constraint
  if (changedField === "inBl" && bl > L - MIN_CORRIDOR) {
    L = Math.min(30.0, Math.ceil((bl + MIN_CORRIDOR - 1e-9) * 10) / 10);
  }
  const maxBl = Math.max(3.5, +(L - MIN_CORRIDOR).toFixed(2));
  bl = Math.min(bl, maxBl);

  // 2. Bench count & width <-> Greenhouse width bidirectional constraint
  const reqW = (n, w) => n * w + Math.max(0, n - 1) * MIN_AISLE + 2 * MIN_SIDE;
  const maxNAt = (width, bWidth) => Math.max(1, Math.floor((width - 2 * MIN_SIDE + MIN_AISLE + 1e-6) / (bWidth + MIN_AISLE)));
  const maxBwFor = (width, n) => roundDownCm(Math.max(MIN_BW, Math.min(MAX_BW, (width - 2 * MIN_SIDE - Math.max(0, n - 1) * MIN_AISLE) / n)));

  let constraintNote = "";
  if (reqW(nBenches, bw) > W + 1e-4) {
    if (changedField === "inBenches") {
      const absMaxHere = maxNAt(W, MIN_BW);
      if (nBenches <= absMaxHere) {
        // Fit inside current greenhouse width by narrowing benches
        bw = maxBwFor(W, nBenches);
        constraintNote = `已按 ${W.toFixed(1)}m 宽自动收窄单床至 ${bw.toFixed(2)}m`;
      } else {
        // Need wider greenhouse; expand width up to 24m
        const neededW = reqW(nBenches, MIN_BW);
        if (neededW <= 24.0) {
          W = +neededW.toFixed(1);
          bw = maxBwFor(W, nBenches);
          constraintNote = `已自动扩宽温室至 ${W.toFixed(1)}m 以容纳 ${nBenches} 张苗床`;
        } else {
          W = 24.0;
          nBenches = maxNAt(W, MIN_BW);
          bw = maxBwFor(W, nBenches);
          constraintNote = `24m 宽最多容纳 ${nBenches} 张苗床`;
        }
      }
    } else if (changedField === "inBw") {
      const maxFit = maxNAt(W, bw);
      if (nBenches > maxFit) {
        nBenches = maxFit;
        constraintNote = `单床 ${bw.toFixed(2)}m 下最多容纳 ${nBenches} 张苗床`;
      }
      if (reqW(nBenches, bw) > W + 1e-4) {
        bw = maxBwFor(W, nBenches);
      }
    } else {
      // Greenhouse width shrunk: first narrow bench down to 1.20m, then reduce count if still tight
      const fitBw = (W - 2 * MIN_SIDE - Math.max(0, nBenches - 1) * MIN_AISLE) / nBenches;
      if (fitBw >= 1.20) {
        bw = roundDownCm(Math.min(MAX_BW, fitBw));
        constraintNote = `已随温室宽度调整单床宽至 ${bw.toFixed(2)}m`;
      } else {
        nBenches = maxNAt(W, Math.max(1.20, Math.min(bw, MAX_BW)));
        bw = Math.min(bw, maxBwFor(W, nBenches));
        constraintNote = `已随温室宽度调整为 ${nBenches} 张苗床`;
      }
    }
  }

  const maxBenchesPossible = maxNAt(W, MIN_BW);
  const maxBwPossible = maxBwFor(W, nBenches);
  const isExactAGC = Math.abs(W - 9.6) < 0.05 && Math.abs(L - 10.0) < 0.05 && nBenches === 3 && Math.abs(bw - 1.62) < 0.03;
  const aisleM = isExactAGC
    ? 0.81
    : (nBenches > 1 ? Math.max(MIN_AISLE, (W - 2 * MIN_SIDE - nBenches * bw) / (nBenches - 1)) : (W - bw) / 2);

  // 3. Venlo roof spans constraint (span width 3.0m .. 6.4m)
  const minSpans = Math.max(1, Math.ceil(W / 6.4));
  const maxSpans = Math.max(minSpans, Math.min(6, Math.floor(W / 3.0)));
  let spans = Math.round(Number(raw.spans) || 2);
  if (changedField === "inGw" && (W / Math.max(1, spans) > 6.4 || W / Math.max(1, spans) < 3.0)) {
    spans = Math.round(W / 4.8);
  }
  spans = Math.max(minSpans, Math.min(maxSpans, spans));

  // 4. LED fixture count -> 0 (no top LED) or 1 / 2 / 3 / 4 rows coordination (no longitudinal overlap!)
  const maxLedRows = Math.max(1, Math.min(4, Math.floor(W / 2.8)));
  const maxLedsPerRow = Math.max(1, Math.floor((bl + 0.55) / 1.32));
  const maxLedCount = Math.min(32, maxLedRows * maxLedsPerRow);
  const rawLedNum = raw.ledCount === 0 || raw.ledCount === "0" ? 0 : (Number(raw.ledCount) || 8);
  let ledCount = rawLedNum <= 0 ? 0 : Math.max(1, Math.min(maxLedCount, Math.round(rawLedNum)));

  let ledRows = 0;
  if (ledCount > 0) {
    if (ledCount <= 4 && W < 8.0) ledRows = 1;
    else if (ledCount <= 10) ledRows = Math.min(maxLedRows, 2);
    else if (ledCount <= 18) ledRows = Math.min(maxLedRows, 3);
    else ledRows = Math.min(maxLedRows, 4);
    if (W >= 14.0 && ledCount >= 9) ledRows = Math.max(ledRows, Math.min(maxLedRows, 3));
    if (W >= 18.5 && ledCount >= 12) ledRows = Math.max(ledRows, Math.min(maxLedRows, 4));
    while (ledRows < maxLedRows && Math.ceil(ledCount / ledRows) > maxLedsPerRow) {
      ledRows++;
    }
  }
  const ledsPerRow = ledRows > 0 ? Math.ceil(ledCount / ledRows) : 0;

  // 5. Physical area & thermal ratios for real climate/crop simulation
  const floorAreaM2 = W * L;
  const benchAreaM2 = nBenches * bw * bl;
  const benchAreaRatio = benchAreaM2 / floorAreaM2;
  const benchRatioScale = benchAreaRatio / BASE_BENCH_RATIO;
  const coverRatio = 1.0 + (2 * (W + L) * H) / floorAreaM2;
  const coverRatioScale = coverRatio / BASE_COVER_RATIO;
  const pipePairs = isExactAGC ? 6 : Math.max(3, Math.round(W / 1.55));
  const pipeCount = pipePairs * 2;
  const pipeDensityScale = (pipeCount / W) / (12 / 9.6);

  return {
    widthM: +W.toFixed(1),
    lengthM: +L.toFixed(1),
    gutterHeightM: +H.toFixed(1),
    spans,
    minSpans,
    maxSpans,
    benchCount: nBenches,
    maxBenchesPossible,
    benchWidthM: +bw.toFixed(2),
    maxBwPossible,
    benchLengthM: +bl.toFixed(2),
    maxBl,
    aisleM: +aisleM.toFixed(2),
    ledCount,
    maxLedCount,
    ledRows,
    ledsPerRow,
    pipeCount,
    floorAreaM2: +floorAreaM2.toFixed(1),
    benchAreaM2: +benchAreaM2.toFixed(1),
    benchAreaRatio,
    benchRatioScale,
    coverRatioScale,
    pipeDensityScale,
    constraintNote,
  };
}

export function stepGreenhouse(st, wth, act, dt_s = 900.0, cropOpts = {}, hwOpts = {}) {
  if (!Number.isFinite(dt_s) || dt_s <= 0) throw new RangeError("Invalid simulation step");
  const cropKey = cropOpts.cropKey || st.cropKey || "dwarf_tomato";
  const cropSpec = CROPS[cropKey] || CROPS.dwarf_tomato;
  const curDayEst = st.elapsedHours / 24.0;
  const density = resolveDensityAtDay(curDayEst, { ...cropOpts, cropKey });
  const harvestMode = cropOpts.harvestMode || cropSpec.defaultHarvestMode;
  const harvestDay = cropOpts.harvestDay || cropSpec.defaultHarvestDay;
  const pipeDiaScale = hwOpts.pipeDiameterMm === 38 ? 0.76 : hwOpts.pipeDiameterMm === 63 ? 1.26 : 1.0;
  const pipeDensityScale = Math.max(0.6, Math.min(1.5, hwOpts.pipeDensityScale ?? 1.0));
  const pipeScale = pipeDiaScale * pipeDensityScale;
  const ledMaxPar = Math.max(0, Math.min(500, hwOpts.ledMaxPar ?? 200));
  const ledEfficacy = Math.max(1.8, Math.min(4.2, hwOpts.ledEfficacy ?? 3.2));
  const ledElecMaxW = ledMaxPar > 0 ? (ledMaxPar / ledEfficacy) : 0.0; // 0 when no top LED installed!
  // Verified Svensson defaults: LUXOUS 1547 D FR (~81% avg trans, 47% energy) & OBSCURA 9950 FR W (99% PAR, 50% energy)
  const esTransPct = Math.max(25, Math.min(92, hwOpts.esTransmittancePct ?? 81));
  const esShade = 1.0 - esTransPct / 100.0;
  const bsOpacity = Math.max(0.70, Math.min(1.0, (hwOpts.bsOpacityPct ?? 99) / 100.0));
  const ventAreaMult = Math.max(0.5, Math.min(1.8, hwOpts.ventAreaScale ?? 1.0));
  const gutterH = Math.max(3.2, Math.min(6.5, hwOpts.gutterHeightM ?? 4.5));
  const coverRatioScale = Math.max(0.55, Math.min(1.65, hwOpts.coverRatioScale ?? 1.0));
  const benchRatioScale = Math.max(0.35, Math.min(2.2, hwOpts.benchRatioScale ?? 1.0));

  // Universal greenhouse retrofit parameters + 5 Modular Commercial Equipment Options
  const coverSpec = COVER_MATERIALS[hwOpts.coverMaterial] || COVER_MATERIALS.single_glass;
  const arSpec = AR_COATINGS[hwOpts.arCoating] || AR_COATINGS.none;
  const whitewashPct = Math.max(0, Math.min(60, Number(hwOpts.whitewashPct) || 0));
  const whitewashMult = 1.0 - whitewashPct / 100.0;
  const leakageM3M2H = Math.max(0.2, Math.min(6.0, hwOpts.leakageM3M2H ?? 1.8));
  const forcedVentM3M2H = Math.max(0.0, Math.min(35.0, Number(hwOpts.forcedVentM3M2H) || 0.0));
  const interLightMaxPar = Math.max(0.0, Math.min(150.0, Number(hwOpts.interLightPar) || 0.0));
  const growPipeSpec = hwOpts.growPipeSpec || "none";       // "none" | "28" | "35"
  const hafFanSpec = hwOpts.hafFanSpec || "none";           // "none" | "std" | "high"
  const padFanSpec = hwOpts.padFanSpec || "none";           // "none" | "std" | "high"
  const dehumSpec = hwOpts.dehumSpec || "none";             // "none" | "std" | "high"
  const extShadePct = Math.max(0, Math.min(75, Number(hwOpts.extShadePct) || 0));
  const sideVentSpec = hwOpts.sideVentSpec || "none";       // "none" | "std" (+35%) | "large" (+60%)

  // Unified Venlo 2-node microclimate core (aligned with Python universal_microclimate.py)
  const absHum = (tc, rhp) => (satPa(tc) * 2.16679 / (tc + 273.15)) * (Math.max(0, Math.min(100, rhp)) / 100.0);
  const rhFromAh = (tc, ahVal) => {
    const sat = satPa(tc) * 2.16679 / (tc + 273.15);
    return Math.max(5.0, Math.min(100.0, 100.0 * ahVal / Math.max(1e-6, sat)));
  };
  const dewPointC = (tc, rhp) => {
    const r = Math.max(1e-3, Math.min(1.0, rhp / 100.0));
    const gamma = Math.log(r) + (17.27 * tc) / (tc + 237.3);
    return (237.3 * gamma) / (17.27 - gamma);
  };
  const enthalpyKjKg = (tc, rhp) => {
    const wKg = wFromRh(tc, rhp);
    return 1.006 * tc + wKg * (2501.0 + 1.86 * tc);
  };

  const standalone = hwOpts.standalone !== false;
  const regSpec = REGIONS[st.regionKey] || REGIONS.wageningen;
  const capTh = SHARED_PHYSICS_PARAMS.capTh * (gutterH / 4.5);
  const capMass = SHARED_PHYSICS_PARAMS.capMass;
  const hMass = SHARED_PHYSICS_PARAMS.hMass;
  const hMean = SHARED_PHYSICS_PARAMS.hMean * (gutterH / 4.5);
  // Standalone single Venlo glasshouse: all 4 walls + roof face outdoor air (no 20.7 C heated neighbor block!)
  // Research compartment block (standalone=false): 3 interior walls face heated neighbor compartments (uAdj=2.85).
  const uCov = (standalone ? 5.45 : SHARED_PHYSICS_PARAMS.uCov) * coverRatioScale * coverSpec.uMult;
  const uCovScale = (standalone ? 1.80 : SHARED_PHYSICS_PARAMS.uCovScale) * coverRatioScale * coverSpec.uMult;
  const uAdj = standalone ? 0.0 : SHARED_PHYSICS_PARAMS.uAdj;
  const kVent = SHARED_PHYSICS_PARAMS.kVent * ventAreaMult;
  const kVentSide = sideVentSpec === "large" ? 0.0042 : sideVentSpec === "std" ? 0.0026 : 0.0;
  const optCoverMult = coverSpec.tauMult * arSpec.tauBonus * whitewashMult;
  const tauSol = SHARED_PHYSICS_PARAMS.tauSol * optCoverMult;
  const kCo2V = SHARED_PHYSICS_PARAMS.kCo2V;

  const cropPhys = {
    cucumber:      { growRatio: 0.650, tAdj: 22.0, kTr: 0.70, aHd: 0.00095, aPar: 0.000020, hydro: 0.0,     lai0: 0.35 },
    cherry_tomato: { growRatio: 0.651, tAdj: 21.5, kTr: 1.60, aHd: 0.00088, aPar: 0.000018, hydro: 0.0,     lai0: 0.35 },
    lettuce:       { growRatio: 0.167, tAdj: 18.0, kTr: 2.20, aHd: 0.00080, aPar: 0.000016, hydro: 0.00055, lai0: 0.08 },
    dwarf_tomato:  { growRatio: 0.310, tAdj: 20.7, kTr: 3.06, aHd: 0.00075, aPar: 0.000016, hydro: 0.0,     lai0: 0.35 },
  }[cropKey] || { growRatio: 0.310, tAdj: 20.7, kTr: 3.06, aHd: 0.00075, aPar: 0.000016, hydro: 0.0, lai0: 0.35 };

  const es = Math.max(0, Math.min(100, act.es));
  const bs = Math.max(0, Math.min(100, act.bs));
  const se = es / 100.0;
  const sb = bs / 100.0;
  const ledFrac = ledMaxPar > 0 ? Math.max(0, Math.min(100, act.led)) / 100.0 : 0.0;
  // Exterior shade screen deploys OUTSIDE glass on hot sunny hours (blocks solar heat before entering; raised threshold avoids cool-day light loss)
  const extShadeActive = extShadePct > 0 && wth.rad > 500.0 && st.t >= 27.0;
  const extShadeMult = extShadeActive ? (1.0 - extShadePct / 100.0) : 1.0;
  // Inter-lighting activates alongside top LED or on low-light daytime when installed (high-wire & bench crops)
  const interLightActive = interLightMaxPar > 0 && (ledFrac >= 0.1 || (wth.rad > 10 && wth.rad < 260));
  const interLedFrac = interLightActive ? Math.max(ledFrac, wth.rad > 10 && wth.rad < 260 ? 0.75 : 0.0) : 0.0;
  const interParNow = interLightMaxPar * interLedFrac;
  const interElecW = interParNow / ledEfficacy;
  const trans = Math.max(0, (1.0 - esShade * se) * (1.0 - bsOpacity * sb));
  const tauTh = Math.max(0, (1.0 - esShade * se) * (1.0 - (cropKey === "lettuce" ? 0.35 : 0.55) * sb));
  const qSun = tauSol * extShadeMult * Math.max(0, wth.rad) * tauTh;
  const qLed = (ledElecMaxW * ledFrac + interElecW) * 0.72;
  // Single source of truth for natural indoor canopy PAR (includes cover, AR, whitewash, exterior shade & screens)
  const natParIn = 0.48 * optCoverMult * extShadeMult * Math.max(0, wth.parOut ?? wth.rad * 2.05) * trans;
  const par = natParIn + ledMaxPar * ledFrac + interParNow;

  let t = st.t;
  let tMass = (st.elapsedHours === 0 || st.tMass == null) ? st.t : st.tMass;
  let ah = absHum(t, st.rh ?? rhFromW(t, st.w));
  let co2 = st.co2;
  let hReq = st.hReq;
  const hAlpha = 1.0 - Math.exp(-dt_s / HEAT_TAU);
  hReq += hAlpha * (act.heat - hReq);
  const growPipeMult = growPipeSpec === "35" ? 1.44 : growPipeSpec === "28" ? 1.28 : 1.0;
  const growPipeActive = growPipeSpec !== "none" && hReq > 0.04;
  const qHeat = HEAT_MAX * 0.55 * pipeScale * growPipeMult * hReq;
  const heatJ = qHeat * dt_s;

  // Enable evaporative Pad & Fan cooling only if evaporating water can supply meaningfully cooler air.
  // Commercial physical interlock: when Pad & Fan runs, roof & side vents interlock closed so hot outdoor air doesn't backflow.
  let padFanActive = false;
  let gPad = 0, tPadAir = wth.tOut, ahPadAir = absHum(wth.tOut, wth.rhOut), padElecW = 0;
  if (padFanSpec !== "none" && t > 24.5 && wth.tOut > 19.0) {
    const high = padFanSpec === "high";
    const pad = evaporativePadSupply(wth.tOut, wth.rhOut, high ? 0.85 : 0.72);
    padFanActive = wth.tOut - pad.t >= 0.5 && t - pad.t >= 0.5;
    if (padFanActive) {
      gPad = (high ? 36.0 : 25.0) / 3600.0;
      padElecW = high ? 5.2 : 3.5;
      tPadAir = pad.t;
      ahPadAir = absHum(pad.t, pad.rh);
    }
  }

  const wind = Math.max(0.1, wth.wind);
  const effVentLee = padFanActive ? 0.0 : act.ventLee;
  const effVentWind = padFanActive ? 0.0 : act.ventWind;
  const sideVentOpen = !padFanActive && sideVentSpec !== "none" && t > 21.5 && (wth.rainIntensity || 0) < 0.2;
  const sideVentPct = sideVentOpen ? Math.min(100, Math.max(effVentLee, effVentWind, (t - 21.5) * 18.0)) : 0.0;
  const vl = Math.max(0, Math.min(1, effVentLee / 100.0));
  const vw = Math.max(0, Math.min(1, effVentWind / 100.0));
  const vEff = 0.65 * vl + 0.35 * vw;
  const scrVentBlock = cropKey === "lettuce"
    ? (1.0 - 0.80 * Math.pow(se, 1.6)) * (1.0 - 0.82 * Math.pow(sb, 1.6))
    : (1.0 - 0.72 * Math.pow(se, 3)) * (1.0 - 0.78 * Math.pow(sb, 3));
  const gLeak = leakageM3M2H / 3600.0;
  const gForced = forcedVentM3M2H / 3600.0;
  // Independent side-wall vent conductance (works even when roof vents are closed, interlocked closed during Pad & Fan)
  const gSide = kVentSide * (sideVentPct / 100.0) * (0.45 + 0.35 * wind);
  const gVent = gLeak + gForced + gSide + kVent * vEff * (0.45 + 0.35 * wind) * scrVentBlock;
  const uEff = uCov * (1.0 - 0.47 * se) * (1.0 - 0.50 * sb);

  // Modular Active Heat-Recovery Dehumidifier (removes moisture without opening vents & recovers latent heat!)
  const rhCurPre = rhFromAh(t, ah);
  const dehumActive = dehumSpec !== "none" && rhCurPre > 81.0;
  let mDehum = 0.0, qDehumRecov = 0.0, dehumElecW = 0.0;
  if (dehumActive) {
    const maxGm2h = dehumSpec === "high" ? 60.0 : 30.0;
    const fracD = Math.min(1.0, (rhCurPre - 80.0) / 10.0);
    mDehum = (maxGm2h * fracD) / 3600.0; // g/m2/s
    qDehumRecov = 0.75 * 2450.0 * mDehum; // latent heat recovery into greenhouse air
    dehumElecW = (dehumSpec === "high" ? 22.0 : 12.0) * fracD;
  }

  // Modular HAF Circulation Fans (continuous gentle mixing, breaks leaf boundary layer)
  const hafActive = hafFanSpec !== "none";
  const hafElecW = hafFanSpec === "high" ? 2.2 : hafFanSpec === "std" ? 1.2 : 0.0;
  const hafYieldMult = hafFanSpec === "high" ? 1.05 : hafFanSpec === "std" ? 1.03 : 1.0;

  const isClearedOnce = st.cropCleared || (harvestMode === "once" && st.harvestCount > 0);
  const ahSat = absHum(t, 100.0);
  const hd = Math.max(0.0, ahSat - ah);
  const laiEff = isClearedOnce ? 0.0 : Math.max(cropPhys.lai0, st.lai || cropPhys.lai0);
  const growRatioEff = cropPhys.growRatio * benchRatioScale;
  const lightInt = isClearedOnce ? 0.0 : (1.0 - Math.exp(-0.68 * laiEff));
  const mTrCrop = isClearedOnce ? 0.0 : (cropPhys.kTr * laiEff * growRatioEff * (cropPhys.aHd * hd + cropPhys.aPar * par));
  const mEvapHydro = cropPhys.hydro > 0 ? cropPhys.hydro * Math.max(0.25, 1.0 - 0.6 * lightInt) * hd : 0.0;
  const mFog = (act.fogRate || 0) * 1000.0; // kg/m2/s -> g/m2/s
  const mTrTotal = mTrCrop + mEvapHydro;
  const qLat = 2450.0 * (mTrTotal + mFog);

  // True White-Box Cover Node (explicit T_cover, T_sky longwave, wind convection & Lewis roof condensation)
  // Fully coupled into thermal & moisture integration (aligned with Python universal_microclimate.py)
  const cloudEff = Math.max(0.0, Math.min(1.0, wth.cloud ?? (wth.rhOut - 55.0) / 40.0));
  const tSkyC = wth.tOut - 10.0 * (1.0 - 0.65 * cloudEff);
  const scrTh = (1.0 - 0.47 * se) * (1.0 - 0.50 * sb);
  const scrVap = (1.0 - 0.65 * se) * (1.0 - 0.75 * sb);
  const hOutCov = (2.8 + 1.2 * wind) * uCovScale;
  const hRadCov = 4.6 * (coverSpec.eps / 0.85) * uCovScale;
  let tCoverC = 0.5 * (t + wth.tOut);
  let mCondLewis = 0.0;
  let hInCov = 3.0 * scrTh * uCovScale;
  for (let it = 0; it < 3; it++) {
    hInCov = Math.max(1.0, 1.86 * Math.pow(Math.abs(t - tCoverC), 1.0 / 3.0)) * scrTh * uCovScale;
    const ahCovSat = absHum(tCoverC, 100.0);
    mCondLewis = Math.max(0.0, (hInCov / 1206.0) * Math.max(0.0, ah - ahCovSat) * scrVap);
    tCoverC = (hInCov * t + hOutCov * wth.tOut + hRadCov * tSkyC + 2450.0 * mCondLewis) / Math.max(1.0, hInCov + hOutCov + hRadCov);
  }
  const qCovFromAir = hInCov * (t - tCoverC);
  const uLin = Math.abs(t - tCoverC) > 0.1 ? Math.max(0.3, Math.min(15.0, qCovFromAir / (t - tCoverC))) : 2.5 * uCovScale;

  const gTh = uLin + 1200.0 * (gVent + gPad) + uAdj + hMass;
  const tEq = (
    uLin * tCoverC + 1200.0 * gVent * wth.tOut + 1200.0 * gPad * tPadAir + uAdj * cropPhys.tAdj
    + hMass * tMass + qSun * 0.72 + qHeat + qLed + qDehumRecov - qLat
  ) / Math.max(1.0, gTh);
  const tBoundaryMass = standalone ? regSpec.tMean : cropPhys.tAdj;
  t += (1.0 - Math.exp(-gTh * dt_s / capTh)) * (tEq - t);
  tMass += (qSun * 0.28 + hMass * (t - tMass) + 0.45 * (tBoundaryMass - tMass)) * dt_s / capMass;

  const ahOut = absHum(wth.tOut, wth.rhOut);
  const gAirTot = gVent + gPad;
  const lastAch = (gAirTot / hMean) * 3600.0;
  const ahInlet = gAirTot > 1e-6 ? (gVent * ahOut + gPad * ahPadAir) / gAirTot : ahOut;
  // The same exchange rate controls both dilution and the source integral.
  // A different denominator discarded vapor (and sinks) in low-leakage houses.
  const waterSource = mTrTotal + mFog - mCondLewis - mDehum;
  const mixFraction = -Math.expm1(-gAirTot * dt_s / hMean);
  const sourceSecondsPerMetre = gAirTot > 0 ? mixFraction / gAirTot : dt_s / hMean;
  ah = Math.max(1.0, ah + mixFraction * (ahInlet - ah) + sourceSecondsPerMetre * waterSource);

  const co2In = (act.co2DoseRate || 0) * 1000.0 * 545.0; // kg/m2/s -> ppm*m/s
  const co2Upt = isClearedOnce ? 0.0 : ((0.00010 * laiEff * growRatioEff * par / (par + 260.0)) * 545.0);
  // Unified total air exchange (vents + side vents + forced + pad&fan) governs CO2 dilution too!
  const gC = Math.max(0.00045, gAirTot * kCo2V);
  co2 = Math.max(280.0, Math.min(1500.0, co2 + (1.0 - Math.exp(-gC * dt_s / hMean)) * (420.0 + (co2In - co2Upt) / gC - co2)));

  const rh = rhFromAh(t, ah);
  const w = wFromRh(t, rh);
  const vpd = vpdKpa(t, w);

  // Modular Multi-Crop Growth, Transpiration & Harvest Accounting (Dwarf Tomato / Cherry Tomato / Cucumber / Van Henten Lettuce)
  const dtDays = dt_s / 86400.0;
  const dtHours = dt_s / 3600.0;
  const gddInc = Math.max(0, t - cropSpec.tBase) * dtDays;
  const newGdd = st.gdd + (isClearedOnce ? 0 : gddInc);
  const progress = Math.min(1.0, 0.02 + newGdd / cropSpec.gddMature);
  const nextElapsedHours = (Math.round(st.elapsedHours * 3600) + dt_s) / 3600;
  const curDay = nextElapsedHours / 24.0;

  let newDry = st.dryBiomassKgM2;
  let onPlant = st.onPlantFruitKgM2;
  let harvested = st.harvestedYieldKgM2;
  let harvestCount = st.harvestCount;
  let newLai = st.lai;
  let newHeight = st.plantHeightM;
  let lettuceXns = st.lettuceXns ?? 0.04;
  let lettuceXs = st.lettuceXs ?? 0.12;
  let lettuceDmFrac = st.lettuceDmFrac ?? 0.042;

  const fCo2 = (co2 / (co2 + 340.0)) / (600.0 / 940.0);
  const fVpd = (vpd >= 0.35 && vpd <= 1.6) ? 1.0 : Math.max(0.55, 1.0 - 0.35 * Math.min(Math.abs(vpd - 0.35), Math.abs(vpd - 1.6)));

  // Irreversible heat-stress (pollen sterility / blossom drop >32.5 C, severe >34 C for fruiting crops; bolting/tipburn >26.5 C for lettuce)
  // and sustained high-humidity condensation disease decay (Botrytis / late blight at RH > 92% with active condensation)
  let heatStressFactor = st.heatStressFactor ?? 1.0;
  let highTempHours = st.highTempHours ?? 0.0;
  let highRhHours = st.highRhHours ?? 0.0;
  const tHeatCrit = cropKey === "lettuce" ? 26.5 : 32.5;
  const tHeatSevere = cropKey === "lettuce" ? 28.5 : 34.0;
  if (t > tHeatCrit) {
    highTempHours += dtHours;
    const excessC = t - tHeatCrit;
    const decayRate = t > tHeatSevere ? 0.0060 : 0.0028;
    heatStressFactor = Math.max(0.15, heatStressFactor * Math.exp(-decayRate * excessC * dtHours));
  }
  if (rh > 88.0) {
    highRhHours += dtHours;
    if (rh > 92.0 && mCondLewis > 0.002) {
      heatStressFactor = Math.max(0.15, heatStressFactor * Math.exp(-0.0040 * dtHours));
    }
  }

  if (isClearedOnce) {
    // Cleared greenhouse after once-over harvest: zero standing canopy, zero fruit accumulation
    onPlant = 0.0;
    newLai = 0.0;
  } else if (cropKey === "lettuce") {
    // Van Henten (1994) 2-state butterhead lettuce model + time-smoothed DM% + unified growing-area ratio
    const laiCanopy = Math.min(3.8, Math.max(0.05, 0.068 * lettuceXs * density));
    const lightIntL = 1.0 - Math.exp(-0.68 * laiCanopy);
    const fLight = lightIntL * (par / (par + 450.0));
    const fTemp = Math.max(0.20, 1.0 - Math.pow((t - 20.5) / 12.5, 2));
    const pGrossHead = 0.173 * fLight * (co2 / (co2 + 200.0)) * fTemp * fVpd * heatStressFactor * (25.0 / Math.max(12, density)) * dtHours;
    const q10 = Math.pow(2.0, (t - 20.0) / 10.0);
    const rMaint = 0.00062 * lettuceXs * q10 * dtHours;
    const rGrMax = 0.020 * q10 * dtHours;
    const rGr = Math.min(rGrMax * (lettuceXns / Math.max(1e-6, lettuceXns + 0.35 * lettuceXs)) * lettuceXs, Math.max(0, lettuceXns * 0.65));
    lettuceXns = Math.max(0.005, lettuceXns + pGrossHead - rMaint - rGr / 0.80);
    lettuceXs = Math.max(0.05, lettuceXs + rGr);
    // Time-smoothed dry matter fraction (3-day physiological memory prevents instantaneous cloud-induced fresh-weight jumps)
    const parEff = Math.min(155.0, par);
    const dmTarget = Math.max(0.034, Math.min(0.052, 0.031 + 0.000055 * parEff + 0.0007 * Math.max(0, hd - 4.0) - 0.0008 * Math.max(0, t - 18.0)));
    const dmAlpha = 1.0 - Math.exp(-dt_s / (3.0 * 86400.0));
    lettuceDmFrac = lettuceDmFrac + dmAlpha * (dmTarget - lettuceDmFrac);
    const fwHeadG = (lettuceXs + lettuceXns) / lettuceDmFrac;
    const benchFrac = growRatioEff; // Unified with transpiration growing-area ratio (0.167 * benchRatioScale)
    onPlant = (fwHeadG * density * benchFrac) / 1000.0;
    newDry = ((lettuceXs + lettuceXns) * density * benchFrac) / 1000.0;
    newLai = laiCanopy;
    newHeight = cropSpec.minHeightM + (cropSpec.maxHeightM - cropSpec.minHeightM) * Math.min(1.0, Math.pow(fwHeadG / 320.0, 0.45));
  } else if (cropKey === "cucumber" || cropKey === "cherry_tomato") {
    // High-wire fruiting crops with real stem-density -> LAI -> light-interception coupling
    const isCuc = cropKey === "cucumber";
    const maxLaiBase = isCuc ? 4.2 : 3.7;
    const refDens = isCuc ? 2.0 : 5.0;
    const densScale = Math.pow(Math.max(0.5, density) / refDens, 0.55);
    const dmFrac = isCuc ? 0.038 : 0.082;
    const gddFruitStart = isCuc ? 200.0 : 380.0;
    const kDry = isCuc ? 3.25e-9 : 2.35e-9;
    newLai = Math.min(maxLaiBase * 1.45, (0.35 + (maxLaiBase - 0.35) * (1.0 - Math.exp(-curDay / (isCuc ? 26.0 : 38.0)))) * densScale);
    const fTemp = Math.exp(-Math.pow((t - cropSpec.tOpt) / 8.5, 2));
    const absorbedPar = par * (1.0 - Math.exp(-0.72 * newLai));
    const dDry = kDry * absorbedPar * fTemp * fCo2 * fVpd * benchRatioScale * dt_s;
    newDry = Math.max(0.02, st.dryBiomassKgM2 + Math.max(0, dDry - 0.011 * st.dryBiomassKgM2 * dtDays));
    if (newGdd > gddFruitStart) {
      const fruitFrac = isCuc ? 0.68 : 0.58;
      const thermalSink = isCuc ? 1.0 : Math.max(0.55, 1.0 - 0.06 * Math.max(0.0, t - 26.5));
      onPlant += (Math.max(0, dDry) * fruitFrac * thermalSink * heatStressFactor) / dmFrac;
    }
    newHeight = cropSpec.minHeightM + (cropSpec.maxHeightM - cropSpec.minHeightM) * Math.pow(progress, 0.72);
  } else {
    // Potted Dwarf Tomato F1 1284 (AGC #4) — aligned spacing crowding & mild light saturation
    const densityNorm = density / 24.0;
    const crowdingPenalty = 1.0 / (1.0 + 0.18 * Math.max(0, densityNorm - 1.0));
    const fTemp = Math.exp(-Math.pow((t - 22.0) / 8.5, 2));
    const absorbedPar = (par / (1.0 + par / 1350.0)) * (1.0 - Math.exp(-0.72 * st.lai));
    const dDry = 2.55e-9 * absorbedPar * fTemp * fCo2 * fVpd * crowdingPenalty * benchRatioScale * dt_s;
    const maint = 0.012 * st.dryBiomassKgM2 * dtDays;
    newDry = Math.max(0.02, st.dryBiomassKgM2 + Math.max(0, dDry - maint));
    const fruitFrac = progress < 0.26 ? 0.0 : Math.min(0.66, (progress - 0.26) * 1.5);
    onPlant += (Math.max(0, dDry) * fruitFrac * heatStressFactor) / 0.068;
    newLai = Math.min(4.0, (0.28 + 2.75 * Math.pow(progress, 0.72)) * Math.pow(densityNorm, 0.45));
    newHeight = 0.09 + 0.33 * Math.pow(progress, 0.75) * (1.0 + 0.08 * Math.max(0, densityNorm - 1.0));
  }

  let cropCleared = isClearedOnce;
  if (!cropCleared && harvestMode === "batch" && progress >= 0.48 && onPlant >= (cropKey === "cucumber" ? 0.8 : 0.35)) {
    const pick = onPlant * 0.65;
    harvested += pick;
    onPlant -= pick;
    harvestCount += 1;
  } else if (harvestMode === "once" && harvestCount === 0 && curDay >= harvestDay && onPlant > 0.01) {
    harvested += onPlant;
    onPlant = 0.0;
    cropCleared = true;
    harvestCount += 1;
  }

  let stage = cropSpec.stages[0];
  if (cropCleared) {
    stage = "已清园采收";
    newLai = 0;
    newHeight = 0;
    newDry = 0;
  }
  else if (progress >= 0.62) stage = cropSpec.stages[3];
  else if (progress >= 0.36) stage = cropSpec.stages[2];
  else if (progress >= 0.14) stage = cropSpec.stages[1];

  const inBand = cropKey === "lettuce"
    ? (t >= 12.0 && t <= 24.0 && rh >= 45.0 && rh <= 88.0)
    : (t >= 16.5 && t <= 27.0 && rh >= 45.0 && rh <= 88.0);

  // Track daily natural indoor solar DLI (mol/m2/day, rolled over at 07:00) for IDEAS off-peak LED logic
  const dayResetIdx = Math.floor((nextElapsedHours + 17.0) / 24.0);
  // Forcing is sampled at the start of the step. Credit [06:55,07:00)
  // to the day ending at 07:00, and never replace the seed with a partial first day.
  let daylightSumMol = (st.daylightSumMol ?? 0.0) + natParIn * dt_s * 1e-6;
  let prevDaylightSumMol = st.prevDaylightSumMol ?? 9.0;
  let lastDliResetDay = Math.max(0, st.lastDliResetDay ?? Math.floor((st.elapsedHours + 17.0) / 24.0));
  if (dayResetIdx > lastDliResetDay) {
    if (lastDliResetDay > 0) prevDaylightSumMol = daylightSumMol;
    daylightSumMol = 0.0;
    lastDliResetDay = dayResetIdx;
  }

  // Reuse coupled Cover Node telemetry (T_cover, T_sky, mCondLewis, hOutCov, hRadCov) for real-time flux view
  const tDewC = dewPointC(t, rh);
  const qCovConvWm2 = hOutCov * (tCoverC - wth.tOut);
  const qCovLwWm2 = hRadCov * (tCoverC - tSkyC);
  const uEffDisp = Math.abs(t - wth.tOut) > 0.5 ? Math.max(0.4, Math.min(12.0, qCovFromAir / (t - wth.tOut))) : uEff;
  const qVentSensWm2 = 1200.0 * gVent * (t - wth.tOut) + 1200.0 * gPad * (t - tPadAir);
  const ventMoistGm2s = gAirTot * (ah - ahInlet);
  const qVentLatWm2 = 2450.0 * ventMoistGm2s;
  const qFloorWm2 = hMass * (tMass - t);
  const cropSwrAbsWm2 = qSun * 0.72 * lightInt;
  const growPipeLeafBoost = growPipeActive ? (growPipeSpec === "35" ? 1.0 : 0.6) : 0.0;
  const hafDewMargin = hafFanSpec === "high" ? 0.9 : hafFanSpec === "std" ? 0.5 : 0.0;
  const tLeafC = t + growPipeLeafBoost + Math.max(-2.2, Math.min(3.2, (cropSwrAbsWm2 + qLed * 0.45 - 2450.0 * mTrCrop) / Math.max(18.0, 28.0 * Math.max(0.6, laiEff))));
  const roofWet = tCoverC < tDewC + 0.1;
  const leafWet = !isClearedOnce && tLeafC < tDewC + 0.4 - hafDewMargin;
  const roofCondGm2h = mCondLewis * 3600.0;
  const trGm2h = mTrCrop * 3600.0;
  const hydroEvapGm2h = mEvapHydro * 3600.0;
  const co2SupplyGm2h = (act.co2DoseRate || 0) * 3600.0 * 1000.0;
  const co2VentLossGm2h = gC * ((co2 - 420.0) / 545.0) * 3600.0;
  const co2UptakeGm2h = (co2Upt / 545.0) * 3600.0;
  const grossPhotGm2h = co2UptakeGm2h * 1.32;

  // 3-layer Beer-Lambert canopy profile (Top / Mid / Bottom) matching Kassim 5
  const kExt = 0.68;
  const laiLayer = laiEff / 3.0;
  const parTop = Math.max(0, par - interParNow * 0.65);
  const canopyLayers = [0, 1, 2].map((idx) => {
    const cumLai = (idx + 0.5) * laiLayer;
    const layerPar = parTop * Math.exp(-kExt * cumLai) + (idx === 1 ? interParNow * 0.65 : idx === 2 ? interParNow * 0.35 : 0.0);
    const layerFrac = idx === 0 ? 0.48 : idx === 1 ? 0.32 : 0.20;
    const lTr = trGm2h * layerFrac;
    const lLat = (lTr / 3600.0) * 2450.0;
    const lTleaf = tLeafC + (idx === 0 ? 0.25 : idx === 2 ? -0.20 : 0.0);
    const lVpd = Math.max(0.02, vpdKpa(lTleaf, w));
    const lPhot = grossPhotGm2h * (layerPar / Math.max(1e-3, parTop * (Math.exp(-kExt * 0.5 * laiLayer) + Math.exp(-kExt * 1.5 * laiLayer) + Math.exp(-kExt * 2.5 * laiLayer)) + interParNow));
    return {
      name: idx === 0 ? "上层" : idx === 1 ? "中层" : "下层",
      tLeafC: +lTleaf.toFixed(1),
      par: +layerPar.toFixed(0),
      trGm2h: +lTr.toFixed(1),
      latentWm2: +lLat.toFixed(1),
      vpdKpa: +lVpd.toFixed(3),
      grossPhotGm2h: +lPhot.toFixed(2),
      wet: !isClearedOnce && lTleaf < tDewC + 0.4 - hafDewMargin,
    };
  });

  const fanElecW = forcedVentM3M2H * 0.18 + padElecW + dehumElecW + hafElecW;
  const fluxes = {
    tSkyC: +tSkyC.toFixed(1),
    tCoverC: +tCoverC.toFixed(1),
    tDewC: +tDewC.toFixed(1),
    tLeafC: +tLeafC.toFixed(1),
    tFloorC: +tMass.toFixed(1),
    pipeSupplyC: +(t + hReq * 52.0).toFixed(1),
    pipeReturnC: +(t + hReq * 42.0).toFixed(1),
    uEffWm2K: +uEffDisp.toFixed(2),
    roofWet,
    leafWet,
    roofCondGm2h: +roofCondGm2h.toFixed(1),
    qSunWm2: +qSun.toFixed(1),
    qLedWm2: +qLed.toFixed(1),
    qPipeWm2: +qHeat.toFixed(1),
    qCovConvWm2: +qCovConvWm2.toFixed(1),
    qCovLwWm2: +qCovLwWm2.toFixed(1),
    qVentSensWm2: +qVentSensWm2.toFixed(1),
    qVentLatWm2: +qVentLatWm2.toFixed(1),
    qLatCropWm2: +(2450.0 * mTrTotal).toFixed(1),
    qFloorWm2: +qFloorWm2.toFixed(1),
    cropSwrAbsWm2: +cropSwrAbsWm2.toFixed(1),
    trGm2h: +trGm2h.toFixed(1),
    hydroEvapGm2h: +hydroEvapGm2h.toFixed(1),
    ventFlowM3M2h: +(gAirTot * 3600.0).toFixed(1),
    ventMoistGm2h: +(ventMoistGm2s * 3600.0).toFixed(1),
    co2SupplyGm2h: +co2SupplyGm2h.toFixed(2),
    co2VentLossGm2h: +co2VentLossGm2h.toFixed(2),
    co2UptakeGm2h: +co2UptakeGm2h.toFixed(2),
    grossPhotGm2h: +grossPhotGm2h.toFixed(2),
    ahInGm3: +ah.toFixed(1),
    ahOutGm3: +ahOut.toFixed(1),
    vdGm3: +hd.toFixed(1),
    vpdKpa: +vpd.toFixed(2),
    enthalpyInKjKg: +enthalpyKjKg(t, rh).toFixed(1),
    enthalpyOutKjKg: +enthalpyKjKg(wth.tOut, wth.rhOut).toFixed(1),
    trParPct: +(48.0 * optCoverMult * extShadeMult * trans).toFixed(1),
    forcedVentM3M2H,
    interLightActive,
    interParNow: +interParNow.toFixed(0),
    extShadeNow: extShadeActive ? extShadePct : 0,
    sideVentPct: +sideVentPct.toFixed(0),
    padFanActive,
    dehumActive,
    hafActive,
    growPipeActive,
    canopyLayers,
  };

  return {
    regionKey: st.regionKey || "wageningen",
    cropKey,
    elapsedHours: nextElapsedHours,
    daylightSumMol,
    prevDaylightSumMol,
    lastDliResetDay,
    t,
    tMass,
    w,
    rh,
    co2,
    par,
    hReq,
    pipeTempC: t + hReq * 48.0,
    es,
    bs,
    ventLee: effVentLee,
    ventWind: effVentWind,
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
    lettuceXns,
    lettuceXs,
    lettuceDmFrac,
    onPlantFruitKgM2: onPlant,
    harvestedYieldKgM2: harvested,
    yieldFreshKgM2: harvested + onPlant,
    harvestCount,
    cropCleared,
    heatMjM2: st.heatMjM2 + heatJ / 1e6,
    ledKwhM2: st.ledKwhM2 + ((ledElecMaxW * ledFrac + interElecW) * dt_s) / 3600000.0,
    equipKwhM2: (st.equipKwhM2 || 0) + (fanElecW * dt_s) / 3600000.0,
    co2KgM2: st.co2KgM2 + act.co2DoseRate * dt_s,
    totalSteps: st.totalSteps + 1,
    inBandSteps: st.inBandSteps + (inBand ? 1 : 0),
    heatStressFactor,
    highTempHours,
    highRhHours,
    fluxes,
  };
}

// Sample an ERA5 / WUR AGC hourly real-weather pack at arbitrary elapsedHours (linear interpolation to 5-min steps).
export function sampleRealWeatherPack(pack, elapsedHours, regionKey = "wageningen") {
  const rows = pack?.rows;
  if (!rows || !rows.length) {
    throw new RangeError("Invalid real weather pack");
  }
  const n = rows.length;
  const hRaw = Number.isFinite(elapsedHours) ? elapsedHours : 0;
  const hWrap = ((hRaw % n) + n) % n;
  const i0 = Math.floor(hWrap) % n;
  const i1 = (i0 + 1) % n;
  const frac = hWrap - Math.floor(hWrap);
  const r0 = rows[i0];
  const r1 = rows[i1];
  const lerp = (a, b) => a + frac * (b - a);
  const tOut = lerp(Number(r0[1]), Number(r1[1]));
  const rhOut = Math.max(5.0, Math.min(100.0, lerp(Number(r0[2]), Number(r1[2]))));
  const rad = Math.max(0.0, lerp(Number(r0[3]), Number(r1[3])));
  const parOut = Math.max(0.0, lerp(Number(r0[4]), Number(r1[4])));
  const wind = Math.max(0.1, lerp(Number(r0[5]), Number(r1[5])));
  const rainVal = Math.max(0.0, lerp(Number(r0[6] || 0), Number(r1[6] || 0)));
  const rainIntensity = rainVal > 0.01 ? Math.max(0.25, Math.min(1.0, rainVal / 4.0)) : 0.0;
  const cloud = rainIntensity > 0.1 ? 0.92 : Math.max(0.1, Math.min(0.95, (rhOut - 35.0) / 60.0));
  let baseHour = ((hRaw % 24) + 24) % 24;
  let doy = 180;
  if (typeof r0[0] === "string") {
    const m = r0[0].match(/(\d{4})-(\d{2})-(\d{2})\s+(\d{2}):(\d{2})/);
    if (m) {
      const dtObj = new Date(Date.UTC(parseInt(m[1], 10), parseInt(m[2], 10) - 1, parseInt(m[3], 10)));
      doy = dayOfYear(dtObj);
      baseHour = (parseInt(m[4], 10) + parseInt(m[5], 10) / 60 + frac) % 24;
    } else {
      const hm = r0[0].match(/(\d{2}):(\d{2})/);
      if (hm) baseHour = (parseInt(hm[1], 10) + parseInt(hm[2], 10) / 60 + frac) % 24;
    }
  }
  const reg = REGIONS[regionKey] || REGIONS.wageningen;
  const lat = Number.isFinite(pack?.meta?.lat) ? pack.meta.lat : reg.lat;
  const sun = solarPosition(lat, doy, baseHour);
  let weatherType = "sunny";
  let weatherLabel = "☀️ 晴天";
  if (rainIntensity > 0.1) {
    if (tOut <= 0.5) {
      weatherType = "snowy";
      weatherLabel = "❄️ 下雪";
    } else {
      weatherType = "rainy";
      weatherLabel = "🌧️ 雨天";
    }
  } else if (wind > 8.5) {
    weatherType = "windy";
    weatherLabel = "💨 大风";
  } else if (cloud > 0.65) {
    weatherType = "overcast";
    weatherLabel = "☁️ 阴天";
  } else if (cloud > 0.35) {
    weatherType = "partly_cloudy";
    weatherLabel = "⛅ 多云";
  }
  return {
    localHour: baseHour,
    weather: { tOut, rhOut, rad, parOut, wind, rainIntensity, cloud, sun, weatherType, weatherLabel, isRealWeather: true },
  };
}

// Live stepping, replay and instant A/B use the same clock and input boundary.
export function simulationInputAt(state, regionKey, startMs, weatherMode = "auto", dtS = SIM_STEP_S) {
  if (typeof weatherMode === "function") return weatherMode(state, dtS);
  if (weatherMode && typeof weatherMode === "object" && weatherMode.type === "real" && weatherMode.pack?.rows?.length) {
    const sampled = sampleRealWeatherPack(weatherMode.pack, state.elapsedHours, regionKey);
    return { state, weather: sampled.weather, localHour: sampled.localHour, dtS };
  }
  const date = new Date(startMs + Math.round(state.elapsedHours * 3600) * 1000);
  const localHour = date.getUTCHours() + date.getUTCMinutes() / 60 + date.getUTCSeconds() / 3600;
  const weather = applyWeatherMode(outdoorWeatherAt(regionKey, date, localHour), weatherMode);
  return { state, weather, localHour, dtS };
}

export function harvestCurrentCrop(state, harvestMode) {
  if (state.cropCleared || !(state.onPlantFruitKgM2 > 0.001)) return state;
  const harvestedYieldKgM2 = state.harvestedYieldKgM2 + state.onPlantFruitKgM2;
  const updated = {
    ...state, onPlantFruitKgM2: 0, harvestedYieldKgM2, yieldFreshKgM2: harvestedYieldKgM2,
    harvestCount: state.harvestCount + 1,
  };
  if (harvestMode !== "once") return updated;
  const fluxes = state.fluxes && {
    ...state.fluxes, leafWet: false, cropSwrAbsWm2: 0, trGm2h: 0,
    qLatCropWm2: (state.fluxes.hydroEvapGm2h ?? 0) * 2450 / 3600,
    co2UptakeGm2h: 0, grossPhotGm2h: 0,
    canopyLayers: state.fluxes.canopyLayers?.map(layer => ({
      ...layer, wet: false, trGm2h: 0, latentWm2: 0, grossPhotGm2h: 0,
    })),
  };
  return { ...updated, cropCleared: true, stage: "已清园采收", lai: 0,
    plantHeightM: 0, dryBiomassKgM2: 0, ...(fluxes ? {fluxes} : {}) };
}

export function simulateTransition(input, stratObj, cropOpts = {}, hwOpts = {}) {
  const { state, weather, localHour, dtS } = input;
  const act = computeStrategyAction(state, weather, localHour, stratObj, hwOpts);
  let next = stepGreenhouse(state, weather, act, dtS, cropOpts, hwOpts);
  if (cropOpts.manualHarvestSeconds?.includes(Math.round(next.elapsedHours * 3600))) {
    next = harvestCurrentCrop(next, cropOpts.harvestMode);
  }
  return { state: next, action: act };
}

function parseScenarioDate(date) {
  if (typeof date !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(date)) {
    throw new RangeError("Invalid simulation start date");
  }
  const parsed = new Date(date + "T00:00:00Z");
  if (!Number.isFinite(parsed.getTime()) || parsed.toISOString().slice(0, 10) !== date) {
    throw new RangeError("Invalid simulation start date");
  }
  return parsed;
}

export function initializeScenario(regionKey, startDateStr, cropOpts = {}, initialWeather = null) {
  const startDate = parseScenarioDate(startDateStr);
  const cropKey = cropOpts.cropKey || "dwarf_tomato";
  return createInitialState(startDate, regionKey, resolveDensityAtDay(0, { ...cropOpts, cropKey }), cropKey, initialWeather);
}

export function runFullSimulation(regionKey, startDateStr, durationDays, stratObj, cropOpts = {}, hwOpts = {}, stopAtHours = null, weatherMode = "auto", dtS = SIM_STEP_S) {
  if (!Number.isInteger(dtS) || dtS <= 0 || 86400 % dtS !== 0) throw new RangeError("Invalid simulation step");
  if (!Number.isFinite(durationDays) || durationDays < 0 ||
      (stopAtHours != null && (!Number.isFinite(stopAtHours) || stopAtHours < 0))) {
    throw new RangeError("Invalid simulation duration");
  }
  const startMs = parseScenarioDate(startDateStr).getTime();
  const cropSpec = CROPS[cropOpts.cropKey] || CROPS.dwarf_tomato;
  const firstWeather = typeof weatherMode === "function"
    ? weatherMode({ elapsedHours: 0 }, dtS).weather
    : (weatherMode && typeof weatherMode === "object" && weatherMode.type === "real" && weatherMode.pack?.rows?.length)
      ? sampleRealWeatherPack(weatherMode.pack, 0, regionKey).weather
      : null;
  let st = initializeScenario(regionKey, startDateStr, cropOpts, firstWeather);
  const maxHours = stopAtHours != null ? Math.max(0, Math.min(durationDays * 24, stopAtHours)) : durationDays * 24;
  // Only complete steps; never advance beyond the requested duration.
  const totalSteps = Math.floor((maxHours * 3600 + 1e-7) / dtS);
  if (!Number.isSafeInteger(totalSteps)) throw new RangeError("Simulation step count is out of range");
  const stride = Math.max(1, Math.floor(Math.max(1, totalSteps) / 240));
  const initialWth = simulationInputAt(st, regionKey, startMs, weatherMode, dtS).weather;
  const history = { hours: [0], tIn: [st.t], tOut: [initialWth.tOut], rh: [st.rh], rhOut: [initialWth.rhOut],
    par: [st.par], parOut: [initialWth.parOut], co2: [st.co2], heat: [0], vent: [0] };
  let lastWth = initialWth, lastInput = null;
  let lastAct = { heat: 0, ventLee: 0, ventWind: 0, es: 0, bs: 0, led: 0, co2DoseRate: 0, fogRate: 0 };
  for (let i = 0; i < totalSteps; i++) {
    lastInput = simulationInputAt(st, regionKey, startMs, weatherMode, dtS);
    const { state, action: act } = simulateTransition(lastInput, stratObj, cropOpts, hwOpts);
    st = state;
    const wth = lastInput.weather;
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
  const equipKwh = st.equipKwhM2 || 0.0;
  const totalElecKwh = st.ledKwhM2 + equipKwh;
  const revenue = st.yieldFreshKgM2 * cropSpec.priceEurKg;
  const energyCost = heatKwh * 0.09 + totalElecKwh * 0.26 + st.co2KgM2 * 0.30;
  return {
    finalState: st,
    lastInput,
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
      equipKwhM2: equipKwh,
      totalElecKwhM2: totalElecKwh,
      co2KgM2: st.co2KgM2,
      comfortPct: st.totalSteps > 0 ? (100.0 * st.inBandSteps) / st.totalSteps : 100.0,
      netReturnEurM2: revenue - energyCost,
      stage: st.stage,
      heightM: st.plantHeightM,
    },
  };
}
