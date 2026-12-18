/**
 * Lightweight Bilingual (ZH / EN) i18n helper for Greenhouse Digital Twin Platform.
 * Supports `?lang=en` / `?lang=zh` URL param, localStorage persistence, and instant DOM translation
 * without altering any internal simulation keys or physics logic.
 */

const EXACT_MAP = {
  // Brand & Nav
  "温室模拟平台": "Greenhouse Digital Twin",
  "单温室模拟": "Single Greenhouse",
  "四届自主温室挑战赛": "4 AGC Editions Benchmark",
  "四届自主温室挑战赛 · 全周期对比": "4 AGC Editions · Full-Cycle Benchmark",
  "导入 .glb": "Import .glb",

  // Transport & Calendar
  "⏸ 暂停": "⏸ Pause",
  "▶ 运行": "▶ Run",
  "▶ 播放": "▶ Play",
  "单步": "Step",
  "一键跑完": "Run All",
  "重置": "Reset",
  "第": "Day",
  "天": "",
  "一": "Mo", "二": "Tu", "三": "We", "四": "Th", "五": "Fr", "六": "Sa", "日": "Su",
  "1× 慢速": "1× Slow",
  "4× 常规": "4× Normal",
  "12× 快速": "12× Fast",
  "40× 极速": "40× Fast+",
  "正在重算…": "Recalculating…",
  "正在计算全周期预计值…": "Computing full cycle…",
  "正在后台计算各策略…": "Comparing strategies…",
  "条件已变化，请重新运行策略对比。": "Settings changed — click above to re-run comparison.",
  "全周期天气（更改后重算）": "Cycle Weather (recomputes)",
  "产值减能源与 CO₂": "Rev − Energy/CO₂",
  "毛收益": "Gross Margin",
  "产量": "Yield",
  "供热": "Heat",
  "电耗": "Elec",
  "总电耗": "Total Elec",
  "仅扣除供热、用电及 CO₂ 成本；不含人工、设备和其他成本": "Revenue minus heating, electricity & CO₂ costs only (excludes labor/CapEx).",

  // Left panel sections & labels
  "1. 地区与时间": "1. Location & Schedule",
  "模拟地区": "Region",
  "荷兰 · 瓦赫宁根 (52.0°N)": "Wageningen, NL (52.0°N)",
  "中国 · 北京 (39.9°N)": "Beijing, CN (39.9°N)",
  "中国 · 上海 (31.2°N)": "Shanghai, CN (31.2°N)",
  "中国 · 昆明 (25.0°N)": "Kunming, CN (25.0°N)",
  "西班牙 · 阿尔梅里亚 (36.8°N)": "Almeria, ES (36.8°N)",
  "加拿大 · 利明顿 (42.0°N)": "Leamington, CA (42.0°N)",
  "起始日期": "Start Date",
  "室外天气": "Outdoor Weather",
  "真实历史气象 (ERA5 / AGC)": "Real Historical (ERA5 / AGC)",
  "自动演变": "Auto (Synthetic)",
  "晴天": "Sunny",
  "多云": "Partly Cloudy",
  "阴天": "Overcast",
  "雨天": "Rainy",
  "下雪": "Snowy",
  "大风": "Windy",
  "雾天": "Foggy",
  "☀️ 晴天": "☀️ Sunny",
  "⛅ 多云": "⛅ Cloudy",
  "☁️ 阴天": "☁️ Overcast",
  "🌧️ 雨天": "🌧️ Rainy",
  "❄️ 下雪": "❄️ Snowy",
  "💨 大风": "💨 Windy",
  "🌫️ 雾天": "🌫️ Foggy",
  "模拟时长": "Duration",
  "1 天": "1 Day",
  "7 天": "7 Days",
  "30 天": "30 Days",
  "45 天": "45 Days",
  "60 天": "60 Days",
  "90 天": "90 Days",
  "120 天": "120 Days",

  "2. 作物、密度与采收": "2. Crop, Density & Harvest",
  "种植作物": "Crop Species",
  "矮生番茄": "Dwarf Tomato",
  "樱桃番茄": "Cherry Tomato",
  "黄瓜": "Cucumber",
  "水培生菜": "Hydroponic Lettuce",
  "+ 添加扩距节点": "+ Add Spacing Stage",
  "采收方式": "Harvest Mode",
  "一次性清园采收": "Once-Over Harvest",
  "成熟分批采收": "Batch Harvesting",
  "计划采收日": "Target Harvest Day",
  "立即手动采收": "Harvest Now",

  "3. 环控策略": "3. Climate Control Strategy",
  "平衡稳健": "Balanced",
  "高产强化": "High Yield",
  "节能低碳": "Eco Saving",
  "自定义": "Custom",
  "IDEAS 冠军策略": "IDEAS Champion",
  "平衡稳健策略": "Balanced Strategy",
  "高产强化策略": "High-Yield Strategy",
  "节能低碳策略": "Eco-Saving Strategy",
  "自定义策略": "Custom Strategy",
  "当前自定义": "Current Custom",
  "白昼供热": "Day Heating",
  "夜间供热": "Night Heating",
  "通风设定": "Ventilation",
  "最小开窗 / 最低管温": "Min Vent / Min Pipe",
  "最高湿度 / HD": "Max RH / HD Setpoint",
  "CO₂ 目标": "CO₂ Target",
  "LED 调光上限": "LED Max Dimming",
  "保温幕闭合": "Energy Screen",
  "滴灌间隔": "Irrigation Interval",
  "夜间补光启用遮光幕": "Close Blackout Screen w/ Night LED",

  // Hardware retrofit
  "温室硬件改造": "Greenhouse Hardware & Retrofits",
  "温室尺寸与布局": "Dimensions & Layout",
  "宽度": "Width",
  "进深": "Length",
  "天沟高": "Gutter H",
  "屋顶跨数": "Spans",
  "苗床数": "Benches",
  "单床宽": "Bench W",
  "单床长": "Bench L",
  "LED 盏数": "LED Count",
  "跨": "sp",
  "张": "pcs",
  "盏": "pcs",
  "执行器与硬件参数": "Actuators & Equipment",
  "顶光 LED 补光（0=未安装）": "Top LED Lighting (0 = None)",
  "未安装顶光 (0 μmol/m²/s · 0电耗)": "No Top LED (0 μmol/m²/s · 0 kWh)",
  "Fluence VYPR 4i (200 μmol/m²/s)": "Fluence VYPR 4i (200 μmol/m²/s)",
  "高密补光 (300 μmol/m²/s)": "High Intensity (300 μmol/m²/s)",
  "经济型 (120 μmol/m²/s)": "Economy (120 μmol/m²/s)",
  "最大光强": "Max PAR",
  "光效": "Efficacy",
  "供暖管道与株间加热": "Heating Pipes & Grow Pipe",
  "Ø51 mm 标准轨管 (1.00×)": "Ø51 mm Rail Pipe (1.00×)",
  "Ø38 mm 细管 (0.76×)": "Ø38 mm Slim Pipe (0.76×)",
  "Ø63 mm 大口径 (1.26×)": "Ø63 mm Heavy Pipe (1.26×)",
  "最高管温": "Max Pipe T",
  "株间加热管": "Grow Pipe",
  "未安装": "None",
  "屋顶天窗": "Roof Vents",
  "标准 1.0×": "Standard 1.0×",
  "加大 1.35×": "Large 1.35×",
  "密网 0.75×": "Insect Net 0.75×",
  "侧边通风": "Side Vents",
  "双侧侧窗 (+35%)": "Dual Side Vents (+35%)",
  "大口侧窗 (+60%)": "Wide Side Vents (+60%)",
  "双层帘幕": "Dual Screens",
  "保温幕透光": "Energy Scr Trans.",
  "遮光幕遮光": "Blackout Opacity",
  "CO₂ 与喷雾": "CO₂ & Fogging",
  "CO₂ 上限": "CO₂ Capacity",
  "喷雾上限": "Fog Capacity",
  "围护覆盖与光学改造": "Glazing & Envelope",
  "单层浮法玻璃 (U 1.00× · 透光 1.00×)": "Single Clear Glass (U 1.00× · τ 1.00×)",
  "双层中空玻璃 (U 0.62× · 透光 0.88×)": "Double Glazing (U 0.62× · τ 0.88×)",
  "PO 防滴农膜 (U 1.08× · 透光 0.92×)": "PO Film (U 1.08× · τ 0.92×)",
  "中空 PC 阳光板 (U 0.66× · 透光 0.82×)": "Polycarbonate Sheet (U 0.66× · τ 0.82×)",
  "AR 增透膜": "AR Coating",
  "无镀膜": "None",
  "单面 AR (+3.5%)": "Single AR (+3.5%)",
  "双面 AR (+6.5%)": "Double AR (+6.5%)",
  "夏季刷白": "Whitewash",
  "气密漏风": "Infiltration",
  "主动风机": "Exhaust Fan",
  "株间补光与主动环控扩展模块": "Inter-lighting & Active HVAC Modules",
  "株间 LED 强度（0=未安装）": "Inter-lighting PAR (0 = None)",
  "环流风机": "HAF Fans",
  "标准环流": "Standard HAF",
  "强化环流": "High HAF",
  "湿帘降温": "Pad & Fan",
  "标准湿帘 72%": "Standard Pad 72%",
  "高效湿帘 85%": "High-Eff Pad 85%",
  "热回收除湿": "Dehumidifier",
  "外遮阳网": "Ext. Shade",
  "50% 外遮阳": "50% Ext. Shade",
  "70% 强外遮阳": "70% Ext. Shade",
  "恢复出厂配置": "Reset Hardware Defaults",

  // Center viewport & HUD
  "3D 能量流": "3D Energy Flux",
  "对比差异": "Compare (Diff)",
  "Δ 对比中（点击退出）": "Δ Diff Active (Exit)",
  "全景视角": "Overview",
  "内部通道": "Aisle",
  "植株特写": "Crop Close-up",
  "屋顶天窗": "Roof Vents",
  "双层帘幕": "Dual Screens",
  "室内温度": "Indoor Temp",
  "室内湿度": "Indoor RH",
  "露点 / 结露": "Dew Pt / Cond.",
  "室内 PAR": "Indoor PAR",
  "室内 CO₂": "Indoor CO₂",
  "室外天气": "Outdoor",
  "太阳辐射": "Solar Rad.",
  "挂果/采收": "On-Plant / Harvest",

  // Crop stages
  "幼苗定植期": "Seedling Stage",
  "分枝封行期": "Canopy Closure",
  "开花坐果期": "Flowering & Fruit Set",
  "成熟红果期": "Ripening Stage",
  "吊蔓定植期": "Transplant Stage",
  "花序现蕾期": "Budding Stage",
  "坐果膨大期": "Fruit Expansion",
  "连续采收期": "Continuous Harvest",
  "引蔓定植期": "Vine Training",
  "快速伸长期": "Rapid Stem Growth",
  "初花结瓜期": "Early Fruiting",
  "盛瓜连续采收": "Peak Harvest",
  "育苗移栽期": "Transplant Stage",
  "莲座展叶期": "Rosette Expansion",
  "快速膨大期": "Rapid Head Growth",
  "结球采收期": "Heading & Harvest",
  "已清园采收": "Harvested (Cleared)",

  // Right telemetry panel
  "实时监测曲线": "Live Telemetry",
  "产量与策略对比": "Yield & Strategy Compare",
  "预计累计鲜果产量": "Est. Fresh Yield",
  "累计供热能耗": "Cumulative Heating",
  "累计总电耗（补光+设备）": "Total Electricity (LED + Equip)",
  "温湿舒适达标率": "Climate Comfort Rate",
  "实时设备运行状态": "Live Actuator Status",
  "暖气供热": "Heating Pipe",
  "背风天窗": "Leeward Vent",
  "迎风天窗": "Windward Vent",
  "上层保温幕": "Energy Screen",
  "下层遮光幕": "Blackout Screen",
  "LED 补光": "Top LED",
  "CO₂ 施肥": "CO₂ Dosing",
  "温度曲线 (°C)": "Temperature (°C)",
  "相对湿度 RH (%)": "Relative Humidity (%)",
  "光照强度 PAR (μmol/m²/s)": "PAR Irradiance (μmol/m²/s)",
  "CO₂ 浓度曲线 (ppm)": "CO₂ Concentration (ppm)",
  "多策略横向对比": "Multi-Strategy Comparison",
  "运行策略对比": "Run Strategy Comparison",
  "策略名称": "Strategy",
  "点击上方按钮运行多策略对比": "Click above to compare all strategies",

  // 6-compartment / 4-editions benchmark page
  "第 1 届 · 黄瓜 (2018)": "AGC #1 · Cucumber (2018)",
  "第 2 届 · 樱桃番茄 (2019–20)": "AGC #2 · Cherry Tomato (2019–20)",
  "第 3 届 · 水培生菜 (2022)": "AGC #3 · Lettuce (2022)",
  "第 4 届 · 矮生番茄 (2024)": "AGC #4 · Dwarf Tomato (2024)",
  "冬季 (1–3月)": "Winter (Jan–Mar)",
  "夏季 (5–6月)": "Summer (May–Jun)",
  "冬季 (Exp 1)": "Winter (Exp 1)",
  "夏季 (Exp 2)": "Summer (Exp 2)",
  "模式：解耦校验": "Mode: Decoupled Physics",
  "模式：条件闭环": "Mode: Conditional Closed-Loop",
  "模式：条件回放": "Mode: Conditional Replay",
  "📉 误差模式": "📉 Error View",
  "36× 极速": "36× Fast+",
  "时间窗口：": "Time Window:",
  "48 小时": "48 Hours",
  "14 天": "14 Days",
  "全生育周期（70~79 天）": "Full Cycle (70–79 Days)",
  "🌡️ 温度": "🌡️ Temp",
  "💧 湿度": "💧 RH",
  "☀️ 光照": "☀️ PAR",
  "天窗": "Roof Vent",
  "🔥 加热管温": "🔥 Pipe Temp",
  "保温幕": "Energy Scr",
  "遮光幕": "Blackout Scr",
  "⚡ 累计能耗": "⚡ Energy",
  "🍅 产量密度": "🍅 Yield",
  "六温室全周期参照值与模拟汇总 · 解耦校验": "6-Compartment Full-Cycle Summary · Decoupled Physics",
  "六温室全周期参照值与模拟汇总 · 条件回放": "6-Compartment Full-Cycle Summary · Conditional Replay",
  "图例：": "Legend:",
  "实线 = 观测或推算": "Solid = Measured / Ref",
  "玫红虚线 = 模型模拟": "Dashed Pink = Simulated",
  "浅红阴影 = 误差带": "Shaded = Error Band",
  "黑线 = 室外": "Black = Outdoor",
  "供热能耗 参照/模": "Heating Ref/Sim",
  "LED电耗 参照/模": "LED Elec Ref/Sim",
  "单盆红果 模/实": "Fruit Weight Sim/Act",
  "单株鲜重 模/实": "Head Weight Sim/Act",
  "累计鲜果 模/实": "Cumul. Yield Sim/Act",
  "单位面积产量 模/实": "Yield Density Sim/Act",
  "比赛净利润": "Official Net Profit",
  "温度 / 湿度误差": "Temp / RH RMSE",
  "温度 实/模": "Temp Act/Sim",
  "湿度 实/模": "RH Act/Sim",
  "光照 实/模": "PAR Act/Sim",
  "预估产量": "Est. Yield",
  "此时无记录": "No data at timestamp",
  "加载中...": "Loading...",
  "室内温度": "Indoor Temp",
  "相对湿度": "Rel. Humidity",
  "室内光照": "Indoor PAR",
  "背风天窗": "Leeward Vent",
  "加热管温": "Pipe Temp",
  "保温幕布": "Energy Screen",
  "遮光幕布": "Blackout Screen",
  "累计能耗": "Cumul. Energy",
  "产量估算": "Yield Estimate",
  "全部": "All",
  "温室 / 队伍": "Compartment / Team",
  "生育期与扩距密度轨迹": "Cycle & Planting Density",
  "生育期与扩距密度轨迹 (盆/m²)": "Cycle & Density Schedule (pots/m²)",
  "实测 / 模拟": "Actual / Sim",
  "解耦校验": "Decoupled Physics",
  "条件闭环回放": "Conditional Closed-Loop Replay",
  "条件闭环模拟": "Conditional Closed-Loop",
};

let sessionLanguage;

export function getLang() {
  const fromUrl = new URLSearchParams(window.location.search).get("lang");
  if (fromUrl === "en" || fromUrl === "zh") {
    if (fromUrl !== sessionLanguage) {
      sessionLanguage = fromUrl;
      try { localStorage.setItem("gh_lang", fromUrl); } catch (_) {}
    }
    return fromUrl;
  }
  if (sessionLanguage) return sessionLanguage;
  try {
    const saved = localStorage.getItem("gh_lang");
    if (saved === "en" || saved === "zh") return saved;
  } catch (_) {}
  return "zh";
}

export function setLang(lang) {
  const next = lang === "en" ? "en" : "zh";
  sessionLanguage = next;
  try { localStorage.setItem("gh_lang", next); } catch (_) {}
  try {
    const url = new URL(window.location.href);
    url.searchParams.set("lang", next);
    window.history.replaceState(window.history.state, "", url.toString());
  } catch (_) {}
  return next;
}

export function isEn() {
  return getLang() === "en";
}

/** Translate exact phrases or common dynamic patterns when EN mode is active. */
export function tr(text, lang = getLang()) {
  if (lang !== "en" || text == null) return String(text ?? "");
  const s = String(text);
  const trimmed = s.trim();
  if (EXACT_MAP[trimmed]) return s.replace(trimmed, EXACT_MAP[trimmed]);
  // Dynamic patterns
  let out = s;
  out = out.replace(/\(对照\)/g, "(Control)");
  out = out.replace(/第\s*(\d+)\s*届/g, "AGC #$1");
  out = out.replace(/第\s*(\d+)\s*\/\s*(\d+)\s*天/g, "Day $1/$2");
  out = out.replace(/第\s*(\d+)\s*天/g, "Day $1");
  out = out.replace(/(\d+)\s*天/g, "$1d");
  out = out.replace(/全生育周期（([^）]+)）/g, "Full Cycle ($1)");
  out = out.replace(/(\d)[~～](?=\d)/g, "$1–");
  out = out.replace(/按队采收\s*/g, "by team ");
  out = out.replace(/有效种植\s*([\d.]+)%/g, "Growing Area $1%");
  out = out.replace(/底层轨管/g, "Rail Pipes").replace(/轨管\+生长管/g, "Rail + Grow Pipes");
  out = out.replace(/(\d+)盏\s*Fluence LED/g, "$1× Fluence LED");
  out = out.replace(/Van Henten 生菜模型/g, "Van Henten Lettuce Model");
  out = out.replace(/冬季/g, "Winter").replace(/夏季/g, "Summer");
  out = out.replace(/矮生番茄/g, "Dwarf Tomato").replace(/樱桃番茄/g, "Cherry Tomato").replace(/水培生菜/g, "Lettuce").replace(/黄瓜/g, "Cucumber");
  out = out.replace(/全周期参照值与模拟汇总（([^）]+)）/g, "Full-Cycle Summary ($1)");
  out = out.replace(/生育期与种植密度\s*\(([^)]+)\)/g, "Cycle & Density ($1)");
  out = out.replace(/条件闭环回放/g, "Conditional Replay").replace(/解耦校验/g, "Decoupled Physics");
  out = out.replace(/闭环RMSE/g, "CL RMSE").replace(/天窗/g, "Vent").replace(/管温/g, "Pipe").replace(/保温幕/g, "E-Scr").replace(/遮光幕/g, "B-Scr");
  out = out.replace(/g\/盆/g, "g/pot").replace(/g\/颗/g, "g/head").replace(/盆\/m²/g, "pots/m²").replace(/株\/m²/g, "pl/m²");
  out = out.replace(/€\/m²\/天/g, "€/m²/day");
  out = out.replace(/株高\s*([\d.]+)m/g, "Height $1m");
  out = out.replace(/折天然气\s*([\d.]+)\s*m³\/m²/g, "Gas eq. $1 m³/m²");
  out = out.replace(/当前 VPD\s*([\d.]+)\s*kPa/g, "Current VPD $1 kPa");
  out = out.replace(/补光\s*([\d.]+)\s*·\s*设备\s*([\d.]+)\s*·\s*CO₂\s*([\d.]+)kg/g, "LED $1 · Equip $2 · CO₂ $3kg");
  out = out.replace(/⚠️叶面易结露/g, "⚠️ Leaf Dew Risk");
  out = out.replace(/💧屋面结露/g, "💧 Roof Cond.");
  out = out.replace(/干燥/g, "Dry");
  out = out.replace(/面积\s*([\d.]+)m²/g, "Area $1m²");
  out = out.replace(/苗床\s*([\d.]+)m²/g, "Benches $1m²");
  out = out.replace(/过道\s*([\d.]+)m/g, "Aisle $1m");
  out = out.replace(/(\d+)排\((\d+)盏\)/g, "$1 rows ($2 pcs)");
  out = out.replace(/(\d+)根管/g, "$1 pipes");
  out = out.replace(/未安装/g, "None");
  out = out.replace(/基准 A：/g, "Base A: ").replace(/当前 B：/g, "Current B: ");
  out = out.replace(/同一步输入/g, "same step input");
  out = out.replace(/平衡稳健/g, "Balanced").replace(/高产强化/g, "High-Yield").replace(/节能低碳/g, "Eco-Saving").replace(/IDEAS 冠军/g, "IDEAS Champ").replace(/自定义/g, "Custom");
  out = out.replace(/单玻/g, "1-Glass").replace(/双玻/g, "2-Glass").replace(/农膜/g, "Film").replace(/PC板/g, "PC");
  out = out.replace(/刷白(\d+)%/g, "Whitewash $1%").replace(/风机(\d+)/g, "Fan $1").replace(/株间(\d+)/g, "InterLED $1");
  out = out.replace(/(\d+)年(\d+)月/g, (_, y, m) => `${["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][parseInt(m,10)-1] || m} ${y}`);
  out = out.replace(/━ 室内/g, "━ Indoor").replace(/━ 室外/g, "━ Outdoor").replace(/┅ 室外420/g, "┅ Out 420");
  out = out.replace(/室内温度/g, "Indoor T").replace(/室外温度/g, "Outdoor T");
  out = out.replace(/室内湿度/g, "Indoor RH").replace(/室外湿度/g, "Outdoor RH");
  out = out.replace(/室内PAR/g, "Indoor PAR").replace(/室外PAR/g, "Outdoor PAR");
  out = out.replace(/室内CO₂/g, "Indoor CO₂").replace(/室外基准/g, "Outdoor 420");
  return out;
}

const translatedNodes = new WeakMap();

/** Translate text nodes, keeping the latest source string for reversible toggling. */
export function applyDomI18n(lang) {
  const en = lang === "en";
  document.documentElement.lang = en ? "en" : "zh-CN";
  document.title = en ? "Greenhouse Digital Twin Simulator" : "温室模拟平台";

  // Keep nav links carrying ?lang=en/zh
  document.querySelectorAll("a.nav-link").forEach((a) => {
    try {
      const u = new URL(a.getAttribute("href"), window.location.href);
      u.searchParams.set("lang", lang);
      const next = u.pathname.split("/").pop() + u.search + u.hash;
      if (a.getAttribute("href") !== next) a.setAttribute("href", next);
    } catch (_) {}
  });

  // Translate leaf text nodes (skipping script/style/svg)
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
    acceptNode(node) {
      const p = node.parentElement;
      if (!p) return NodeFilter.FILTER_REJECT;
      const tag = p.tagName;
      if (tag === "SCRIPT" || tag === "STYLE" || tag === "TEXTAREA" || p.closest("svg, #btnLangToggle")) return NodeFilter.FILTER_REJECT;
      if (!node.nodeValue || !node.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
      return NodeFilter.FILTER_ACCEPT;
    },
  });
  const nodes = [];
  let cur;
  while ((cur = walker.nextNode())) nodes.push(cur);
  for (const n of nodes) {
    const previous = translatedNodes.get(n);
    const source = previous && n.nodeValue === previous.rendered ? previous.source : n.nodeValue;
    const rendered = en ? tr(source, lang) : source;
    translatedNodes.set(n, { source, rendered });
    if (n.nodeValue !== rendered) n.nodeValue = rendered;
  }

  // Update language toggle button label if present
  const btn = document.getElementById("btnLangToggle");
  const toggleLabel = en ? "中文" : "EN";
  if (btn && btn.textContent !== toggleLabel) btn.textContent = toggleLabel;
}
