/**
 * High-Detail 3D Venlo Glasshouse Visualization — Dwarf Tomato Edition (Three.js)
 * Features:
 * - 3-span Dutch Venlo glasshouse with white lattice trusses, mullions, and glass doors
 * - 12 hinged roof vents (Leeward & Windward) with rack-and-pinion push arms
 * - Dual-layer pleated retractable screens (upper silver thermal + lower dark blackout)
 * - 4 raised ebb-and-flow rolling benches with up to 120 potted DWARF TOMATO plants
 *   using procedural botanical serrated-leaf textures, dynamic planting density re-spacing,
 *   compact bushy growth (0.09m -> 0.42m), yellow blossoms, and ripening red fruit clusters
 *   that visibly clear when harvested!
 * - True astronomical sun trajectory, volumetric 3D drifting clouds (sunny/cloudy/overcast),
 *   animated 3D falling rain streaks, and starry night sky
 * - Blender (.glb / .gltf) hot-swap loader
 */

import * as THREE from "three";
import { OrbitControls } from "../vendor/OrbitControls.js";
import { GLTFLoader } from "../vendor/GLTFLoader.js";

function createGroundedSkyboxGeo(height = 8.5, radius = 68, resolution = 96) {
  // Official Three.js GroundedSkybox projection: flattens lower hemisphere of a 360°
  // equirectangular sphere onto a real ground plane at y = -height (zero distortion!)
  const geo = new THREE.SphereGeometry(radius, resolution, Math.floor(resolution / 2));
  const pos = geo.attributes.position;
  const v = new THREE.Vector3();
  const maxHoriz = radius * 0.998;
  for (let i = 0; i < pos.count; i++) {
    v.fromBufferAttribute(pos, i);
    if (v.y < 0) {
      const y1 = (-height * 3.0) / 2.0;
      const f = v.y < y1 ? height / Math.max(1e-4, -v.y) : (1.0 + (v.y / y1) * ((height / Math.max(1e-4, -y1)) - 1.0));
      const nx = v.x * f;
      const nz = v.z * f;
      const horiz = Math.hypot(nx, nz);
      if (horiz > maxHoriz) {
        const clamp = maxHoriz / horiz;
        pos.setXYZ(i, nx * clamp, Math.max(-height, v.y), nz * clamp);
      } else {
        pos.setXYZ(i, nx, Math.max(-height, v.y * f), nz);
      }
    }
  }
  pos.needsUpdate = true;
  return geo;
}

/**
 * Lightweight Radiance RGBE (.hdr) decoder -> Linear Float32 DataTexture for true HDR IBL.
 * Supports standard Poly Haven 32-bit_rle_rgbe equirectangular HDRIs with zero external deps.
 */
function parseRadianceHDR(buffer) {
  const bytes = new Uint8Array(buffer);
  let pos = 0;
  const readLine = () => {
    let line = "";
    while (pos < bytes.length) {
      const ch = bytes[pos++];
      if (ch === 10) break;
      if (ch !== 13) line += String.fromCharCode(ch);
    }
    return line;
  };

  let line = readLine();
  if (!line.startsWith("#?")) throw new Error("Invalid Radiance HDR header");
  while (pos < bytes.length) {
    line = readLine();
    if (line.trim() === "") break;
  }
  const dimLine = readLine().trim();
  const match = dimLine.match(/-Y\s+(\d+)\s+\+X\s+(\d+)/);
  if (!match) throw new Error("Unsupported HDR orientation: " + dimLine);
  const height = parseInt(match[1], 10);
  const width = parseInt(match[2], 10);

  const floatData = new Float32Array(width * height * 4);
  const scanline = new Uint8Array(width * 4);

  for (let y = 0; y < height; y++) {
    const b0 = bytes[pos], b1 = bytes[pos + 1], b2 = bytes[pos + 2], b3 = bytes[pos + 3];
    if (b0 === 2 && b1 === 2 && (b2 & 0x80) === 0 && (((b2 << 8) | b3) === width)) {
      pos += 4;
      for (let ch = 0; ch < 4; ch++) {
        let ptr = ch * width;
        const end = ptr + width;
        while (ptr < end) {
          const count = bytes[pos++];
          if (count > 128) {
            const runLen = count - 128;
            const val = bytes[pos++];
            for (let k = 0; k < runLen && ptr < end; k++) scanline[ptr++] = val;
          } else {
            for (let k = 0; k < count && ptr < end; k++) scanline[ptr++] = bytes[pos++];
          }
        }
      }
      // Write bottom-up so DataTexture (flipY=false) maps sky to upper hemisphere
      const dstRow = (height - 1 - y) * width * 4;
      for (let x = 0; x < width; x++) {
        const e = scanline[3 * width + x];
        const idx = dstRow + x * 4;
        if (e > 0) {
          const f = Math.pow(2.0, e - 128) / 256.0;
          floatData[idx]     = Math.min(24.0, scanline[x] * f);
          floatData[idx + 1] = Math.min(24.0, scanline[width + x] * f);
          floatData[idx + 2] = Math.min(24.0, scanline[2 * width + x] * f);
        }
        floatData[idx + 3] = 1.0;
      }
    } else {
      // Uncompressed fallback scanline
      const dstRow = (height - 1 - y) * width * 4;
      for (let x = 0; x < width; x++) {
        const r = bytes[pos++], g = bytes[pos++], b = bytes[pos++], e = bytes[pos++];
        const idx = dstRow + x * 4;
        if (e > 0) {
          const f = Math.pow(2.0, e - 128) / 256.0;
          floatData[idx]     = Math.min(24.0, r * f);
          floatData[idx + 1] = Math.min(24.0, g * f);
          floatData[idx + 2] = Math.min(24.0, b * f);
        }
        floatData[idx + 3] = 1.0;
      }
    }
  }

  const tex = new THREE.DataTexture(floatData, width, height, THREE.RGBAFormat, THREE.FloatType);
  tex.mapping = THREE.EquirectangularReflectionMapping;
  tex.minFilter = THREE.LinearFilter;
  tex.magFilter = THREE.LinearFilter;
  tex.generateMipmaps = false;
  tex.needsUpdate = true;
  return tex;
}

function createConcreteApronTextures() {
  const c = document.createElement("canvas");
  const cb = document.createElement("canvas");
  const cr = document.createElement("canvas");
  c.width = cb.width = cr.width = 512;
  c.height = cb.height = cr.height = 512;
  const ctx = c.getContext("2d");
  const btx = cb.getContext("2d");
  const rtx = cr.getContext("2d");

  ctx.fillStyle = "#c8ceca";
  ctx.fillRect(0, 0, 512, 512);
  btx.fillStyle = "#888888";
  btx.fillRect(0, 0, 512, 512);
  rtx.fillStyle = "#d8d8d8";
  rtx.fillRect(0, 0, 512, 512);

  // Fine aggregate & troweled concrete micro-variation
  for (let i = 0; i < 6500; i++) {
    const x = (i * 137 + ((i * 23) % 61)) % 512;
    const y = (i * 271 + ((i * 19) % 73)) % 512;
    const shade = 180 + (i % 34);
    const sz = 1 + (i % 3);
    ctx.fillStyle = `rgba(${shade},${shade + 2},${shade},0.34)`;
    ctx.fillRect(x, y, sz, sz);
    const bv = 105 + (i % 56);
    btx.fillStyle = `rgba(${bv},${bv},${bv},0.42)`;
    btx.fillRect(x, y, sz, sz);
    const rv = 185 + (i % 58);
    rtx.fillStyle = `rgba(${rv},${rv},${rv},0.35)`;
    rtx.fillRect(x, y, sz + 1, sz + 1);
  }
  // Subtle concrete expansion joint grid (recessed in bump, rougher in joints)
  ctx.strokeStyle = "rgba(96, 106, 102, 0.34)";
  ctx.lineWidth = 2.0;
  btx.strokeStyle = "rgba(28, 28, 28, 0.85)";
  btx.lineWidth = 3.0;
  rtx.strokeStyle = "rgba(248, 248, 248, 0.85)";
  rtx.lineWidth = 3.0;
  for (let p = 128; p < 512; p += 128) {
    for (const g of [ctx, btx, rtx]) {
      g.beginPath(); g.moveTo(p, 0); g.lineTo(p, 512); g.stroke();
      g.beginPath(); g.moveTo(0, p); g.lineTo(512, p); g.stroke();
    }
  }

  const mkTex = (canvas, isColor) => {
    const tex = new THREE.CanvasTexture(canvas);
    tex.wrapS = THREE.RepeatWrapping;
    tex.wrapT = THREE.RepeatWrapping;
    tex.repeat.set(4, 4);
    if (isColor) tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  };
  return { map: mkTex(c, true), bumpMap: mkTex(cb, false), roughnessMap: mkTex(cr, false) };
}

function createNaturalTurfTextures() {
  // Crisp, natural, fine-scale tiled agricultural grass / turf PBR triplet (zero stretching at any zoom!)
  const c = document.createElement("canvas");
  const cb = document.createElement("canvas");
  const cr = document.createElement("canvas");
  c.width = cb.width = cr.width = 512;
  c.height = cb.height = cr.height = 512;
  const ctx = c.getContext("2d");
  const btx = cb.getContext("2d");
  const rtx = cr.getContext("2d");

  ctx.fillStyle = "#6c8748";
  ctx.fillRect(0, 0, 512, 512);
  btx.fillStyle = "#767676";
  btx.fillRect(0, 0, 512, 512);
  rtx.fillStyle = "#dcdcdc";
  rtx.fillRect(0, 0, 512, 512);

  // Soft organic tonal patches (prevents visible tiling grid)
  for (let i = 0; i < 420; i++) {
    const x = (i * 151 + ((i * 29) % 73)) % 512;
    const y = (i * 239 + ((i * 43) % 89)) % 512;
    const r = 14 + (i % 32);
    ctx.fillStyle = i % 2 === 0 ? "rgba(92, 118, 56, 0.16)" : "rgba(132, 152, 88, 0.14)";
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
    rtx.fillStyle = i % 2 === 0 ? "rgba(210,210,210,0.18)" : "rgba(242,242,242,0.18)";
    rtx.beginPath(); rtx.arc(x, y, r, 0, Math.PI * 2); rtx.fill();
  }
  // Fine crisp grass-blade / soil micro-grain + matching height bump
  for (let i = 0; i < 24000; i++) {
    const x = (i * 97 + ((i * 31) % 53)) % 512;
    const y = (i * 193 + ((i * 17) % 71)) % 512;
    const v = 96 + (i % 48);
    ctx.fillStyle = `rgba(${v}, ${v + 24}, ${v - 28}, 0.28)`;
    ctx.fillRect(x, y, 1.5, 3);
    const bv = 90 + (i % 130);
    btx.fillStyle = `rgba(${bv},${bv},${bv},0.38)`;
    btx.fillRect(x, y, 1.5, 3);
  }
  const mkTex = (canvas, isColor) => {
    const tex = new THREE.CanvasTexture(canvas);
    tex.wrapS = THREE.RepeatWrapping;
    tex.wrapT = THREE.RepeatWrapping;
    tex.repeat.set(36, 36);
    if (isColor) tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  };
  return { map: mkTex(c, true), bumpMap: mkTex(cb, false), roughnessMap: mkTex(cr, false) };
}

function createBrushedMetalTextures() {
  // Industrial anodized aluminum & galvanized steel PBR pair: directional extrusion streaks + subtle weathering
  const cb = document.createElement("canvas");
  const cr = document.createElement("canvas");
  cb.width = cr.width = 256;
  cb.height = cr.height = 256;
  const btx = cb.getContext("2d");
  const rtx = cr.getContext("2d");

  btx.fillStyle = "#808080";
  btx.fillRect(0, 0, 256, 256);
  rtx.fillStyle = "#525252"; // base ~0.32 roughness
  rtx.fillRect(0, 0, 256, 256);

  // Fine directional extrusion lines
  for (let y = 0; y < 256; y++) {
    const v = 104 + ((y * 37 + (y % 5) * 19) % 48);
    btx.fillStyle = `rgb(${v},${v},${v})`;
    btx.fillRect(0, y, 256, 1);
    const rv = 64 + ((y * 29 + (y % 7) * 13) % 44);
    rtx.fillStyle = `rgba(${rv},${rv},${rv},0.55)`;
    rtx.fillRect(0, y, 256, 1);
  }
  // Subtle industrial oxidation / water-spot roughness variation (breaks uniform "plastic" look!)
  for (let i = 0; i < 140; i++) {
    const x = (i * 97 + ((i * 19) % 53)) % 256;
    const y = (i * 151 + ((i * 23) % 67)) % 256;
    const rad = 6 + (i % 18);
    const rv = i % 3 === 0 ? 118 : 42;
    rtx.fillStyle = `rgba(${rv},${rv},${rv},0.22)`;
    rtx.beginPath();
    rtx.arc(x, y, rad, 0, Math.PI * 2);
    rtx.fill();
  }

  const mkTex = (canvas) => {
    const tex = new THREE.CanvasTexture(canvas);
    tex.wrapS = THREE.RepeatWrapping;
    tex.wrapT = THREE.RepeatWrapping;
    tex.repeat.set(2, 6);
    return tex;
  };
  return { bumpMap: mkTex(cb), roughnessMap: mkTex(cr) };
}

function createBeveledBeamGeo(w, h, len, bevel = 0.012) {
  // Architectural chamfered rectangular extrusion (catches razor-sharp specular edge highlights like CAD/Blender!)
  const b = Math.min(bevel, w * 0.28, h * 0.28);
  const hw = w / 2, hh = h / 2;
  const shape = new THREE.Shape();
  shape.moveTo(-hw + b, -hh);
  shape.lineTo(hw - b, -hh);
  shape.lineTo(hw, -hh + b);
  shape.lineTo(hw, hh - b);
  shape.lineTo(hw - b, hh);
  shape.lineTo(-hw + b, hh);
  shape.lineTo(-hw, hh - b);
  shape.lineTo(-hw, -hh + b);
  shape.closePath();
  const geo = new THREE.ExtrudeGeometry(shape, { depth: len, bevelEnabled: false, steps: 1 });
  geo.translate(0, 0, -len / 2);
  geo.computeVertexNormals();
  return geo;
}

function applyFresnelGlassShader(mat, minAlpha = 0.08, maxAlpha = 0.66, edgeTint = [0.03, 0.11, 0.10]) {
  // Real tempered architectural glass: crystal clear straight-on, mirror-like sky reflection + subtle green edge at grazing angles
  mat.onBeforeCompile = (shader) => {
    shader.fragmentShader = shader.fragmentShader.replace(
      "#include <dithering_fragment>",
      `
      vec3 fViewDir = normalize(vViewPosition);
      float fNdotV = abs(dot(normalize(normal), fViewDir));
      float fTerm = pow(1.0 - clamp(fNdotV, 0.0, 1.0), 3.1);
      gl_FragColor.rgb += vec3(${edgeTint[0].toFixed(3)}, ${edgeTint[1].toFixed(3)}, ${edgeTint[2].toFixed(3)}) * fTerm;
      gl_FragColor.a = clamp(mix(${minAlpha.toFixed(3)}, ${maxAlpha.toFixed(3)}, fTerm), ${minAlpha.toFixed(3)}, ${maxAlpha.toFixed(3)});
      #include <dithering_fragment>
      `
    );
  };
  mat.customProgramCacheKey = () => `fresnel_glass_${minAlpha}_${maxAlpha}`;
  return mat;
}

function createContactAOTexture() {
  // Soft rounded-rectangle ambient occlusion shadow decal for benches & foundation apron
  const c = document.createElement("canvas");
  c.width = 256;
  c.height = 256;
  const ctx = c.getContext("2d");
  ctx.clearRect(0, 0, 256, 256);
  const grad = ctx.createRadialGradient(128, 128, 36, 128, 128, 126);
  grad.addColorStop(0.0, "rgba(10, 18, 22, 0.85)");
  grad.addColorStop(0.55, "rgba(12, 20, 24, 0.52)");
  grad.addColorStop(0.82, "rgba(14, 22, 26, 0.16)");
  grad.addColorStop(1.0, "rgba(14, 22, 26, 0.0)");
  ctx.fillStyle = grad;
  ctx.fillRect(0, 0, 256, 256);
  return new THREE.CanvasTexture(c);
}

function createPeatSoilTexture() {
  const c = document.createElement("canvas");
  c.width = 128;
  c.height = 128;
  const ctx = c.getContext("2d");
  ctx.fillStyle = "#362417";
  ctx.fillRect(0, 0, 128, 128);
  // Organic dark peat humus grain + light perlite flecks (matching Vreugdenhil potting substrate)
  for (let i = 0; i < 420; i++) {
    const x = (i * 53) % 128;
    const y = (i * 97 + ((i * 17) % 29)) % 128;
    const r = 1 + (i % 3);
    ctx.fillStyle = i % 11 === 0 ? "#d9d4c7" : (i % 3 === 0 ? "#24160c" : "#4a3322");
    ctx.beginPath();
    ctx.arc(x, y, i % 11 === 0 ? 1.5 : r, 0, Math.PI * 2);
    ctx.fill();
  }
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function createArchedLeafGeo(width = 0.30, length = 0.33) {
  const geo = new THREE.PlaneGeometry(width, length, 4, 6);
  // Anchor stem base at y = 0, extending along +y
  geo.translate(0, length / 2, 0);
  const pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i);
    const y = pos.getY(i);
    const t = Math.max(0, Math.min(1, y / length));
    // Natural compound leaf arch + gentle tip droop + slight V-cup
    const archZ = 0.11 * Math.sin(t * Math.PI * 0.85) - 0.055 * t * t;
    const cupZ = Math.abs(x) * 0.22 * (0.25 + 0.75 * t);
    pos.setZ(i, archZ + cupZ);
  }
  geo.computeVertexNormals();
  return geo;
}

function createStarFlowerGeo(outerR = 0.024, innerR = 0.008) {
  const shape = new THREE.Shape();
  for (let i = 0; i < 10; i++) {
    const a = (i / 10) * Math.PI * 2;
    const r = i % 2 === 0 ? outerR : innerR;
    const x = Math.cos(a) * r;
    const y = Math.sin(a) * r;
    if (i === 0) shape.moveTo(x, y);
    else shape.lineTo(x, y);
  }
  shape.closePath();
  const geo = new THREE.ShapeGeometry(shape);
  geo.rotateX(-Math.PI / 2);
  return geo;
}

function createGrowerPotGeo() {
  // Authentic Pöppelmann 14 cm tapered grower pot with rolled top rim
  const pts = [
    new THREE.Vector2(0.001, 0.0),
    new THREE.Vector2(0.072, 0.0),
    new THREE.Vector2(0.077, 0.014),
    new THREE.Vector2(0.097, 0.124),
    new THREE.Vector2(0.105, 0.130),
    new THREE.Vector2(0.111, 0.145),
    new THREE.Vector2(0.105, 0.150),
    new THREE.Vector2(0.097, 0.146),
    new THREE.Vector2(0.094, 0.132),
  ];
  return new THREE.LatheGeometry(pts, 16);
}

export class Greenhouse3DScene {
  constructor(canvas) {
    this.canvas = canvas;
    this.renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    this.renderer.shadowMap.enabled = true;
    this.renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure = 1.08;

    this.scene = new THREE.Scene();
    this.scene.background = new THREE.Color(0x8ec5e8);
    this.scene.fog = new THREE.FogExp2(0x8ec5e8, 0.0065);

    this.camera = new THREE.PerspectiveCamera(42, 1, 0.1, 240);
    this.camera.position.set(12.2, 7.6, 13.8);

    this.controls = new OrbitControls(this.camera, canvas);
    this.controls.enableDamping = true;
    this.controls.dampingFactor = 0.06;
    this.controls.target.set(0, 1.5, 0);
    this.controls.maxPolarAngle = Math.PI * 0.49;
    this.controls.minDistance = 0.65;
    this.controls.maxDistance = 64;

    // Parametric Greenhouse Geometry & Hardware (Defaults = Official AGC #4 Bleiswijk)
    this.geomConfig = {
      widthM: 9.6,
      lengthM: 10.0,
      gutterHeightM: 4.5,
      spans: 2,
      benchCount: 3,
      benchWidthM: 1.62,
      benchLengthM: 6.12,
      ledCount: 8,
      ventAreaScale: 1.0,
      pipeDiameterMm: 51,
      esTransmittancePct: 68,
      bsOpacityPct: 98,
    };
    this.layoutMeta = {
      benchXs: [-2.79, -0.36, 2.07],
      benchW: 1.62,
      benchL: 6.12,
      benchZ: -0.74,
      benchY: 0.80,
    };

    this.ghRoot = new THREE.Group();
    this.scene.add(this.ghRoot);
    this.plantsGroup = new THREE.Group();
    this.ghRoot.add(this.plantsGroup);

    this.texLoader = new THREE.TextureLoader();
    this.pmremGenerator = new THREE.PMREMGenerator(this.renderer);
    this.pmremGenerator.compileEquirectangularShader();
    this.leafTex = this.texLoader.load("vendor/tomato_leaf_alpha.png");
    this.leafTex.colorSpace = THREE.SRGBColorSpace;
    const maxLeafAniso = Math.min(4, this.renderer.capabilities.getMaxAnisotropy());
    this.leafTex.anisotropy = maxLeafAniso;
    this.cucumberLeafTex = this.texLoader.load("vendor/cucumber_leaf_alpha.png");
    this.cucumberLeafTex.colorSpace = THREE.SRGBColorSpace;
    this.cucumberLeafTex.anisotropy = maxLeafAniso;
    this.lettuceLeafTex = this.texLoader.load("vendor/lettuce_leaf_alpha.png");
    this.lettuceLeafTex.colorSpace = THREE.SRGBColorSpace;
    this.lettuceLeafTex.anisotropy = maxLeafAniso;
    this.soilTex = createPeatSoilTexture();
    this.concreteMaps = createConcreteApronTextures();
    this.metalMaps = createBrushedMetalTextures();
    this.contactAOTex = createContactAOTexture();
    this.envTextures = {};
    this.envPMREMs = {};
    this.hdrEnvMap = null;
    this.activeRegionKey = "wageningen";
    this.activeEnvKey = "";
    this.currentDensity = -1;
    this.lastDensity = 42;
    this.cropKey = "dwarf_tomato";
    this.currentCropKey = "";
    this.post = null;
    this.highQuality = false;

    this.refs = {
      leeVents: [],
      windVents: [],
      leeArms: [],
      windArms: [],
      energyScreenGroup: null,
      energyDriveBar: null,
      energyScreenMat: null,
      blackoutScreenGroup: null,
      blackoutDriveBar: null,
      blackoutScreenMat: null,
      pipeMat: null,
      pipes: [],
      ledStripMat: null,
      ledBeamMat: null,
      ledLights: [],
      fanBlades: [],
      fanFlowLines: [],
      hafRotors: [],
      sideVents: [],
      interLightMat: null,
      roofGlassMat: null,
      padMat: null,
      dehumLedMat: null,
      extShadeCurtain: null,
      plants: [],
      fruitMats: [],
      flowerMat: null,
      clouds: [],
      cloudMat: null,
      windmills: [],
    };
    this.bgGroup = new THREE.Group();
    this.scene.add(this.bgGroup);
    this.groundMat = null;

    this._initLightsAndSky();
    this._initEnvironment();
    this._initHDRIBL();
    this._buildVenloGreenhouse();
    this._initWeatherParticles();
    this._rebuildDwarfTomatoPots(42);
    this.setRegion("wageningen");
    this.resize();
  }

  setQualityMode(high) {
    this.highQuality = !!high;
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, this.highQuality ? 2 : 1.25));
    this.resize();
  }

  _initHDRIBL() {
    // Load genuine 32-bit Radiance .hdr environment map for physically accurate glass & metallic IBL
    fetch("vendor/outdoor_ibl_1k.hdr")
      .then((res) => {
        if (!res.ok) throw new Error("HDR HTTP " + res.status);
        return res.arrayBuffer();
      })
      .then((buf) => {
        const hdrTex = parseRadianceHDR(buf);
        this.hdrEnvMap = this.pmremGenerator.fromEquirectangular(hdrTex).texture;
        hdrTex.dispose();
        this.scene.environment = this.hdrEnvMap;
      })
      .catch((err) => {
        console.warn("[Greenhouse3D] HDR IBL fallback to LDR PMREM:", err);
      });
  }

  _initPostProcessing() {
    // Self-contained WebGL2 HalfFloat HDR Bloom + ACES Filmic Contrast post-processor
    if (!this.renderer.capabilities.isWebGL2) return;
    try {
      const quadGeo = new THREE.PlaneGeometry(2, 2);
      const orthoCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
      const baseVert = `
        varying vec2 vUv;
        void main() {
          vUv = uv;
          gl_Position = vec4(position.xy, 0.0, 1.0);
        }
      `;
      const matBright = new THREE.ShaderMaterial({
        uniforms: {
          tDiffuse: { value: null },
          uThreshold: { value: 1.08 },
        },
        vertexShader: baseVert,
        fragmentShader: `
          uniform sampler2D tDiffuse;
          uniform float uThreshold;
          varying vec2 vUv;
          void main() {
            vec3 col = texture2D(tDiffuse, vUv).rgb;
            float luma = dot(col, vec3(0.2126, 0.7152, 0.0722));
            float soft = smoothstep(uThreshold, uThreshold + 0.65, luma);
            gl_FragColor = vec4(col * soft, 1.0);
          }
        `,
        depthTest: false, depthWrite: false,
      });
      const matBlur = new THREE.ShaderMaterial({
        uniforms: {
          tDiffuse: { value: null },
          uStep: { value: new THREE.Vector2(1 / 512, 0) },
        },
        vertexShader: baseVert,
        fragmentShader: `
          uniform sampler2D tDiffuse;
          uniform vec2 uStep;
          varying vec2 vUv;
          void main() {
            vec3 sum = texture2D(tDiffuse, vUv).rgb * 0.227027;
            sum += texture2D(tDiffuse, vUv + uStep * 1.384615).rgb * 0.316216;
            sum += texture2D(tDiffuse, vUv - uStep * 1.384615).rgb * 0.316216;
            sum += texture2D(tDiffuse, vUv + uStep * 3.230769).rgb * 0.070270;
            sum += texture2D(tDiffuse, vUv - uStep * 3.230769).rgb * 0.070270;
            gl_FragColor = vec4(sum, 1.0);
          }
        `,
        depthTest: false, depthWrite: false,
      });
      const matComposite = new THREE.ShaderMaterial({
        uniforms: {
          tScene: { value: null },
          tBloom: { value: null },
          uBloomStrength: { value: 0.24 },
          uExposure: { value: 1.06 },
        },
        vertexShader: baseVert,
        fragmentShader: `
          uniform sampler2D tScene;
          uniform sampler2D tBloom;
          uniform float uBloomStrength;
          uniform float uExposure;
          varying vec2 vUv;
          vec3 acesFilmic(vec3 x) {
            return clamp((x * (2.51 * x + 0.03)) / (x * (2.43 * x + 0.59) + 0.14), 0.0, 1.0);
          }
          void main() {
            vec3 sceneCol = texture2D(tScene, vUv).rgb;
            vec3 bloomCol = texture2D(tBloom, vUv).rgb;
            vec3 hdr = (sceneCol + bloomCol * uBloomStrength) * uExposure;
            // Subtle architectural lens vignette
            float dist = length((vUv - 0.5) * vec2(1.45, 1.15));
            hdr *= (1.0 - 0.09 * smoothstep(0.55, 1.35, dist));
            vec3 mapped = acesFilmic(hdr);
            // Subtle architectural contrast boost so darks feel grounded and speculars snap
            mapped = clamp((mapped - 0.5) * 1.07 + 0.5, 0.0, 1.0);
            // Linear -> sRGB encoding
            vec3 srgb = pow(mapped, vec3(1.0 / 2.2));
            gl_FragColor = vec4(srgb, 1.0);
          }
        `,
        depthTest: false, depthWrite: false,
      });

      const mkScene = (mat) => {
        const s = new THREE.Scene();
        s.add(new THREE.Mesh(quadGeo, mat));
        return s;
      };
      this.post = {
        cam: orthoCam,
        rtScene: null,
        rtBloomA: null,
        rtBloomB: null,
        matBright,
        matBlur,
        matComposite,
        sceneBright: mkScene(matBright),
        sceneBlur: mkScene(matBlur),
        sceneComposite: mkScene(matComposite),
        bloomW: 256,
        bloomH: 256,
      };
    } catch (err) {
      console.warn("[Greenhouse3D] Post-processing disabled:", err);
      this.post = null;
    }
  }

  _initLightsAndSky() {
    this.hemiLight = new THREE.HemisphereLight(0xdff2ff, 0x4b634b, 0.85);
    this.scene.add(this.hemiLight);

    this.sunLight = new THREE.DirectionalLight(0xfff6e0, 2.5);
    this.sunLight.position.set(16, 20, 12);
    this.sunLight.castShadow = true;
    this.sunLight.shadow.mapSize.set(2048, 2048);
    this.sunLight.shadow.camera.left = -12; this.sunLight.shadow.camera.right = 12;
    this.sunLight.shadow.camera.top = 12; this.sunLight.shadow.camera.bottom = -12;
    this.sunLight.shadow.bias = -0.0003;
    this.sunLight.shadow.normalBias = 0.02;
    this.scene.add(this.sunLight);

    // Astronomical Sun Orb (HDR emissive > 1.0 triggers subtle physical bloom halo)
    this.sunGroup = new THREE.Group();
    this.sunGroup.add(
      new THREE.Mesh(new THREE.SphereGeometry(1.15, 24, 24), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 2.2, 1.45), toneMapped: false })),
      new THREE.Mesh(new THREE.SphereGeometry(2.0, 20, 20), new THREE.MeshBasicMaterial({ color: 0xffdf80, transparent: true, opacity: 0.25 }))
    );
    this.scene.add(this.sunGroup);

    // Pure 360° CC0 Equirectangular Sky & Horizon Sphere (no warped ground projection!)
    this.groundedSkyboxMat = new THREE.MeshBasicMaterial({
      color: 0xffffff, side: THREE.BackSide, depthWrite: false, fog: false,
    });
    const skyboxGeo = new THREE.SphereGeometry(145, 64, 32);
    this.groundedSkyboxMesh = new THREE.Mesh(skyboxGeo, this.groundedSkyboxMat);
    this.groundedSkyboxMesh.position.y = 0;
    this.scene.add(this.groundedSkyboxMesh);

    // Subtle Dynamic Weather Cloud Layer inside sky dome (drifts with wind in overcast/rainy weather)
    this.cloudTex = this.texLoader.load("vendor/weather_clouds.png");
    this.cloudTex.wrapS = THREE.RepeatWrapping;
    this.cloudTex.wrapT = THREE.ClampToEdgeWrapping;
    this.cloudTex.repeat.set(2, 1);
    this.cloudTex.colorSpace = THREE.SRGBColorSpace;
    this.cloudDomeMat = new THREE.MeshBasicMaterial({
      map: this.cloudTex, transparent: true, opacity: 0.0, side: THREE.BackSide, depthWrite: false, fog: false,
    });
    const cloudDomeGeo = new THREE.SphereGeometry(62, 36, 18, 0, Math.PI * 2, 0, Math.PI * 0.46);
    this.cloudDomeMesh = new THREE.Mesh(cloudDomeGeo, this.cloudDomeMat);
    this.scene.add(this.cloudDomeMesh);

    // Starfield for clear nights
    const starPos = new Float32Array(260 * 3);
    for (let i = 0; i < 260; i++) {
      const theta = Math.random() * Math.PI * 2;
      const phi = Math.random() * Math.PI * 0.44;
      const r = 85;
      starPos[i * 3] = r * Math.sin(phi) * Math.cos(theta);
      starPos[i * 3 + 1] = r * Math.cos(phi);
      starPos[i * 3 + 2] = r * Math.sin(phi) * Math.sin(theta);
    }
    const starGeo = new THREE.BufferGeometry();
    starGeo.setAttribute("position", new THREE.BufferAttribute(starPos, 3));
    this.starMat = new THREE.PointsMaterial({ color: 0xe2ecff, size: 0.45, transparent: true, opacity: 0.0, depthWrite: false });
    this.starPoints = new THREE.Points(starGeo, this.starMat);
    this.starPoints.visible = false;
    this.scene.add(this.starPoints);
  }

  _initEnvironment() {
    // Seamless full-horizon tiled PBR agricultural turf/earth ground (Albedo + Bump + Roughness):
    // completely replaces the stretched bottom half of the 360° HDRI while keeping
    // the real 360° sky & horizon treeline/buildings crisp above the horizon!
    const turfMaps = createNaturalTurfTextures();
    const maxAniso = Math.min(8, this.renderer.capabilities.getMaxAnisotropy());
    turfMaps.map.anisotropy = maxAniso;
    turfMaps.bumpMap.anisotropy = maxAniso;
    this.yardMat = new THREE.MeshStandardMaterial({
      map: turfMaps.map,
      bumpMap: turfMaps.bumpMap,
      bumpScale: 0.032,
      roughnessMap: turfMaps.roughnessMap,
      color: 0x9bb374,
      roughness: 0.94,
      metalness: 0.0,
    });
    const groundMesh = new THREE.Mesh(new THREE.CircleGeometry(142, 64), this.yardMat);
    groundMesh.rotation.x = -Math.PI / 2;
    groundMesh.position.y = -0.14;
    groundMesh.receiveShadow = true;
    this.scene.add(groundMesh);
  }

  _applyEnvironmentKey(envKey) {
    if (envKey === this.activeEnvKey) return;
    this.activeEnvKey = envKey;
    const files = {
      wageningen: "vendor/env_wageningen.webp?v=2",
      beijing:    "vendor/env_beijing.webp?v=2",
      shanghai:   "vendor/env_shanghai.webp?v=2",
      kunming:    "vendor/env_kunming.webp?v=2",
      almeria:    "vendor/env_almeria.webp?v=2",
      leamington: "vendor/env_leamington.webp?v=2",
      snow:       "vendor/env_snow.webp?v=2",
    };
    const url = files[envKey] || files.wageningen;
    const rotYs = { wageningen: 0.4, beijing: 1.55, shanghai: 2.35, kunming: 0.9, almeria: 0.0, leamington: 0.5, snow: 0.0 };
    if (this.groundedSkyboxMesh) this.groundedSkyboxMesh.rotation.y = rotYs[envKey] ?? 0.0;
    const applyTex = (tex) => {
      if (this.activeEnvKey !== envKey) return;
      if (this.groundedSkyboxMat) {
        this.groundedSkyboxMat.map = tex;
        this.groundedSkyboxMat.needsUpdate = true;
      }
      if (!this.envPMREMs[envKey]) {
        this.envPMREMs[envKey] = this.pmremGenerator.fromEquirectangular(tex).texture;
      }
      // Prefer true 32-bit Radiance HDR IBL when loaded; fallback to LDR PMREM while fetching
      this.scene.environment = this.hdrEnvMap || this.envPMREMs[envKey];
    };
    if (this.envTextures[envKey]) {
      applyTex(this.envTextures[envKey]);
    } else {
      const tex = this.texLoader.load(url, () => applyTex(tex));
      tex.mapping = THREE.EquirectangularReflectionMapping;
      tex.colorSpace = THREE.SRGBColorSpace;
      tex.anisotropy = Math.min(8, this.renderer.capabilities.getMaxAnisotropy());
      this.envTextures[envKey] = tex;
    }
  }

  /**
   * Switch real 360° CC0 equirectangular environment + PMREM reflections per region!
   */
  setRegion(regionKey) {
    while (this.bgGroup.children.length) this.bgGroup.remove(this.bgGroup.children[0]);
    this.refs.windmills = [];
    this.activeRegionKey = regionKey || "wageningen";
    this._applyEnvironmentKey(this.activeRegionKey);
  }

  setGeometryConfig(cfg) {
    const next = { ...this.geomConfig, ...cfg };
    next.widthM = Math.max(6.0, Math.min(24.0, Number(next.widthM) || 9.6));
    next.lengthM = Math.max(8.0, Math.min(30.0, Number(next.lengthM) || 10.0));
    next.gutterHeightM = Math.max(3.2, Math.min(6.5, Number(next.gutterHeightM) || 4.5));
    next.spans = Math.max(1, Math.min(6, Math.round(Number(next.spans) || 2)));
    next.benchCount = Math.max(1, Math.min(14, Math.round(Number(next.benchCount) || 3)));
    next.benchWidthM = Math.max(1.0, Math.min(2.4, Number(next.benchWidthM) || 1.62));
    next.benchLengthM = Math.max(3.5, Math.min(next.lengthM - 1.4, Number(next.benchLengthM) || 6.12));
    next.ledCount = next.ledCount === 0 || next.ledCount === "0" ? 0 : Math.max(0, Math.min(32, Math.round(Number(next.ledCount) || 8)));
    next.ledRows = next.ledCount <= 0 ? 0 : Math.max(1, Math.min(4, Math.round(Number(next.ledRows) || (next.ledCount <= 4 ? 1 : next.ledCount <= 10 ? 2 : next.ledCount <= 18 ? 3 : 4))));
    next.ventAreaScale = Math.max(0.5, Math.min(1.8, Number(next.ventAreaScale) || 1.0));
    next.pipeDiameterMm = Math.max(28, Math.min(80, Number(next.pipeDiameterMm) || 51));
    next.esTransmittancePct = Math.max(25, Math.min(92, Number(next.esTransmittancePct) || 68));
    next.bsOpacityPct = Math.max(70, Math.min(100, Number(next.bsOpacityPct) || 98));
    next.coverMaterial = next.coverMaterial || "single_glass";
    next.arCoating = next.arCoating || "none";
    next.whitewashPct = Math.max(0, Math.min(60, Number(next.whitewashPct) || 0));
    next.forcedVentM3M2H = Math.max(0, Math.min(35, Number(next.forcedVentM3M2H) || 0));
    next.interLightPar = Math.max(0, Math.min(150, Number(next.interLightPar) || 0));
    next.growPipeSpec = next.growPipeSpec || "none";
    next.hafFanSpec = next.hafFanSpec || "none";
    next.padFanSpec = next.padFanSpec || "none";
    next.dehumSpec = next.dehumSpec || "none";
    next.extShadePct = Math.max(0, Math.min(75, Number(next.extShadePct) || 0));
    next.sideVentSpec = next.sideVentSpec || "none";
    this.geomConfig = next;

    // Clear existing greenhouse meshes while preserving plantsGroup container
    while (this.ghRoot.children.length) this.ghRoot.remove(this.ghRoot.children[0]);
    this.ghRoot.add(this.plantsGroup);
    this.refs.leeVents = [];
    this.refs.windVents = [];
    this.refs.leeArms = [];
    this.refs.windArms = [];
    this.refs.pipes = [];
    this.refs.ledLights = [];
    this.refs.fanBlades = [];
    this.refs.fanFlowLines = [];
    this.refs.hafRotors = [];
    this.refs.sideVents = [];
    this.refs.interLightMat = null;
    this.refs.roofGlassMat = null;
    this.refs.padMat = null;
    this.refs.dehumLedMat = null;
    this.refs.extShadeCurtain = null;

    this._buildVenloGreenhouse();
    this.currentDensity = -1;
    this._rebuildDwarfTomatoPots(this.lastDensity || 42);
  }

  _buildVenloGreenhouse() {
    const cfg = this.geomConfig;
    const W = cfg.widthM;
    const L = cfg.lengthM;
    const H = cfg.gutterHeightM;
    const spans = cfg.spans;
    const spanW = W / spans;
    const roofRise = Math.min(1.15, spanW * 0.21); // ~22 deg standard Venlo pitch
    const ridgeH = H + roofRise;
    const halfW = W / 2, halfL = L / 2;

    const matWhiteFloor = new THREE.MeshStandardMaterial({
      color: 0xe6ece8, roughness: 0.76, metalness: 0.02, envMapIntensity: 0.85,
    });
    const matAisle = new THREE.MeshStandardMaterial({
      color: 0xbec7c2, bumpMap: this.concreteMaps.bumpMap, bumpScale: 0.014, roughness: 0.88,
    });
    // Satin powder-coated structural steel (columns & Warren trusses)
    const matSteel = new THREE.MeshPhysicalMaterial({
      color: 0xe2e8ec, metalness: 0.24, roughness: 0.36, roughnessMap: this.metalMaps.roughnessMap,
      bumpMap: this.metalMaps.bumpMap, bumpScale: 0.003, clearcoat: 0.35, clearcoatRoughness: 0.28, envMapIntensity: 1.35,
    });
    // Industrial anodized aluminum (gutters, mullions, roof glazing bars, bench rims)
    const matAlum = new THREE.MeshStandardMaterial({
      color: 0x9aa8b2, metalness: 0.90, roughness: 0.36, roughnessMap: this.metalMaps.roughnessMap,
      bumpMap: this.metalMaps.bumpMap, bumpScale: 0.005, envMapIntensity: 2.0,
    });
    // Dark EPDM rubber glazing gasket trim
    const matGasket = new THREE.MeshStandardMaterial({ color: 0x1b2228, roughness: 0.88, metalness: 0.04 });
    // True Physical Fresnel Glazing adapted to Cover Material (Single/Double Glass, PO Film, PC Sheet), AR Coating & Summer Whitewash
    const coverMatKey = cfg.coverMaterial || "single_glass";
    const arKey = cfg.arCoating || "none";
    const wwFrac = Math.max(0, Math.min(1, (cfg.whitewashPct || 0) / 60.0));
    const coverPresets = {
      single_glass: { col: 0x62a2b4, op: 0.28, rough: 0.04, clearcoat: 1.0, ior: 1.52, env: 2.1, fMin: 0.23, fMax: 0.64 },
      double_glass: { col: 0x4b8ca6, op: 0.35, rough: 0.04, clearcoat: 1.0, ior: 1.56, env: 2.5, fMin: 0.30, fMax: 0.72 },
      poly_film:    { col: 0xd4e2e8, op: 0.42, rough: 0.38, clearcoat: 0.32, ior: 1.46, env: 1.2, fMin: 0.34, fMax: 0.66 },
      pc_sheet:     { col: 0xc2d5e2, op: 0.50, rough: 0.48, clearcoat: 0.22, ior: 1.58, env: 1.1, fMin: 0.40, fMax: 0.72 },
    };
    const cp = coverPresets[coverMatKey] || coverPresets.single_glass;
    const arColor = arKey === "double" ? 0x46b8b0 : arKey === "single" ? 0x52aeb2 : cp.col;
    const arOpDelta = arKey === "double" ? -0.07 : arKey === "single" ? -0.04 : 0.0;
    const baseGlassCol = new THREE.Color(coverMatKey.includes("glass") ? arColor : cp.col);
    const roofGlassCol = baseGlassCol.clone().lerp(new THREE.Color(0xf4f7fa), wwFrac * 0.82);

    const matGlass = applyFresnelGlassShader(new THREE.MeshPhysicalMaterial({
      color: roofGlassCol, transparent: true,
      opacity: Math.max(0.14, Math.min(0.84, cp.op + arOpDelta + wwFrac * 0.42)),
      roughness: Math.min(0.88, cp.rough + wwFrac * 0.56),
      metalness: 0.05, clearcoat: Math.max(0.15, cp.clearcoat * (1.0 - wwFrac * 0.75)),
      clearcoatRoughness: 0.03 + wwFrac * 0.45, reflectivity: 1.0, ior: cp.ior,
      envMapIntensity: cp.env * (1.0 - wwFrac * 0.45), side: THREE.DoubleSide, depthWrite: false,
    }), Math.min(0.82, cp.fMin + wwFrac * 0.45), Math.min(0.92, cp.fMax + wwFrac * 0.25), [0.06, 0.16, 0.17]);
    this.refs.roofGlassMat = matGlass;
    this.refs.baseRoofRoughness = matGlass.roughness;

    const matVentGlass = applyFresnelGlassShader(new THREE.MeshPhysicalMaterial({
      color: roofGlassCol.clone().multiplyScalar(0.92), transparent: true,
      opacity: Math.max(0.20, Math.min(0.86, cp.op + 0.07 + arOpDelta + wwFrac * 0.38)),
      roughness: Math.min(0.88, cp.rough + 0.01 + wwFrac * 0.52),
      metalness: 0.05, clearcoat: Math.max(0.15, cp.clearcoat * (1.0 - wwFrac * 0.75)),
      clearcoatRoughness: 0.04 + wwFrac * 0.45, reflectivity: 1.0, ior: cp.ior,
      envMapIntensity: cp.env * (1.0 - wwFrac * 0.45), side: THREE.DoubleSide,
    }), Math.min(0.85, cp.fMin + 0.06 + wwFrac * 0.42), Math.min(0.94, cp.fMax + 0.05 + wwFrac * 0.22), [0.06, 0.15, 0.17]);

    const floorSheet = new THREE.Mesh(new THREE.PlaneGeometry(W - 0.08, L - 0.08), matWhiteFloor);
    floorSheet.rotation.x = -Math.PI / 2;
    floorSheet.position.y = 0.01;
    floorSheet.receiveShadow = true;
    this.ghRoot.add(floorSheet);

    // PBR Textured Concrete Foundation Apron (Albedo + Bump + Roughness) & Perimeter Curb + Baked Contact AO
    const apron = new THREE.Mesh(
      new THREE.BoxGeometry(W + 2.4, 0.14, L + 2.4),
      new THREE.MeshStandardMaterial({
        map: this.concreteMaps.map,
        bumpMap: this.concreteMaps.bumpMap,
        bumpScale: 0.018,
        roughnessMap: this.concreteMaps.roughnessMap,
        roughness: 0.86,
        metalness: 0.04,
      })
    );
    apron.position.y = -0.07;
    apron.receiveShadow = true;
    const apronAO = new THREE.Mesh(
      new THREE.PlaneGeometry(W + 3.8, L + 3.8),
      new THREE.MeshBasicMaterial({ map: this.contactAOTex, transparent: true, opacity: 0.42, depthWrite: false })
    );
    apronAO.rotation.x = -Math.PI / 2;
    apronAO.position.y = -0.132;
    const curbMat = new THREE.MeshStandardMaterial({
      color: 0x8e9993, bumpMap: this.concreteMaps.bumpMap, bumpScale: 0.014, roughness: 0.85,
    });
    const curbL = new THREE.Mesh(new THREE.BoxGeometry(0.18, 0.22, L + 0.18), curbMat); curbL.position.set(-halfW - 0.05, 0.11, 0);
    const curbR = curbL.clone(); curbR.position.x = halfW + 0.05;
    const curbF = new THREE.Mesh(new THREE.BoxGeometry(W + 0.24, 0.22, 0.18), curbMat); curbF.position.set(0, 0.11, halfL + 0.05);
    const curbB = curbF.clone(); curbB.position.z = -halfL - 0.05;
    this.ghRoot.add(apron, apronAO, curbL, curbR, curbF, curbB);

    // Front corridor walkway strip (Bleiswijk CAD: front corridor at +Z side)
    const frontWalkW = Math.max(1.2, Math.min(2.4, L - cfg.benchLengthM - 1.2));
    const frontPath = new THREE.Mesh(new THREE.PlaneGeometry(W - 0.2, frontWalkW), matAisle);
    frontPath.rotation.x = -Math.PI / 2;
    frontPath.position.set(0, 0.014, halfL - frontWalkW / 2 - 0.06);
    this.ghRoot.add(frontPath);

    // Columns, gutters & Venlo trusses (chamfered beveled extruded beams for crisp metallic edge highlights)
    const colGeo = createBeveledBeamGeo(0.105, 0.105, H, 0.016);
    colGeo.rotateX(Math.PI / 2);
    const gutterGeo = createBeveledBeamGeo(0.16, 0.125, L + 0.12, 0.018);
    const nBaysZ = Math.max(2, Math.round(L / 4.2));
    const trussZ = [];
    for (let i = 0; i <= nBaysZ; i++) trussZ.push(-halfL + (i / nBaysZ) * L);

    for (let s = 0; s <= spans; s++) {
      const bx = -halfW + s * spanW;
      for (const bz of trussZ) {
        const col = new THREE.Mesh(colGeo, matSteel);
        col.position.set(bx, H / 2, bz);
        col.castShadow = true;
        this.ghRoot.add(col);
      }
      const gutter = new THREE.Mesh(gutterGeo, matAlum);
      gutter.position.set(bx, H, 0);
      gutter.castShadow = true;
      this.ghRoot.add(gutter);
    }
    // Architectural 470mm Venlo Warren Lattice Trusses (upper chord, lower chord & diagonal web struts)
    const trussH = 0.36;
    const trussTopY = H - 0.08;
    const trussBotY = trussTopY - trussH;
    const nDiag = Math.max(4, Math.round(spanW / 0.85));
    const diagDx = spanW / nDiag;
    const diagLen = Math.hypot(diagDx, trussH);
    const diagAngle = Math.atan2(trussH, diagDx);
    const diagGeo = new THREE.BoxGeometry(diagLen, 0.028, 0.028);

    for (const bz of trussZ) {
      const topChord = new THREE.Mesh(new THREE.BoxGeometry(W, 0.06, 0.06), matSteel);
      topChord.position.set(0, trussTopY, bz);
      const botChord = new THREE.Mesh(new THREE.BoxGeometry(W, 0.045, 0.045), matSteel);
      botChord.position.set(0, trussBotY, bz);
      this.ghRoot.add(topChord, botChord);

      for (let s = 0; s < spans; s++) {
        const spanStart = -halfW + s * spanW;
        const cx = spanStart + spanW * 0.5;
        const king = new THREE.Mesh(new THREE.BoxGeometry(0.05, roofRise, 0.05), matSteel);
        king.position.set(cx, (H + ridgeH) / 2, bz);
        this.ghRoot.add(king);

        // Warren zig-zag diagonal web members across each span
        for (let di = 0; di < nDiag; di++) {
          const strut = new THREE.Mesh(diagGeo, matSteel);
          strut.position.set(spanStart + (di + 0.5) * diagDx, (trussTopY + trussBotY) / 2, bz);
          strut.rotation.z = (di % 2 === 0) ? diagAngle : -diagAngle;
          this.ghRoot.add(strut);
        }
      }
    }

    // Glass walls, vertical mullions & horizontal architectural transom rails
    const sideGlassGeo = new THREE.PlaneGeometry(L, H);
    const wL = new THREE.Mesh(sideGlassGeo, matGlass); wL.rotation.y = Math.PI / 2; wL.position.set(-halfW, H / 2, 0); this.ghRoot.add(wL);
    const wR = new THREE.Mesh(sideGlassGeo, matGlass); wR.rotation.y = Math.PI / 2; wR.position.set(halfW, H / 2, 0); this.ghRoot.add(wR);
    const endGlassGeo = new THREE.PlaneGeometry(W, H);
    const wF = new THREE.Mesh(endGlassGeo, matGlass); wF.position.set(0, H / 2, halfL); this.ghRoot.add(wF);
    const wB = new THREE.Mesh(endGlassGeo, matGlass); wB.position.set(0, H / 2, -halfL); this.ghRoot.add(wB);

    const mullionV = new THREE.BoxGeometry(0.032, H, 0.032);
    const gasketV = new THREE.BoxGeometry(0.038, H, 0.012);
    const stepZ = L / Math.max(4, Math.round(L / 2.0));
    for (let z = -halfL; z <= halfL + 0.01; z += stepZ) {
      const mL = new THREE.Mesh(mullionV, matAlum); mL.position.set(-halfW, H / 2, z);
      const gL = new THREE.Mesh(gasketV, matGasket); gL.position.set(-halfW, H / 2, z);
      const mR = new THREE.Mesh(mullionV, matAlum); mR.position.set(halfW, H / 2, z);
      const gR = new THREE.Mesh(gasketV, matGasket); gR.position.set(halfW, H / 2, z);
      this.ghRoot.add(mL, gL, mR, gR);
    }
    const gasketEndV = new THREE.BoxGeometry(0.012, H, 0.038);
    const stepX = W / Math.max(4, Math.round(W / 1.6));
    for (let x = -halfW; x <= halfW + 0.01; x += stepX) {
      const mF = new THREE.Mesh(mullionV, matAlum); mF.position.set(x, H / 2, halfL);
      const gF = new THREE.Mesh(gasketEndV, matGasket); gF.position.set(x, H / 2, halfL);
      const mB = new THREE.Mesh(mullionV, matAlum); mB.position.set(x, H / 2, -halfL);
      const gB = new THREE.Mesh(gasketEndV, matGasket); gB.position.set(x, H / 2, -halfL);
      this.ghRoot.add(mF, gF, mB, gB);
    }
    // Horizontal aluminum transom rails on all 4 facades
    const transomSideGeo = new THREE.BoxGeometry(0.030, 0.036, L);
    const transomEndGeo = new THREE.BoxGeometry(W, 0.036, 0.030);
    for (const fracY of [0.34, 0.68]) {
      const ty = H * fracY;
      const tL = new THREE.Mesh(transomSideGeo, matAlum); tL.position.set(-halfW, ty, 0);
      const tR = new THREE.Mesh(transomSideGeo, matAlum); tR.position.set(halfW, ty, 0);
      const tF = new THREE.Mesh(transomEndGeo, matAlum); tF.position.set(0, ty, halfL);
      const tB = new THREE.Mesh(transomEndGeo, matAlum); tB.position.set(0, ty, -halfL);
      this.ghRoot.add(tL, tR, tF, tB);
    }

    // Venlo Roof Bays (exact Z-tilted roof glass + triangular gable glass) + Framed Roof Vents
    const halfSpan = spanW / 2;
    const slope = Math.atan2(roofRise, halfSpan);
    const roofW = Math.hypot(halfSpan, roofRise);
    const armMat = new THREE.MeshStandardMaterial({ color: 0x64748b, metalness: 0.85, roughness: 0.25 });

    const roofPaneGeo = new THREE.PlaneGeometry(roofW, L);
    roofPaneGeo.rotateX(-Math.PI / 2);

    const gableShape = new THREE.Shape();
    gableShape.moveTo(-halfSpan, 0);
    gableShape.lineTo(halfSpan, 0);
    gableShape.lineTo(0, roofRise);
    gableShape.closePath();
    const gableGeo = new THREE.ShapeGeometry(gableShape);

    const ventsPerSpan = L >= 15 ? 2 : 1;
    const ventScaleLin = Math.sqrt(Math.max(0.5, Math.min(1.8, cfg.ventAreaScale || 1.0)));
    const sashLen = Math.min(L * 0.78 / ventsPerSpan, Math.min(4.8, (L / ventsPerSpan) * 0.56) * ventScaleLin);
    const sashW = Math.min(roofW * 0.82, Math.min(1.42, roofW * 0.56) * ventScaleLin);

    const ridgeGeo = createBeveledBeamGeo(0.11, 0.095, L + 0.1, 0.014);
    const roofAstragalGeo = new THREE.BoxGeometry(roofW, 0.030, 0.026);
    const roofBarStepZ = L / Math.max(4, Math.round(L / 1.25));

    for (let s = 0; s < spans; s++) {
      const cx = -halfW + (s + 0.5) * spanW;
      const ridge = new THREE.Mesh(ridgeGeo, matAlum);
      ridge.position.set(cx, ridgeH, 0);
      this.ghRoot.add(ridge);

      const pL = new THREE.Mesh(roofPaneGeo, matGlass);
      pL.position.set(cx - halfSpan / 2, (H + ridgeH) / 2, 0);
      pL.rotation.z = slope;
      const pR = new THREE.Mesh(roofPaneGeo, matGlass);
      pR.position.set(cx + halfSpan / 2, (H + ridgeH) / 2, 0);
      pR.rotation.z = -slope;
      this.ghRoot.add(pL, pR);

      // Authentic Venlo roof glazing bars (astragals every ~1.25m along the roof slope)
      for (let rz = -halfL + roofBarStepZ; rz < halfL - 0.1; rz += roofBarStepZ) {
        const barL = new THREE.Mesh(roofAstragalGeo, matAlum);
        barL.position.set(cx - halfSpan / 2, (H + ridgeH) / 2, rz); barL.rotation.z = slope;
        const barR = new THREE.Mesh(roofAstragalGeo, matAlum);
        barR.position.set(cx + halfSpan / 2, (H + ridgeH) / 2, rz); barR.rotation.z = -slope;
        this.ghRoot.add(barL, barR);
      }

      const gF = new THREE.Mesh(gableGeo, matGlass); gF.position.set(cx, H, halfL);
      const gB = new THREE.Mesh(gableGeo, matGlass); gB.position.set(cx, H, -halfL);
      this.ghRoot.add(gF, gB);
      for (const rz of [-halfL, halfL]) {
        const rafL = new THREE.Mesh(new THREE.BoxGeometry(roofW, 0.055, 0.055), matAlum);
        rafL.position.set(cx - halfSpan / 2, (H + ridgeH) / 2, rz); rafL.rotation.z = slope;
        const rafR = new THREE.Mesh(new THREE.BoxGeometry(roofW, 0.055, 0.055), matAlum);
        rafR.position.set(cx + halfSpan / 2, (H + ridgeH) / 2, rz); rafR.rotation.z = -slope;
        this.ghRoot.add(rafL, rafR);
      }

      for (let vi = 0; vi < ventsPerSpan; vi++) {
        const vz = ventsPerSpan === 1 ? 0 : (-L * 0.25 + vi * L * 0.5);
        const dx = (sashW / 2) * Math.cos(slope);
        const dy = (sashW / 2) * Math.sin(slope);

        const leePivot = new THREE.Group();
        leePivot.position.set(cx, ridgeH, vz);
        const leePane = new THREE.Mesh(new THREE.BoxGeometry(sashW, 0.04, sashLen), matVentGlass);
        leePane.position.set(-dx, -dy, 0); leePane.rotation.z = slope;
        const leeRimTop = new THREE.Mesh(new THREE.BoxGeometry(sashW + 0.04, 0.065, 0.055), matAlum);
        leeRimTop.position.set(-dx, -dy, sashLen / 2); leeRimTop.rotation.z = slope;
        const leeRimBot = leeRimTop.clone(); leeRimBot.position.z = -sashLen / 2;
        const leeEdge = new THREE.Mesh(new THREE.BoxGeometry(0.055, 0.065, sashLen + 0.04), matAlum);
        leeEdge.position.set(-dx * 1.92, -dy * 1.92, 0); leeEdge.rotation.z = slope;
        leePivot.add(leePane, leeRimTop, leeRimBot, leeEdge);
        this.ghRoot.add(leePivot);
        this.refs.leeVents.push(leePivot);

        const leeArm = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.02, 0.9, 8), armMat);
        leeArm.position.set(cx - dx * 1.65, H + 0.12, vz); leeArm.rotation.z = -0.35;
        this.ghRoot.add(leeArm);
        this.refs.leeArms.push(leeArm);

        const windPivot = new THREE.Group();
        windPivot.position.set(cx, ridgeH, vz);
        const windPane = new THREE.Mesh(new THREE.BoxGeometry(sashW, 0.04, sashLen), matVentGlass);
        windPane.position.set(dx, -dy, 0); windPane.rotation.z = -slope;
        const windRimTop = new THREE.Mesh(new THREE.BoxGeometry(sashW + 0.04, 0.065, 0.055), matAlum);
        windRimTop.position.set(dx, -dy, sashLen / 2); windRimTop.rotation.z = -slope;
        const windRimBot = windRimTop.clone(); windRimBot.position.z = -sashLen / 2;
        const windEdge = new THREE.Mesh(new THREE.BoxGeometry(0.055, 0.065, sashLen + 0.04), matAlum);
        windEdge.position.set(dx * 1.92, -dy * 1.92, 0); windEdge.rotation.z = -slope;
        windPivot.add(windPane, windRimTop, windRimBot, windEdge);
        this.ghRoot.add(windPivot);
        this.refs.windVents.push(windPivot);

        const windArm = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.02, 0.9, 8), armMat);
        windArm.position.set(cx + dx * 1.65, H + 0.12, vz); windArm.rotation.z = 0.35;
        this.ghRoot.add(windArm);
        this.refs.windArms.push(windArm);
      }
    }

    // Dual-layer pleated overhead screens (clean overhead curtains, opacity reflects user hardware params)
    const esOp = Math.max(0.20, Math.min(0.88, 1.0 - (cfg.esTransmittancePct ?? 68) / 100.0 + 0.24));
    const bsOp = Math.max(0.70, Math.min(0.98, (cfg.bsOpacityPct ?? 98) / 100.0));
    this._buildPleatedScreen("energy", H - 0.24, W - 0.28, L - 0.28, 0x5c768a, esOp, 0.45);
    this._buildPleatedScreen("blackout", H - 0.44, W - 0.28, L - 0.28, 0x0b0f14, bsOp, 0.08);

    // Materials for Tables, Under-Table Heating Pipes & Fluence VYPR 4i LED Fixtures
    this.refs.pipeMat = new THREE.MeshStandardMaterial({
      color: 0xd0d4d6, metalness: 0.68, roughness: 0.28, roughnessMap: this.metalMaps.roughnessMap,
      envMapIntensity: 1.6, emissive: 0xff3b00, emissiveIntensity: 0.0,
    });
    this.refs.ledStripMat = new THREE.MeshStandardMaterial({
      color: 0x6b21a8, roughness: 0.15, emissive: 0xff47e8, emissiveIntensity: 0.0,
    });
    this.refs.ledBeamMat = new THREE.MeshBasicMaterial({
      color: 0xf052f7, transparent: true, opacity: 0.0, side: THREE.DoubleSide, depthWrite: false,
    });
    const matLedBody = new THREE.MeshStandardMaterial({
      color: 0x161b20, metalness: 0.88, roughness: 0.28, roughnessMap: this.metalMaps.roughnessMap, envMapIntensity: 1.75,
    });
    const matBenchTray = new THREE.MeshStandardMaterial({ color: 0x2f3c44, roughness: 0.78, metalness: 0.06 });
    const matBenchRim = new THREE.MeshStandardMaterial({
      color: 0xaab6c0, metalness: 0.88, roughness: 0.30, roughnessMap: this.metalMaps.roughnessMap,
      bumpMap: this.metalMaps.bumpMap, bumpScale: 0.004, envMapIntensity: 1.85,
    });

    // Compute exact bench layout (exact Bleiswijk CAD when using default 9.6x10m & 3 tables)
    const nBenches = cfg.benchCount;
    const maxAllowedBenchW = (W - 0.8 - Math.max(0, nBenches - 1) * 0.45) / nBenches;
    const benchW = Math.min(cfg.benchWidthM, Math.max(0.85, maxAllowedBenchW));
    const benchL = Math.min(cfg.benchLengthM, L - 1.4);
    const benchY = 0.80;
    const isExactAGC = Math.abs(W - 9.6) < 0.05 && Math.abs(L - 10.0) < 0.05 && nBenches === 3 && Math.abs(benchW - 1.62) < 0.05;
    const benchXs = [];
    if (isExactAGC) {
      // Exact Bleiswijk CAD (Fig 3): left 1.20m -> 1.62m table -> 0.81m aisle -> 1.62m -> 0.81m -> 1.62m -> 1.92m rest
      benchXs.push(-2.79, -0.36, 2.07);
    } else {
      const totalBenchesW = nBenches * benchW;
      const gap = Math.min(0.85, Math.max(0.42, (W - totalBenchesW - 1.2) / Math.max(1, nBenches - 1)));
      const spanTotal = totalBenchesW + gap * (nBenches - 1);
      const startX = -spanTotal / 2 + benchW / 2;
      for (let i = 0; i < nBenches; i++) benchXs.push(startX + i * (benchW + gap));
    }
    const benchZ = isExactAGC ? -0.74 : -(L - benchL) * 0.18;
    this.layoutMeta = { benchXs, benchW, benchL, benchZ, benchY };

    // Under-Table Heating Pipes (Exact Bleiswijk CAD Fig 3: 6 pairs = 12 pipes, 620mm pair / 905mm gap, Ø51mm)
    const pipeLen = Math.min(L - 1.2, benchL + 1.2);
    const pipeRadius = 0.0255 * ((cfg.pipeDiameterMm || 51) / 51.0); // True 51mm OD -> 25.5mm radius
    const pipeGeo = new THREE.CylinderGeometry(pipeRadius, pipeRadius, pipeLen, 10);
    pipeGeo.rotateX(Math.PI / 2);
    const pipeXs = [];
    if (isExactAGC) {
      // Exact Bleiswijk CAD coordinates from left wall (-4.80m): 452.5mm margin, 6 pairs of (620mm + 905mm)
      let px = -halfW + 0.4525;
      for (let i = 0; i < 6; i++) {
        pipeXs.push(px, px + 0.62);
        px += 0.62 + 0.905;
      }
    } else {
      const nPipePairs = Math.max(3, Math.round(W / 1.55));
      const pairSpan = (W - 0.9) / nPipePairs;
      for (let i = 0; i < nPipePairs; i++) {
        const cx = -halfW + 0.45 + (i + 0.5) * pairSpan;
        pipeXs.push(cx - 0.31, cx + 0.31);
      }
    }
    const pipeY = 0.15;
    const matBracket = new THREE.MeshStandardMaterial({ color: 0x64748b, metalness: 0.82, roughness: 0.30 });
    const bracketPostGeo = new THREE.BoxGeometry(0.024, pipeY - 0.02, 0.024);
    const bracketBaseGeo = new THREE.BoxGeometry(0.075, 0.014, 0.055);
    const nPipeStands = Math.max(3, Math.round(pipeLen / 2.2) + 1);
    for (const px of pipeXs) {
      const pMesh = new THREE.Mesh(pipeGeo, this.refs.pipeMat);
      pMesh.position.set(px, pipeY, benchZ);
      pMesh.castShadow = true;
      this.ghRoot.add(pMesh);
      this.refs.pipes.push(pMesh);

      // Galvanized floor support brackets under every heating pipe
      for (let si = 0; si < nPipeStands; si++) {
        const sz = benchZ - pipeLen * 0.44 + (si / (nPipeStands - 1)) * (pipeLen * 0.88);
        const post = new THREE.Mesh(bracketPostGeo, matBracket);
        post.position.set(px, pipeY / 2, sz);
        const base = new THREE.Mesh(bracketBaseGeo, matBracket);
        base.position.set(px, 0.017, sz);
        this.ghRoot.add(post, base);
      }
    }

    // Build Ebb-and-Flow Tables (0.80m high) with guaranteed zero pipe-leg collision, cross-bracing & Contact AO
    const safeLegX = (rawX, bx) => {
      let x = rawX;
      for (const px of pipeXs) {
        if (Math.abs(x - px) < 0.095) {
          x = px + (x >= bx ? 0.105 : -0.105);
        }
      }
      return x;
    };
    const matBenchAO = new THREE.MeshBasicMaterial({
      map: this.contactAOTex, transparent: true, opacity: 0.34, depthWrite: false,
    });
    const matFootPad = new THREE.MeshStandardMaterial({ color: 0x1e293b, roughness: 0.9 });
    const footPadGeo = new THREE.BoxGeometry(0.076, 0.018, 0.076);
    benchXs.forEach((bx) => {
      const tray = new THREE.Mesh(new THREE.BoxGeometry(benchW, 0.055, benchL), matBenchTray);
      tray.position.set(bx, benchY, benchZ);
      tray.receiveShadow = true;
      tray.castShadow = true;
      const rim = new THREE.Mesh(new THREE.BoxGeometry(benchW + 0.07, 0.085, benchL + 0.07), matBenchRim);
      rim.position.set(bx, benchY - 0.02, benchZ);
      // Soft baked Contact AO shadow plane on floor underneath each rolling bench
      const benchAO = new THREE.Mesh(new THREE.PlaneGeometry(benchW + 0.42, benchL + 0.42), matBenchAO);
      benchAO.rotation.x = -Math.PI / 2;
      benchAO.position.set(bx, 0.012, benchZ);
      this.ghRoot.add(rim, tray, benchAO);

      const legX1 = safeLegX(bx - benchW * 0.445, bx);
      const legX2 = safeLegX(bx + benchW * 0.445, bx);
      const legSpan = Math.abs(legX2 - legX1);
      const legMidX = (legX1 + legX2) * 0.5;
      const legCols = Math.max(2, Math.round(benchL / 2.2) + 1);
      for (let li = 0; li < legCols; li++) {
        const lz = benchZ - benchL * 0.44 + (li / (legCols - 1)) * (benchL * 0.88);
        const l1 = new THREE.Mesh(new THREE.BoxGeometry(0.05, benchY, 0.05), matAlum);
        l1.position.set(legX1, benchY / 2, lz);
        const l2 = new THREE.Mesh(new THREE.BoxGeometry(0.05, benchY, 0.05), matAlum);
        l2.position.set(legX2, benchY / 2, lz);
        // Horizontal cross-brace + rubber foot pads
        const brace = new THREE.Mesh(new THREE.BoxGeometry(legSpan, 0.032, 0.032), matAlum);
        brace.position.set(legMidX, 0.34, lz);
        const f1 = new THREE.Mesh(footPadGeo, matFootPad); f1.position.set(legX1, 0.019, lz);
        const f2 = new THREE.Mesh(footPadGeo, matFootPad); f2.position.set(legX2, 0.019, lz);
        this.ghRoot.add(l1, l2, brace, f1, f2);
      }
    });

    // Suspended Fluence VYPR 4i LED Fixtures (Bleiswijk CAD Fig 4: 8 fixtures in 2 rows x 4 at y = 3.31m; auto 1/2/3/4 rows)
    const ledY = Math.min(H - 1.05, 3.31);
    const rodLen = Math.max(0.4, (H - 0.46) - ledY);
    const hangerGeo = new THREE.CylinderGeometry(0.012, 0.012, rodLen, 6);
    const ledRows = Math.max(1, Math.min(4, cfg.ledRows || (cfg.ledCount <= 4 ? 1 : cfg.ledCount <= 10 ? 2 : cfg.ledCount <= 18 ? 3 : 4)));
    const ledsPerRow = Math.max(1, Math.ceil(cfg.ledCount / ledRows));
    if (cfg.ledCount > 0 && ledRows > 0) {
      const ledRowXs = (isExactAGC && ledRows === 2)
        ? [-2.48, 1.77] // Exact Bleiswijk CAD Fig 4 (2.32m from left wall, 4.25m apart)
        : Array.from({ length: ledRows }, (_, ri) => {
            const spanMinX = Math.max(-halfW + 1.0, benchXs[0] - benchW * 0.25);
            const spanMaxX = Math.min(halfW - 1.0, benchXs[benchXs.length - 1] + benchW * 0.25);
            return ledRows === 1 ? (spanMinX + spanMaxX) / 2 : spanMinX + (ri / (ledRows - 1)) * (spanMaxX - spanMinX);
          });
      let placedLeds = 0;
      for (let ri = 0; ri < ledRows; ri++) {
        const lx = ledRowXs[ri];
        for (let fi = 0; fi < ledsPerRow && placedLeds < cfg.ledCount; fi++) {
          placedLeds++;
          const lz = ledsPerRow === 1
            ? benchZ
            : (benchZ - benchL * 0.45) + (fi / (ledsPerRow - 1)) * (benchL * 0.90);
          const ledHousing = new THREE.Mesh(new THREE.BoxGeometry(0.18, 0.075, 1.12), matLedBody);
          ledHousing.position.set(lx, ledY, lz);
          ledHousing.castShadow = true;
          const ledStrip = new THREE.Mesh(new THREE.BoxGeometry(0.13, 0.032, 1.06), this.refs.ledStripMat);
          ledStrip.position.set(lx, ledY - 0.045, lz);
          this.ghRoot.add(ledHousing, ledStrip);
          for (const hz of [-0.42, 0.42]) {
            const rod = new THREE.Mesh(hangerGeo, matAlum);
            rod.position.set(lx, ledY + rodLen / 2, lz + hz);
            this.ghRoot.add(rod);
          }
        }
        // Subtle grow-light wash plane over tables under each LED row
        const beam = new THREE.Mesh(new THREE.PlaneGeometry(Math.min(2.4, W / ledRows), benchL), this.refs.ledBeamMat);
        beam.rotation.x = -Math.PI / 2;
        beam.position.set(lx, benchY + 0.52, benchZ);
        this.ghRoot.add(beam);
      }

      const nLights = Math.max(2, Math.min(4, Math.round(L / 4.5)));
      for (let i = 0; i < nLights; i++) {
        const lz = -benchL * 0.35 + (i / Math.max(1, nLights - 1)) * (benchL * 0.70) + benchZ;
        const pl = new THREE.PointLight(0xf270f7, 0.0, Math.max(12, W * 1.3), 1.5);
        pl.position.set(0, ledY - 0.15, lz);
        this.ghRoot.add(pl);
        this.refs.ledLights.push(pl);
      }
    }

    // 6. Inter-lighting LED Bars (suspended at mid-canopy height along each bench when installed)
    if ((cfg.interLightPar || 0) > 0) {
      this.refs.interLightMat = new THREE.MeshStandardMaterial({
        color: 0xf0abfc, emissive: 0xe879f9, emissiveIntensity: 0.0, roughness: 0.25, metalness: 0.1,
      });
      const ilY = benchY + (this.cropKey === "cherry_tomato" || this.cropKey === "cucumber" ? 1.05 : 0.36);
      const barGeo = new THREE.CylinderGeometry(0.018, 0.018, benchL * 0.92, 8);
      barGeo.rotateX(Math.PI / 2);
      const railGeo = new THREE.BoxGeometry(0.032, 0.022, benchL * 0.94);
      for (const bx of benchXs) {
        const rail = new THREE.Mesh(railGeo, matAlum);
        rail.position.set(bx, ilY + 0.02, benchZ);
        const bar = new THREE.Mesh(barGeo, this.refs.interLightMat);
        bar.position.set(bx, ilY, benchZ);
        this.ghRoot.add(rail, bar);
      }
    }

    // 7. Forced Ventilation / Exhaust Axial Fans on rear gable wall (-Z) — also auto-shown when Pad & Fan is installed!
    if ((cfg.forcedVentM3M2H || 0) > 0.1 || (cfg.padFanSpec && cfg.padFanSpec !== "none")) {
      const nFans = Math.max(2, Math.min(4, spans));
      const fanY = Math.min(H - 0.95, 2.35);
      const fanR = 0.44;
      const shroudMat = new THREE.MeshStandardMaterial({ color: 0x64748b, metalness: 0.82, roughness: 0.32 });
      const bladeMat = new THREE.MeshStandardMaterial({ color: 0x0ea5e9, metalness: 0.45, roughness: 0.35 });
      const flowMat = new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.32, side: THREE.DoubleSide, depthWrite: false });
      for (let fi = 0; fi < nFans; fi++) {
        const fx = -halfW + ((fi + 0.5) / nFans) * W;
        const fz = -halfL + 0.12;
        const housing = new THREE.Mesh(new THREE.BoxGeometry(fanR * 2.25, fanR * 2.25, 0.22), shroudMat);
        housing.position.set(fx, fanY, fz);
        const ring = new THREE.Mesh(new THREE.TorusGeometry(fanR, 0.035, 8, 24), matAlum);
        ring.position.set(fx, fanY, fz + 0.12);
        const rotor = new THREE.Group();
        rotor.position.set(fx, fanY, fz + 0.08);
        const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.09, 0.08, 12), matLedBody);
        hub.rotation.x = Math.PI / 2;
        rotor.add(hub);
        for (let b = 0; b < 5; b++) {
          const blade = new THREE.Mesh(new THREE.BoxGeometry(0.11, fanR * 0.82, 0.015), bladeMat);
          const ang = (b / 5) * Math.PI * 2;
          blade.position.set(Math.cos(ang) * fanR * 0.46, Math.sin(ang) * fanR * 0.46, 0);
          blade.rotation.z = ang - Math.PI / 2;
          blade.rotation.y = 0.32;
          rotor.add(blade);
        }
        this.ghRoot.add(housing, ring, rotor);
        this.refs.fanBlades.push(rotor);

        for (let s = 0; s < 3; s++) {
          const streak = new THREE.Mesh(new THREE.PlaneGeometry(0.05, 0.95), flowMat);
          streak.rotation.x = Math.PI / 2;
          streak.position.set(fx + (s - 1) * 0.22, fanY + (s % 2 ? 0.12 : -0.10), fz + 0.6 + s * 0.7);
          streak.userData = { baseZ: fz + 0.35, phase: s * 0.33 + fi * 0.19, travel: Math.min(3.8, L * 0.35) };
          this.ghRoot.add(streak);
          this.refs.fanFlowLines.push(streak);
        }
      }
    }

    // 8. Crop-Level Grow Heating Pipes (株间加热管)
    if (cfg.growPipeSpec && cfg.growPipeSpec !== "none") {
      const gpR = cfg.growPipeSpec === "35" ? 0.0175 : 0.014;
      const gpGeo = new THREE.CylinderGeometry(gpR, gpR, benchL * 0.95, 8);
      gpGeo.rotateX(Math.PI / 2);
      const gpY = benchY + (this.cropKey === "cherry_tomato" || this.cropKey === "cucumber" ? 0.88 : 0.26);
      for (const bx of benchXs) {
        for (const side of [-benchW * 0.32, benchW * 0.32]) {
          const gp = new THREE.Mesh(gpGeo, this.refs.pipeMat);
          gp.position.set(bx + side, gpY, benchZ);
          this.ghRoot.add(gp);
        }
      }
    }

    // 9. HAF Horizontal Air Circulation Fans (环流风机 suspended below trusses)
    if (cfg.hafFanSpec && cfg.hafFanSpec !== "none") {
      const nHaf = cfg.hafFanSpec === "high" ? Math.max(4, spans * 2) : Math.max(2, spans);
      const hafY = H - 0.62;
      const hafMat = new THREE.MeshStandardMaterial({ color: 0xe2e8f0, metalness: 0.75, roughness: 0.30 });
      const hafBladeMat = new THREE.MeshStandardMaterial({ color: 0x334155, metalness: 0.5, roughness: 0.35 });
      for (let i = 0; i < nHaf; i++) {
        const col = i % spans;
        const row = Math.floor(i / spans);
        const hx = -halfW + ((col + 0.5) / spans) * W;
        const hz = -halfL * 0.45 + (row / Math.max(1, Math.ceil(nHaf / spans) - 1 || 1)) * (halfL * 0.9);
        const drum = new THREE.Mesh(new THREE.CylinderGeometry(0.24, 0.24, 0.22, 16, 1, true), hafMat);
        drum.rotation.x = Math.PI / 2;
        drum.position.set(hx, hafY, hz);
        const rotor = new THREE.Group();
        rotor.position.set(hx, hafY, hz);
        for (let b = 0; b < 4; b++) {
          const bl = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.36, 0.012), hafBladeMat);
          bl.rotation.z = (b / 4) * Math.PI * 2;
          rotor.add(bl);
        }
        const rod = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.52, 6), matAlum);
        rod.position.set(hx, hafY + 0.26, hz);
        this.ghRoot.add(drum, rotor, rod);
        this.refs.hafRotors.push(rotor);
      }
    }

    // 10. Evaporative Cooling Pad Wall (湿帘降温墙 on front/side wall +Z)
    if (cfg.padFanSpec && cfg.padFanSpec !== "none") {
      const padW = W * 0.78;
      const padH = Math.min(2.0, H * 0.48);
      this.refs.padMat = new THREE.MeshStandardMaterial({
        color: 0x8b5a2b, roughness: 0.88, metalness: 0.04,
      });
      const padWall = new THREE.Mesh(new THREE.BoxGeometry(padW, padH, 0.16), this.refs.padMat);
      padWall.position.set(0, 0.65 + padH / 2, halfL - 0.12);
      const padFrameTop = new THREE.Mesh(new THREE.BoxGeometry(padW + 0.16, 0.12, 0.24), matAlum);
      padFrameTop.position.set(0, 0.65 + padH + 0.06, halfL - 0.12);
      const padTrough = new THREE.Mesh(new THREE.BoxGeometry(padW + 0.16, 0.16, 0.28), matAlum);
      padTrough.position.set(0, 0.57, halfL - 0.12);
      this.ghRoot.add(padWall, padFrameTop, padTrough);
    }

    // 11. Active Heat-Recovery Dehumidifier Unit (热回收除湿机组)
    if (cfg.dehumSpec && cfg.dehumSpec !== "none") {
      const cabMat = new THREE.MeshStandardMaterial({ color: 0xf1f5f9, roughness: 0.35, metalness: 0.25 });
      const grilleMat = new THREE.MeshStandardMaterial({ color: 0x334155, roughness: 0.65, metalness: 0.5 });
      const cab = new THREE.Mesh(new THREE.BoxGeometry(0.95, 1.45, 0.68), cabMat);
      cab.position.set(halfW - 0.75, 0.74, -halfL + 0.58);
      const grille = new THREE.Mesh(new THREE.BoxGeometry(0.72, 0.55, 0.04), grilleMat);
      grille.position.set(halfW - 0.75, 1.05, -halfL + 0.93);
      this.refs.dehumLedMat = new THREE.MeshStandardMaterial({ color: 0x22c55e, emissive: 0x16a34a, emissiveIntensity: 0.2 });
      const ledDot = new THREE.Mesh(new THREE.SphereGeometry(0.035, 8, 8), this.refs.dehumLedMat);
      ledDot.position.set(halfW - 0.42, 1.35, -halfL + 0.93);
      this.ghRoot.add(cab, grille, ledDot);
    }

    // 12. Exterior Roof Shade Screen System (外遮阳网系统: folded mesh bundle always visible on left rail, unfolds across roof when active!)
    if ((cfg.extShadePct || 0) > 0) {
      const extY = ridgeH + 0.58;
      const postGeo = new THREE.CylinderGeometry(0.032, 0.032, extY - H + 0.2, 8);
      for (const sx of [-halfW, halfW]) {
        for (const sz of [-halfL, 0, halfL]) {
          const post = new THREE.Mesh(postGeo, matSteel);
          post.position.set(sx, H + (extY - H) / 2, sz);
          this.ghRoot.add(post);
        }
        const rail = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.06, L), matSteel);
        rail.position.set(sx, extY, 0);
        this.ghRoot.add(rail);
      }
      for (const sz of [-halfL, 0, halfL]) {
        const beam = new THREE.Mesh(new THREE.BoxGeometry(W, 0.05, 0.05), matSteel);
        beam.position.set(0, extY, sz);
        this.ghRoot.add(beam);
      }
      // Subtle woven shade-net striped canvas texture so mesh is unmistakable
      const sc = document.createElement("canvas");
      sc.width = 64; sc.height = 64;
      const sctx = sc.getContext("2d");
      sctx.fillStyle = "#1e293b"; sctx.fillRect(0, 0, 64, 64);
      sctx.strokeStyle = "#475569"; sctx.lineWidth = 2;
      for (let i = 0; i < 64; i += 8) {
        sctx.beginPath(); sctx.moveTo(i, 0); sctx.lineTo(i, 64); sctx.stroke();
        sctx.beginPath(); sctx.moveTo(0, i); sctx.lineTo(64, i); sctx.stroke();
      }
      const shadeTex = new THREE.CanvasTexture(sc);
      shadeTex.wrapS = shadeTex.wrapT = THREE.RepeatWrapping;
      shadeTex.repeat.set(W * 2, L * 2);

      const shadeMat = new THREE.MeshStandardMaterial({
        map: shadeTex, color: 0x334155, transparent: true,
        opacity: Math.min(0.86, 0.48 + (cfg.extShadePct / 100) * 0.45),
        roughness: 0.88, side: THREE.DoubleSide,
      });
      const extGroup = new THREE.Group();
      extGroup.position.set(-halfW, extY - 0.02, 0);
      const curtain = new THREE.Mesh(new THREE.PlaneGeometry(W, L), shadeMat);
      curtain.rotation.x = -Math.PI / 2;
      curtain.position.x = W / 2; // pivot at left rail (-halfW) so scaling X unfolds smoothly left -> right!
      extGroup.add(curtain);
      extGroup.scale.x = 0.16; // neatly folded bundle visible even when retracted!
      this.ghRoot.add(extGroup);
      this.refs.extShadeCurtain = extGroup;
      this.refs.extShadeWidth = W;
    }

    // 13. Side-Wall Ventilation Panels (侧边通风窗 on both -X and +X walls with clear aluminum frame & push-out arms)
    if (cfg.sideVentSpec && cfg.sideVentSpec !== "none") {
      const svH = cfg.sideVentSpec === "large" ? 1.55 : 1.10;
      const svY = Math.min(H - 0.35, 2.85);
      const svLen = L - 1.0;
      const svFrameMat = new THREE.MeshStandardMaterial({ color: 0x334155, metalness: 0.78, roughness: 0.30 });
      const svArmMat = new THREE.MeshStandardMaterial({ color: 0x94a3b8, metalness: 0.85, roughness: 0.28 });
      const svPaneMat = new THREE.MeshPhysicalMaterial({
        color: 0x38bdf8, transparent: true, opacity: 0.42, roughness: 0.08, metalness: 0.08,
        clearcoat: 1.0, side: THREE.DoubleSide,
      });
      const nBays = Math.max(2, Math.round(svLen / 2.2));
      for (const side of [-1, 1]) {
        const pivot = new THREE.Group();
        pivot.position.set(side * (halfW + 0.05), svY, 0);
        const panel = new THREE.Mesh(new THREE.BoxGeometry(0.035, svH, svLen), svPaneMat);
        panel.position.y = -svH / 2;
        const barTop = new THREE.Mesh(new THREE.BoxGeometry(0.075, 0.065, svLen + 0.12), svFrameMat);
        const barBot = new THREE.Mesh(new THREE.BoxGeometry(0.075, 0.065, svLen + 0.12), svFrameMat);
        barBot.position.y = -svH;
        pivot.add(panel, barTop, barBot);
        // Vertical mullions + drive push arms so the side vent sash is unmistakable
        for (let bi = 0; bi <= nBays; bi++) {
          const vz = -svLen / 2 + (bi / nBays) * svLen;
          const mullion = new THREE.Mesh(new THREE.BoxGeometry(0.065, svH, 0.055), svFrameMat);
          mullion.position.set(0, -svH / 2, vz);
          pivot.add(mullion);
          if (bi > 0 && bi < nBays) {
            const arm = new THREE.Mesh(new THREE.BoxGeometry(0.42, 0.03, 0.03), svArmMat);
            arm.position.set(-side * 0.18, -svH * 0.75, vz);
            pivot.add(arm);
          }
        }
        pivot.rotation.z = side * 0.14; // slight visible crack when installed so user sees it immediately
        pivot.userData = { side };
        this.ghRoot.add(pivot);
        this.refs.sideVents.push(pivot);
      }
    }
  }

  setCropType(cropKey) {
    const next = cropKey || "dwarf_tomato";
    if (next === this.cropKey) return;
    this.cropKey = next;
    this.currentDensity = -1;
    this._rebuildDwarfTomatoPots(this.lastDensity || 24, next);
  }

  /**
   * Dynamically rebuild 3D crop layout on the rolling benches whenever crop species or density changes!
   * Supports 4 distinct botanical 3D models: dwarf_tomato, cherry_tomato, cucumber, lettuce.
   */
  _rebuildDwarfTomatoPots(densityPlantsM2, cropKeyOverride = null) {
    const cropKey = cropKeyOverride || this.cropKey || "dwarf_tomato";
    this.cropKey = cropKey;
    this.lastDensity = densityPlantsM2;
    const bucketStep = (cropKey === "cucumber" || cropKey === "cherry_tomato") ? 1 : 4;
    const bucket = Math.max(1, Math.round(densityPlantsM2 / bucketStep) * bucketStep);
    if (bucket === this.currentDensity && cropKey === this.currentCropKey) return;
    this.currentDensity = bucket;
    this.currentCropKey = cropKey;

    while (this.plantsGroup.children.length) this.plantsGroup.remove(this.plantsGroup.children[0]);
    this.refs.plants = [];

    const seededRand = (seed) => {
      let s = (seed >>> 0) || 1;
      return () => {
        s = (s * 1664525 + 1013904223) >>> 0;
        return s / 4294967296;
      };
    };

    const { benchXs, benchW, benchL, benchZ, benchY: baseBenchY } = this.layoutMeta;
    const benchY = baseBenchY + 0.025;

    // --- 1. HYDROPONIC BUTTERHEAD LETTUCE (Plump spherical ruffled head on white NFT gullies, zero clipping) ---
    if (cropKey === "lettuce") {
      const matGully = new THREE.MeshStandardMaterial({ color: 0xf1f5f9, roughness: 0.42, metalness: 0.08 });
      const matChannel = new THREE.MeshStandardMaterial({ color: 0xdbeafe, roughness: 0.25, metalness: 0.12 });
      const matPlug = new THREE.MeshStandardMaterial({ color: 0x3b2f26, roughness: 0.92 });
      const matCore = new THREE.MeshStandardMaterial({
        map: this.lettuceLeafTex, color: 0xdfefb8, roughness: 0.48, metalness: 0.02,
      });
      const matOuter = new THREE.MeshStandardMaterial({
        map: this.lettuceLeafTex, color: 0x9fd164, alphaTest: 0.28, roughness: 0.48, side: THREE.DoubleSide,
      });
      const matMid = new THREE.MeshStandardMaterial({
        map: this.lettuceLeafTex, color: 0xbce37e, alphaTest: 0.28, roughness: 0.44, side: THREE.DoubleSide,
      });
      const matInner = new THREE.MeshStandardMaterial({
        map: this.lettuceLeafTex, color: 0xe4f5a8, alphaTest: 0.28, roughness: 0.40, side: THREE.DoubleSide,
      });

      // Upward-cupped spoon-shaped butterhead lettuce leaf (base at y=0, curves UP and INWARD so it never clips the board)
      const makeCuppedLeaf = (w, h, cupOut, cupIn) => {
        const g = new THREE.PlaneGeometry(w, h, 5, 6);
        const pos = g.attributes.position;
        for (let i = 0; i < pos.count; i++) {
          const x = pos.getX(i);
          const y0 = pos.getY(i) + h * 0.5; // 0 at base -> h at tip
          const v = y0 / h;                 // 0..1 along leaf height
          const u = x / (w * 0.5);          // -1..1 across leaf width
          // Cup outward at belly, curl inward toward crown like a spherical butterhead leaf
          const z = Math.sin(v * Math.PI) * cupOut - Math.pow(v, 1.8) * cupIn - (u * u) * (w * 0.22) * Math.sin(v * Math.PI);
          // Subtle ruffled margin at upper rim
          const ruffle = v > 0.55 ? Math.sin(u * Math.PI * 3.0) * 0.006 * (v - 0.55) : 0.0;
          pos.setXYZ(i, x * (0.55 + 0.55 * Math.sin(v * Math.PI * 0.85)), y0, z + ruffle);
        }
        g.computeVertexNormals();
        return g;
      };
      const leafGeoOuter = makeCuppedLeaf(0.145, 0.145, 0.042, 0.012);
      const leafGeoMid = makeCuppedLeaf(0.125, 0.130, 0.036, 0.024);
      const leafGeoInner = makeCuppedLeaf(0.095, 0.105, 0.028, 0.032);

      // Solid ruffled inner lettuce heart core so head is always a plump closed sphere
      const coreGeo = new THREE.IcosahedronGeometry(0.056, 2);
      const cPos = coreGeo.attributes.position;
      for (let i = 0; i < cPos.count; i++) {
        const vx = cPos.getX(i), vy = cPos.getY(i), vz = cPos.getZ(i);
        const n = 1.0 + 0.10 * Math.sin(vx * 55 + vy * 40) * Math.cos(vz * 50);
        cPos.setXYZ(i, vx * 1.14 * n, vy * 0.88 * n, vz * 1.14 * n);
      }
      coreGeo.computeVertexNormals();
      const plugGeo = new THREE.CylinderGeometry(0.022, 0.018, 0.014, 8);

      const densityFactor = Math.sqrt(Math.max(12, Math.min(60, densityPlantsM2)) / 32.0);
      const cols = Math.max(3, Math.min(6, Math.round((benchW / 0.36) * densityFactor)));
      const rows = Math.max(6, Math.min(20, Math.round((benchL / 0.48) * densityFactor)));

      benchXs.forEach((bx, bIdx) => {
        // White hydroponic NFT gully deck + subtle water channels on bench
        const deck = new THREE.Mesh(new THREE.BoxGeometry(benchW - 0.08, 0.036, benchL - 0.08), matGully);
        deck.position.set(bx, benchY + 0.018, benchZ);
        deck.receiveShadow = true;
        this.plantsGroup.add(deck);

        for (let c = 0; c < cols; c++) {
          const pxBase = bx + ((c + 0.5) / cols - 0.5) * (benchW - 0.18);
          const gully = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.008, benchL - 0.14), matChannel);
          gully.position.set(pxBase, benchY + 0.038, benchZ);
          this.plantsGroup.add(gully);

          for (let r = 0; r < rows; r++) {
            const pzBase = benchZ + ((r + 0.5) / rows - 0.5) * (benchL - 0.22);
            const rng = seededRand(bIdx * 4099 + c * 7919 + r * 1013 + 7);
            const hVar = 0.88 + rng() * 0.24;
            const wVar = 0.88 + rng() * 0.24;
            const unit = new THREE.Group();
            unit.position.set(pxBase + (rng() - 0.5) * 0.014, benchY + 0.042, pzBase + (rng() - 0.5) * 0.014);

            const plug = new THREE.Mesh(plugGeo, matPlug);
            plug.position.y = 0.005;
            unit.add(plug);

            const plant = new THREE.Group();
            const baseRot = rng() * Math.PI * 2;
            const foliage = new THREE.Group();

            // Plump solid heart core
            const core = new THREE.Mesh(coreGeo, matCore);
            core.position.y = 0.062;
            core.rotation.y = baseRot;
            core.castShadow = true;
            foliage.add(core);

            // Outer wrapper whorl (8 broad cupped leaves hugging the lower sphere)
            for (let k = 0; k < 8; k++) {
              const a = baseRot + k * ((Math.PI * 2) / 8) + (rng() - 0.5) * 0.20;
              const lf = new THREE.Mesh(leafGeoOuter, matOuter);
              lf.rotation.order = "YXZ";
              lf.rotation.y = a;
              lf.rotation.x = 0.68 + rng() * 0.14;
              lf.position.set(Math.sin(a) * 0.032, 0.014, Math.cos(a) * 0.032);
              lf.scale.setScalar(0.92 + rng() * 0.18);
              lf.castShadow = true;
              foliage.add(lf);
            }
            // Middle cupped whorl (7 lush leaves wrapping the ball)
            for (let k = 0; k < 7; k++) {
              const a = baseRot + 0.28 + k * ((Math.PI * 2) / 7) + (rng() - 0.5) * 0.18;
              const lf = new THREE.Mesh(leafGeoMid, matMid);
              lf.rotation.order = "YXZ";
              lf.rotation.y = a;
              lf.rotation.x = 0.36 + rng() * 0.12;
              lf.position.set(Math.sin(a) * 0.022, 0.022, Math.cos(a) * 0.022);
              lf.scale.setScalar(0.92 + rng() * 0.16);
              foliage.add(lf);
            }
            // Inner upright butterhead crown (5 tender heart leaves)
            for (let k = 0; k < 5; k++) {
              const a = baseRot + 0.62 + k * ((Math.PI * 2) / 5);
              const lf = new THREE.Mesh(leafGeoInner, matInner);
              lf.rotation.order = "YXZ";
              lf.rotation.y = a;
              lf.rotation.x = 0.12 + rng() * 0.10;
              lf.position.set(Math.sin(a) * 0.012, 0.032, Math.cos(a) * 0.012);
              foliage.add(lf);
            }

            plant.add(foliage);
            unit.add(plant);
            this.plantsGroup.add(unit);
            this.refs.plants.push({ plant, foliage, flowers: null, fruits: null, stakes: null, hVar, wVar, cropKey });
          }
        }
      });
      return;
    }

    // --- 2. HIGH-WIRE CHERRY TOMATO & HIGH-WIRE CUCUMBER (Botanical leaf textures + rockwool slabs + trellis) ---
    if (cropKey === "cherry_tomato" || cropKey === "cucumber") {
      const isCuc = cropKey === "cucumber";
      const matSlab = new THREE.MeshStandardMaterial({ color: 0xf8fafc, roughness: 0.65 });
      const matCube = new THREE.MeshStandardMaterial({ color: 0x7c6f5b, roughness: 0.9 });
      const matTwine = new THREE.MeshBasicMaterial({ color: 0xe2e8f0, transparent: true, opacity: 0.75 });
      const matStem = new THREE.MeshStandardMaterial({ color: isCuc ? 0x3f8f29 : 0x367328, roughness: 0.72 });
      const leafTexUse = isCuc ? this.cucumberLeafTex : this.leafTex;
      const matLeafA = new THREE.MeshStandardMaterial({
        map: leafTexUse, alphaTest: 0.38, side: THREE.DoubleSide, roughness: 0.56, metalness: 0.02,
      });
      const matLeafB = new THREE.MeshStandardMaterial({
        map: leafTexUse, color: 0xdff5cc, alphaTest: 0.38, side: THREE.DoubleSide, roughness: 0.52, metalness: 0.02,
      });
      const matCalyx = new THREE.MeshStandardMaterial({ color: 0x265c20, roughness: 0.65, side: THREE.DoubleSide });
      this.refs.flowerMat = new THREE.MeshStandardMaterial({
        color: 0xfacc15, emissive: 0xca8a04, emissiveIntensity: 0.2, side: THREE.DoubleSide, roughness: 0.45,
      });
      const matCucFruit = new THREE.MeshPhysicalMaterial({
        color: 0x1a6822, roughness: 0.20, metalness: 0.02, clearcoat: 0.88, clearcoatRoughness: 0.14,
      });
      this.refs.fruitMats = [0, 1, 2, 3].map(() => new THREE.MeshPhysicalMaterial({
        color: 0x4ca638, roughness: 0.18, metalness: 0.02, clearcoat: 0.9, clearcoatRoughness: 0.12,
      }));

      const wireTopY = Math.min(this.geomConfig.gutterHeightM - 0.75, 3.25);
      const vineMaxH = Math.max(1.5, wireTopY - benchY - 0.12);
      const twineGeo = new THREE.CylinderGeometry(0.003, 0.003, vineMaxH, 5);
      const cubeGeo = new THREE.BoxGeometry(0.11, 0.075, 0.11);
      const stemGeo = new THREE.CylinderGeometry(0.007, 0.011, vineMaxH, 6);
      stemGeo.translate(0, vineMaxH / 2, 0);
      const leafGeo = isCuc ? createArchedLeafGeo(0.36, 0.38) : createArchedLeafGeo(0.34, 0.38);
      const flowerGeo = createStarFlowerGeo(0.026, 0.009);
      const calyxGeo = createStarFlowerGeo(0.013, 0.004);
      const tomGeo = new THREE.SphereGeometry(0.023, 9, 8);
      const cucGeo = new THREE.CylinderGeometry(0.023, 0.017, 0.28, 9);

      const cols = 2;
      const rows = Math.max(4, Math.min(12, Math.round((benchL / (isCuc ? 0.95 : 0.72)) * Math.sqrt(Math.max(1, densityPlantsM2) / (isCuc ? 2.0 : 4.5)))));

      benchXs.forEach((bx, bIdx) => {
        for (let c = 0; c < cols; c++) {
          const pxBase = bx + (c === 0 ? -benchW * 0.26 : benchW * 0.26);
          // White Grodan rockwool slab row along bench
          const slab = new THREE.Mesh(new THREE.BoxGeometry(0.24, 0.08, benchL - 0.24), matSlab);
          slab.position.set(pxBase, benchY + 0.04, benchZ);
          slab.receiveShadow = true;
          this.plantsGroup.add(slab);

          for (let r = 0; r < rows; r++) {
            const pzBase = benchZ + ((r + 0.5) / rows - 0.5) * (benchL - 0.36);
            const rng = seededRand(bIdx * 5113 + c * 9203 + r * 2081 + 19);
            const hVar = 0.88 + rng() * 0.24;
            const wVar = 0.88 + rng() * 0.24;
            const ripenessShift = Math.floor(rng() * 4);
            const unit = new THREE.Group();
            unit.position.set(pxBase, benchY + 0.08, pzBase);

            // Rockwool starter cube + overhead support twine
            const cube = new THREE.Mesh(cubeGeo, matCube);
            cube.position.y = 0.036;
            const twine = new THREE.Mesh(twineGeo, matTwine);
            twine.position.y = vineMaxH / 2;
            unit.add(cube, twine);

            const plant = new THREE.Group();
            plant.position.y = 0.06;
            plant.add(new THREE.Mesh(stemGeo, matStem));

            const foliage = new THREE.Group();
            const nNodes = isCuc ? 10 : 11;
            const baseRot = rng() * Math.PI * 2;
            for (let k = 0; k < nNodes; k++) {
              const frac = 0.14 + (k / nNodes) * 0.82;
              const ang = baseRot + k * 2.399; // golden angle phyllotaxis
              const lf = new THREE.Mesh(leafGeo, k % 3 === 0 ? matLeafB : matLeafA);
              lf.rotation.order = "YXZ";
              lf.rotation.y = ang;
              lf.rotation.x = 0.72 + (rng() - 0.5) * 0.22;
              lf.position.y = frac * vineMaxH;
              lf.scale.setScalar((0.86 + rng() * 0.28) * (1.0 - 0.22 * frac));
              lf.castShadow = true;
              foliage.add(lf);
            }
            plant.add(foliage);

            const flowers = new THREE.Group();
            for (let f = 0; f < 3; f++) {
              const a = baseRot + f * 2.1;
              const fl = new THREE.Mesh(flowerGeo, this.refs.flowerMat);
              fl.position.set(Math.cos(a) * 0.085, (0.55 + f * 0.13) * vineMaxH, Math.sin(a) * 0.085);
              fl.rotation.x = 0.45;
              flowers.add(fl);
            }
            plant.add(flowers);

            const fruits = new THREE.Group();
            if (isCuc) {
              const nCuc = 3 + Math.floor(rng() * 3);
              for (let f = 0; f < nCuc; f++) {
                const a = baseRot + f * 2.0 + 0.4;
                const sc = 0.85 + rng() * 0.30;
                const cuc = new THREE.Mesh(cucGeo, matCucFruit);
                const cy = (0.22 + f * 0.15) * vineMaxH;
                cuc.position.set(Math.cos(a) * 0.08, cy, Math.sin(a) * 0.08);
                cuc.rotation.z = (rng() - 0.5) * 0.16;
                cuc.scale.setScalar(sc);
                const tip = new THREE.Mesh(flowerGeo, this.refs.flowerMat);
                tip.position.set(Math.cos(a) * 0.08, cy - 0.145 * sc, Math.sin(a) * 0.08);
                tip.scale.setScalar(0.55);
                fruits.add(cuc, tip);
              }
            } else {
              // Hanging cherry tomato trusses with green star calyxes along vertical stem
              for (let tr = 0; tr < 4; tr++) {
                const ta = baseRot + tr * 1.65;
                const ty = (0.18 + tr * 0.17) * vineMaxH;
                for (let b = 0; b < 4; b++) {
                  const ba = ta + (b - 1.5) * 0.45;
                  const tx = Math.cos(ba) * 0.088;
                  const tz = Math.sin(ba) * 0.088;
                  const by = ty - b * 0.032;
                  const tom = new THREE.Mesh(tomGeo, this.refs.fruitMats[(tr + b + ripenessShift) % 4]);
                  tom.position.set(tx, by, tz);
                  tom.scale.set(1.0, 0.92, 1.0);
                  const cal = new THREE.Mesh(calyxGeo, matCalyx);
                  cal.position.set(tx, by + 0.021, tz);
                  fruits.add(tom, cal);
                }
              }
            }
            plant.add(fruits);

            unit.add(plant);
            this.plantsGroup.add(unit);
            this.refs.plants.push({ plant, foliage, flowers, fruits, stakes: null, hVar, wVar, cropKey });
          }
        }
      });
      return;
    }

    // --- 3. DEFAULT: POTTED DWARF TOMATO F1 1284 (AGC #4) ---

    // Authentic Vreugdenhil F1 1284 materials
    const matPot = new THREE.MeshStandardMaterial({ color: 0x6f6258, roughness: 0.64, metalness: 0.04 });
    const matSoil = new THREE.MeshStandardMaterial({ map: this.soilTex, roughness: 0.96 });
    const matStake = new THREE.MeshStandardMaterial({ color: 0xd9be8a, roughness: 0.84 });
    const matTieRing = new THREE.MeshStandardMaterial({ color: 0x475569, roughness: 0.58, metalness: 0.2 });
    const matStem = new THREE.MeshStandardMaterial({ color: 0x3b7a2c, roughness: 0.72 });
    const matLeafMature = new THREE.MeshStandardMaterial({
      map: this.leafTex, alphaTest: 0.42, side: THREE.DoubleSide, roughness: 0.58, metalness: 0.02,
    });
    const matLeafDeep = new THREE.MeshStandardMaterial({
      map: this.leafTex, color: 0xc8ddb8, alphaTest: 0.42, side: THREE.DoubleSide, roughness: 0.62, metalness: 0.02,
    });
    const matLeafYoung = new THREE.MeshStandardMaterial({
      map: this.leafTex, color: 0xdff5cc, alphaTest: 0.42, side: THREE.DoubleSide, roughness: 0.52, metalness: 0.02,
    });
    const matCalyx = new THREE.MeshStandardMaterial({ color: 0x265c20, roughness: 0.65, side: THREE.DoubleSide });
    this.refs.flowerMat = new THREE.MeshStandardMaterial({
      color: 0xfacc15, emissive: 0xca8a04, emissiveIntensity: 0.22, side: THREE.DoubleSide, roughness: 0.45,
    });
    // 4 staggered ripeness cohorts per plant (physical clearcoat glossy cherry tomatoes)
    this.refs.fruitMats = [0, 1, 2, 3].map(() => new THREE.MeshPhysicalMaterial({
      color: 0x4ca638, roughness: 0.18, metalness: 0.02, clearcoat: 0.9, clearcoatRoughness: 0.12,
    }));

    const potGeo = createGrowerPotGeo();
    const soilGeo = new THREE.CircleGeometry(0.095, 14);
    soilGeo.rotateX(-Math.PI / 2);
    const stakeGeo = new THREE.CylinderGeometry(0.0040, 0.0052, 0.36, 6);
    const ringGeo = new THREE.TorusGeometry(0.098, 0.0036, 5, 16);
    ringGeo.rotateX(Math.PI / 2);
    const stemGeo = new THREE.CylinderGeometry(0.0045, 0.0085, 0.27, 7);
    stemGeo.translate(0, 0.135, 0);
    const leafGeoLower = createArchedLeafGeo(0.32, 0.35);
    const leafGeoMid = createArchedLeafGeo(0.28, 0.31);
    const leafGeoTop = createArchedLeafGeo(0.21, 0.24);
    const flowerGeo = createStarFlowerGeo(0.025, 0.008);
    const fruitGeo = new THREE.SphereGeometry(0.024, 9, 8);
    const calyxGeo = createStarFlowerGeo(0.014, 0.005);

    // Map official AGC density (20 / 30 / 42 / 56 pots/m2) proportionally onto current parametric benches
    const densityFactor = Math.sqrt(Math.max(10, Math.min(60, densityPlantsM2)) / 36.0);
    const cols = Math.max(2, Math.min(5, Math.round((benchW / 0.52) * densityFactor)));
    const rows = Math.max(4, Math.min(18, Math.round((benchL / 0.72) * densityFactor)));

    benchXs.forEach((bx, bIdx) => {
      for (let c = 0; c < cols; c++) {
        const pxBase = bx + ((c + 0.5) / cols - 0.5) * (benchW - 0.22);
        for (let r = 0; r < rows; r++) {
          const pzBase = benchZ + ((r + 0.5) / rows - 0.5) * (benchL - 0.28);
          const rng = seededRand(bIdx * 7919 + c * 104729 + r * 3571 + 42);
          const jitterX = (rng() - 0.5) * 0.028;
          const jitterZ = (rng() - 0.5) * 0.028;
          const hVar = 0.85 + rng() * 0.31; // 0.85 .. 1.16 natural height vigor
          const wVar = 0.87 + rng() * 0.28; // 0.87 .. 1.15 canopy spread
          const leanX = (rng() - 0.5) * 0.11;
          const leanZ = (rng() - 0.5) * 0.11;
          const ripenessShift = Math.floor(rng() * 4);
          const lowerLeafMat = rng() < 0.42 ? matLeafDeep : matLeafMature;

          const unit = new THREE.Group();
          unit.position.set(pxBase + jitterX, benchY, pzBase + jitterZ);
          const baseRot = rng() * Math.PI * 2;

          // 1. Pöppelmann 14cm taupe grower pot + peat/perlite substrate
          const pot = new THREE.Mesh(potGeo, matPot);
          pot.castShadow = true;
          pot.receiveShadow = true;
          const soil = new THREE.Mesh(soilGeo, matSoil);
          soil.position.y = 0.136;
          soil.rotation.y = rng() * Math.PI * 2;
          unit.add(pot, soil);

          // 2. 3-Stick Bamboo Support Cage + Top Support Ring (hand-inserted subtle splay jitter)
          const stakes = new THREE.Group();
          const stakeHScale = 0.94 + rng() * 0.12;
          for (let s = 0; s < 3; s++) {
            const sa = baseRot + s * ((Math.PI * 2) / 3) + (rng() - 0.5) * 0.22;
            const splay = 0.095 + rng() * 0.038;
            const stk = new THREE.Mesh(stakeGeo, matStake);
            stk.scale.y = stakeHScale;
            stk.position.set(Math.cos(sa) * 0.078, 0.30 * stakeHScale, Math.sin(sa) * 0.078);
            stk.rotation.z = -Math.cos(sa) * splay;
            stk.rotation.x = Math.sin(sa) * splay;
            stakes.add(stk);
          }
          const tieRing = new THREE.Mesh(ringGeo, matTieRing);
          tieRing.position.y = 0.33 + rng() * 0.03;
          stakes.add(tieRing);
          unit.add(stakes);

          // 3. Dwarf Tomato F1 1284 Bushy Plant rooted in substrate (y = 0.136) with organic lean
          const plant = new THREE.Group();
          plant.position.y = 0.136;
          plant.rotation.set(leanX, 0, leanZ);
          const stem = new THREE.Mesh(stemGeo, matStem);
          plant.add(stem);

          // 3-tier phyllotactic spiral of arched compound tomato leaves with per-leaf angle & scale jitter
          const foliage = new THREE.Group();
          const nLower = rng() < 0.25 ? 3 : (rng() > 0.78 ? 5 : 4);
          for (let k = 0; k < nLower; k++) {
            const ang = baseRot + k * ((Math.PI * 2) / nLower) + (rng() - 0.5) * 0.38;
            const card = new THREE.Mesh(leafGeoLower, lowerLeafMat);
            card.rotation.order = "YXZ";
            card.rotation.y = ang;
            card.rotation.x = 0.70 + rng() * 0.26;
            card.position.y = 0.048 + rng() * 0.042;
            card.scale.setScalar(0.86 + rng() * 0.28);
            card.castShadow = true;
            foliage.add(card);
          }
          const nMid = rng() < 0.22 ? 3 : 4;
          for (let k = 0; k < nMid; k++) {
            const ang = baseRot + Math.PI / 4 + k * ((Math.PI * 2) / nMid) + (rng() - 0.5) * 0.40;
            const card = new THREE.Mesh(leafGeoMid, rng() < 0.30 ? matLeafDeep : matLeafMature);
            card.rotation.order = "YXZ";
            card.rotation.y = ang;
            card.rotation.x = 0.42 + rng() * 0.24;
            card.position.y = 0.125 + rng() * 0.045;
            card.scale.setScalar(0.85 + rng() * 0.28);
            card.castShadow = true;
            foliage.add(card);
          }
          const nTop = rng() < 0.35 ? 3 : 2;
          for (let k = 0; k < nTop; k++) {
            const ang = baseRot + 0.65 + k * ((Math.PI * 2) / nTop) + (rng() - 0.5) * 0.45;
            const card = new THREE.Mesh(leafGeoTop, matLeafYoung);
            card.rotation.order = "YXZ";
            card.rotation.y = ang;
            card.rotation.x = 0.18 + rng() * 0.20;
            card.position.y = 0.205 + rng() * 0.038;
            card.scale.setScalar(0.84 + rng() * 0.30);
            foliage.add(card);
          }
          plant.add(foliage);

          // 4. 5-Petal Yellow Star Blossoms (varied 2..5 per plant)
          const flowers = new THREE.Group();
          const nFlowers = 2 + Math.floor(rng() * 4);
          for (let f = 0; f < nFlowers; f++) {
            const fl = new THREE.Mesh(flowerGeo, this.refs.flowerMat);
            const a = baseRot + f * ((Math.PI * 2) / nFlowers) + (rng() - 0.5) * 0.6;
            const rad = 0.088 + rng() * 0.036;
            fl.position.set(Math.cos(a) * rad, 0.20 + rng() * 0.08, Math.sin(a) * rad);
            fl.rotation.x = 0.25 + rng() * 0.35;
            fl.rotation.y = a;
            flowers.add(fl);
          }
          plant.add(flowers);

          // 5. Multi-stage Glossy Cherry Tomato Trusses (7..12 berries with individual size & ripeness shift)
          const fruits = new THREE.Group();
          const nTrusses = rng() < 0.22 ? 2 : (rng() > 0.78 ? 4 : 3);
          for (let tr = 0; tr < nTrusses; tr++) {
            const ta = baseRot + tr * ((Math.PI * 2) / nTrusses) + (rng() - 0.5) * 0.55;
            const radTr = 0.102 + rng() * 0.032;
            const cx = Math.cos(ta) * radTr;
            const cz = Math.sin(ta) * radTr;
            const cy = 0.135 + rng() * 0.085;
            const berriesInTruss = 2 + Math.floor(rng() * 3); // 2..4 berries
            for (let b = 0; b < berriesInTruss; b++) {
              const ba = ta + (b - 1) * 0.65 + (rng() - 0.5) * 0.35;
              const rad = 0.022 + rng() * 0.020;
              const bxOff = cx + Math.cos(ba) * rad;
              const bzOff = cz + Math.sin(ba) * rad;
              const byOff = cy + ((b % 3) - 1) * 0.026 + (rng() - 0.5) * 0.014;
              const cohortIdx = (tr + b + ripenessShift) % 4;
              const berryScale = 0.80 + rng() * 0.38;
              const tom = new THREE.Mesh(fruitGeo, this.refs.fruitMats[cohortIdx]);
              tom.position.set(bxOff, byOff, bzOff);
              tom.scale.set(berryScale, berryScale * 0.92, berryScale);
              const cal = new THREE.Mesh(calyxGeo, matCalyx);
              cal.position.set(bxOff, byOff + 0.022 * berryScale, bzOff);
              cal.rotation.y = ba;
              cal.scale.setScalar(berryScale);
              fruits.add(tom, cal);
            }
          }
          plant.add(fruits);

          unit.add(plant);
          this.plantsGroup.add(unit);
          this.refs.plants.push({ plant, foliage, flowers, fruits, stakes, hVar, wVar });
        }
      }
    });
  }

  _buildPleatedScreen(kind, yPos, spanW, lenL, colorHex, opacity, metalness) {
    const wireMat = new THREE.MeshBasicMaterial({ color: 0x94a3b8, transparent: true, opacity: 0.45 });
    for (const frac of [-0.42, -0.14, 0.14, 0.42]) {
      const wire = new THREE.Mesh(new THREE.BoxGeometry(spanW, 0.012, 0.012), wireMat);
      wire.position.set(0, yPos + 0.02, frac * lenL);
      this.ghRoot.add(wire);
    }
    const pivot = new THREE.Group();
    pivot.position.set(-spanW / 2, yPos, 0);
    const nPleats = 16;
    const pleatW = spanW / nPleats;
    const mat = new THREE.MeshStandardMaterial({
      color: colorHex, transparent: opacity < 0.98, opacity, roughness: 0.55, metalness, side: THREE.DoubleSide,
    });
    for (let i = 0; i < nPleats; i++) {
      const strip = new THREE.Mesh(new THREE.PlaneGeometry(pleatW * 1.04, lenL), mat);
      strip.rotation.x = -Math.PI / 2;
      strip.rotation.y = (i % 2 === 0 ? 0.14 : -0.14);
      strip.position.set((i + 0.5) * pleatW, (i % 2 === 0 ? 0.025 : -0.025), 0);
      pivot.add(strip);
    }
    this.ghRoot.add(pivot);

    const bar = new THREE.Mesh(
      new THREE.BoxGeometry(0.08, 0.06, lenL + 0.1),
      new THREE.MeshStandardMaterial({ color: 0xcbd5e1, metalness: 0.8, roughness: 0.25 })
    );
    bar.position.set(-spanW / 2, yPos, 0);
    this.ghRoot.add(bar);

    if (kind === "energy") {
      this.refs.energyScreenGroup = pivot;
      this.refs.energyDriveBar = bar;
      this.refs.energySpanW = spanW;
      this.refs.energyScreenMat = mat;
    } else {
      this.refs.blackoutScreenGroup = pivot;
      this.refs.blackoutDriveBar = bar;
      this.refs.blackoutSpanW = spanW;
      this.refs.blackoutScreenMat = mat;
    }
  }

  _initWeatherParticles() {
    // Falling 3D Rain Streaks outside the greenhouse (indoor airflow snow-like particles removed)
    const RN = 650;
    const rPos = new Float32Array(RN * 3);
    for (let i = 0; i < RN; i++) {
      rPos[i * 3] = (Math.random() - 0.5) * 34;
      rPos[i * 3 + 1] = Math.random() * 22;
      rPos[i * 3 + 2] = (Math.random() - 0.5) * 36;
    }
    this.rainGeo = new THREE.BufferGeometry();
    this.rainGeo.setAttribute("position", new THREE.BufferAttribute(rPos, 3));
    this.rainMat = new THREE.PointsMaterial({ color: 0xcbe8ff, size: 0.14, transparent: true, opacity: 0.0, depthWrite: false });
    this.rainPoints = new THREE.Points(this.rainGeo, this.rainMat);
    this.rainPoints.visible = false;
    this.scene.add(this.rainPoints);

    // Falling 3D Snowflakes outside the greenhouse
    const SN = 520;
    const sPos = new Float32Array(SN * 3);
    for (let i = 0; i < SN; i++) {
      sPos[i * 3] = (Math.random() - 0.5) * 42;
      sPos[i * 3 + 1] = Math.random() * 22;
      sPos[i * 3 + 2] = (Math.random() - 0.5) * 42;
    }
    this.snowGeo = new THREE.BufferGeometry();
    this.snowGeo.setAttribute("position", new THREE.BufferAttribute(sPos, 3));
    this.snowMat = new THREE.PointsMaterial({ color: 0xffffff, size: 0.22, transparent: true, opacity: 0.0, depthWrite: false });
    this.snowPoints = new THREE.Points(this.snowGeo, this.snowMat);
    this.snowPoints.visible = false;
    this.scene.add(this.snowPoints);
  }

  loadBlenderGLB(file, onLoaded) {
    const loader = new GLTFLoader();
    const url = URL.createObjectURL(file);
    loader.load(url, (gltf) => {
      while (this.ghRoot.children.length) this.ghRoot.remove(this.ghRoot.children[0]);
      this.refs.leeVents = []; this.refs.windVents = [];
      this.refs.leeArms = []; this.refs.windArms = [];
      this.refs.plants = [];
      const root = gltf.scene;
      root.traverse((obj) => {
        if (obj.name.startsWith("RoofVent_Lee_Pivot")) this.refs.leeVents.push(obj);
        if (obj.name.startsWith("RoofVent_Wind_Pivot")) this.refs.windVents.push(obj);
        if (obj.isMesh && obj.name.startsWith("HeatingPipe") && obj.material) this.refs.pipeMat = obj.material;
        if (obj.isMesh && obj.name.startsWith("LEDBar") && obj.material) this.refs.ledStripMat = obj.material;
      });
      this.ghRoot.add(root);
      URL.revokeObjectURL(url);
      if (onLoaded) onLoaded(file.name);
    });
  }

  setCameraPreset(name) {
    const { widthM: W, lengthM: L, gutterHeightM: H } = this.geomConfig;
    const { benchXs, benchZ, benchY } = this.layoutMeta;
    const midX = benchXs[Math.floor(benchXs.length / 2)] || 0;
    const spanScale = Math.max(W, L);
    const presets = {
      iso: { pos: [W * 1.26, H * 1.68, L * 1.38], target: [0, H * 0.34, 0] },
      aisle: { pos: [midX, 1.85, L * 0.46], target: [midX, 1.15, benchZ - 1.5] },
      plant: { pos: [midX - 0.95, benchY + 0.68, benchZ + 1.15], target: [midX, benchY + 0.25, benchZ + 0.15] },
      roof: { pos: [W * 0.85, H + 3.4, L * 0.85], target: [0, H + 0.35, 0] },
      screen: { pos: [W * 0.36, H - 0.85, L * 0.44], target: [-W * 0.08, H - 0.25, -L * 0.08] },
    };
    const p = presets[name] || presets.iso;
    this.camera.position.set(...p.pos);
    this.controls.target.set(...p.target);
    this.controls.maxDistance = Math.max(46, spanScale * 3.2);
    this.controls.update();
  }

  resize() {
    const wrap = this.canvas.parentElement;
    if (!wrap) return;
    const w = Math.max(1, wrap.clientWidth);
    const h = Math.max(1, wrap.clientHeight);
    this.renderer.setSize(w, h, false);
    this.camera.aspect = w / h;
    this.camera.updateProjectionMatrix();

    if (this.post) {
      const dpr = this.renderer.getPixelRatio();
      const rtW = Math.max(2, Math.floor(w * dpr));
      const rtH = Math.max(2, Math.floor(h * dpr));
      const bloomW = Math.max(2, Math.floor(rtW / 2));
      const bloomH = Math.max(2, Math.floor(rtH / 2));
      if (this.post.rtScene) this.post.rtScene.dispose();
      if (this.post.rtBloomA) this.post.rtBloomA.dispose();
      if (this.post.rtBloomB) this.post.rtBloomB.dispose();
      this.post.rtScene = new THREE.WebGLRenderTarget(rtW, rtH, {
        type: THREE.HalfFloatType,
        minFilter: THREE.LinearFilter,
        magFilter: THREE.LinearFilter,
        samples: 4,
      });
      this.post.rtBloomA = new THREE.WebGLRenderTarget(bloomW, bloomH, {
        type: THREE.HalfFloatType,
        minFilter: THREE.LinearFilter,
        magFilter: THREE.LinearFilter,
      });
      this.post.rtBloomB = new THREE.WebGLRenderTarget(bloomW, bloomH, {
        type: THREE.HalfFloatType,
        minFilter: THREE.LinearFilter,
        magFilter: THREE.LinearFilter,
      });
      this.post.bloomW = bloomW;
      this.post.bloomH = bloomH;
    }
  }

  updateAndRender(simState, weather, dtFrame, nowMs) {
    // 0. Dynamic crop species & planting density re-spacing on rolling benches
    const activeCrop = simState.cropKey || this.cropKey || "dwarf_tomato";
    if (simState.densityPlantsM2 || activeCrop !== this.currentCropKey) {
      this._rebuildDwarfTomatoPots(simState.densityPlantsM2 || this.lastDensity || 24, activeCrop);
    }

    // 1. Hinged roof vents + rack-and-pinion arms
    const leeRad = (simState.ventLee / 100.0) * 0.72;
    const windRad = (simState.ventWind / 100.0) * 0.72;
    for (const v of this.refs.leeVents) v.rotation.z += (-leeRad - v.rotation.z) * 0.16;
    for (const v of this.refs.windVents) v.rotation.z += (windRad - v.rotation.z) * 0.16;
    for (const a of this.refs.leeArms) a.scale.y += (0.55 + (simState.ventLee / 100.0) * 0.95 - a.scale.y) * 0.16;
    for (const a of this.refs.windArms) a.scale.y += (0.55 + (simState.ventWind / 100.0) * 0.95 - a.scale.y) * 0.16;

    // 2. Dual-layer pleated screens
    if (this.refs.energyScreenGroup) {
      const frac = Math.max(0.002, simState.es / 100.0);
      this.refs.energyScreenGroup.scale.x += (frac - this.refs.energyScreenGroup.scale.x) * 0.15;
      this.refs.energyScreenGroup.visible = this.refs.energyScreenGroup.scale.x > 0.01;
      this.refs.energyDriveBar.position.x = -this.refs.energySpanW / 2 + this.refs.energyScreenGroup.scale.x * this.refs.energySpanW;
    }
    if (this.refs.blackoutScreenGroup) {
      const frac = Math.max(0.002, simState.bs / 100.0);
      this.refs.blackoutScreenGroup.scale.x += (frac - this.refs.blackoutScreenGroup.scale.x) * 0.15;
      this.refs.blackoutScreenGroup.visible = this.refs.blackoutScreenGroup.scale.x > 0.01;
      this.refs.blackoutDriveBar.position.x = -this.refs.blackoutSpanW / 2 + this.refs.blackoutScreenGroup.scale.x * this.refs.blackoutSpanW;
    }

    // 3. Heating pipes, LED grow lights, inter-lighting, forced-vent fans & roof condensation sheen
    if (this.refs.pipeMat && "emissiveIntensity" in this.refs.pipeMat) this.refs.pipeMat.emissiveIntensity = simState.hReq * 2.8;
    const ledFrac = simState.led / 100.0;
    if (this.refs.ledStripMat && "emissiveIntensity" in this.refs.ledStripMat) this.refs.ledStripMat.emissiveIntensity = ledFrac * 4.2;
    if (this.refs.ledBeamMat) this.refs.ledBeamMat.opacity = ledFrac * 0.22;
    for (const pl of this.refs.ledLights) pl.intensity = ledFrac * 24.0;
    if (this.refs.interLightMat) {
      const ilOn = Boolean(simState.fluxes?.interLightActive);
      this.refs.interLightMat.emissiveIntensity = ilOn ? 3.2 : 0.0;
    }
    if (this.refs.fanBlades && this.refs.fanBlades.length > 0) {
      const fv = (this.geomConfig.forcedVentM3M2H || 0) + (simState.fluxes?.padFanActive ? 18 : 0);
      const spinSpeed = fv > 0.1 ? (3.0 + fv * 0.45) * (dtFrame || 0.016) : 0.0;
      for (const rotor of this.refs.fanBlades) rotor.rotation.z -= spinSpeed;
      const tSec = (nowMs || 0) * 0.001;
      for (const stLine of this.refs.fanFlowLines || []) {
        stLine.visible = fv > 0.1;
        if (stLine.visible) {
          const u = ((tSec * (0.45 + fv * 0.04) + stLine.userData.phase) % 1.0);
          stLine.position.z = stLine.userData.baseZ + u * stLine.userData.travel;
        }
      }
    }
    if (this.refs.hafRotors && this.refs.hafRotors.length > 0) {
      const hafSpeed = (this.geomConfig.hafFanSpec === "high" ? 11.0 : 7.0) * (dtFrame || 0.016);
      for (const hr of this.refs.hafRotors) hr.rotation.z += hafSpeed;
    }
    if (this.refs.padMat) {
      const wetCol = simState.fluxes?.padFanActive ? 0x5c3a1e : 0x8b5a2b;
      this.refs.padMat.color.lerp(new THREE.Color(wetCol), 0.12);
    }
    if (this.refs.dehumLedMat) {
      this.refs.dehumLedMat.emissiveIntensity = simState.fluxes?.dehumActive ? 3.5 : 0.15;
    }
    if (this.refs.extShadeCurtain) {
      // 0.16 = neatly folded bundle parked on left rail; 1.0 = fully deployed over roof
      const targetScale = (simState.fluxes?.extShadeNow || 0) > 0 ? 1.0 : 0.16;
      this.refs.extShadeCurtain.scale.x += (targetScale - this.refs.extShadeCurtain.scale.x) * 0.12;
      this.refs.extShadeCurtain.visible = true;
    }
    if (this.refs.sideVents && this.refs.sideVents.length > 0) {
      const svRad = 0.10 + ((simState.fluxes?.sideVentPct || 0) / 100.0) * 0.58;
      for (const sv of this.refs.sideVents) {
        const targetZ = sv.userData.side * svRad;
        sv.rotation.z += (targetZ - sv.rotation.z) * 0.14;
      }
    }
    if (this.refs.roofGlassMat && this.refs.baseRoofRoughness != null) {
      const wetBoost = simState.fluxes?.roofWet ? 0.14 : 0.0;
      const targetR = Math.min(0.92, this.refs.baseRoofRoughness + wetBoost);
      this.refs.roofGlassMat.roughness += (targetR - this.refs.roofGlassMat.roughness) * 0.08;
    }

    // 4. Multi-Crop Growth, Trellis/Stakes & Ripening Visual
    const p = simState.growthProgress;
    const scaleH = activeCrop === "lettuce"
      ? (0.28 + 0.92 * Math.pow(p, 0.75))
      : (activeCrop === "cherry_tomato" || activeCrop === "cucumber")
      ? (0.12 + 0.92 * Math.pow(p, 0.78))
      : (0.24 + 0.96 * p);
    const scaleW = activeCrop === "lettuce"
      ? (0.24 + 1.05 * Math.pow(p, 0.72))
      : (activeCrop === "cherry_tomato" || activeCrop === "cucumber")
      ? (0.45 + 0.65 * Math.pow(p, 0.65))
      : (0.28 + 0.92 * Math.pow(p, 0.72));
    const hasFruitsOnPlant = (simState.onPlantFruitKgM2 ?? 0) > 0.02;
    const isClearedOnce = simState.stage === "已清园采收";
    const fruitScale = hasFruitsOnPlant ? Math.min(1.18, Math.max(0.35, (simState.onPlantFruitKgM2 / 1.6))) : 0.0;
    if (this.refs.fruitMats && this.refs.fruitMats.length === 4) {
      // Staggered ripening across 4 berry cohorts (green -> amber -> orange-red -> deep crimson)
      const cGreen = new THREE.Color(0x52a832);
      const cAmber = new THREE.Color(0xf09c1a);
      const cRed = new THREE.Color(0xc91e1e);
      const offsets = [0.38, 0.48, 0.58, 0.68];
      for (let i = 0; i < 4; i++) {
        const ripe = Math.max(0, Math.min(1, (p - offsets[i]) / 0.28));
        if (ripe < 0.45) {
          this.refs.fruitMats[i].color.copy(cGreen).lerp(cAmber, ripe / 0.45);
        } else {
          this.refs.fruitMats[i].color.copy(cAmber).lerp(cRed, (ripe - 0.45) / 0.55);
        }
      }
    }
    const showStakes = p > 0.18;
    for (const pl of this.refs.plants) {
      const wv = pl.wVar ?? 1.0;
      const hv = pl.hVar ?? 1.0;
      pl.plant.visible = !(activeCrop === "lettuce" && isClearedOnce);
      pl.plant.scale.set(scaleW * wv, scaleH * hv, scaleW * wv);
      if (pl.stakes) pl.stakes.visible = showStakes;
      if (pl.flowers) pl.flowers.visible = p > 0.20 && (activeCrop === "dwarf_tomato" ? p < 0.78 : true);
      if (pl.fruits) {
        pl.fruits.visible = p > 0.28 && hasFruitsOnPlant;
        if (pl.fruits.visible) pl.fruits.scale.setScalar(fruitScale);
      }
    }

    // 5. True Astronomical Sun, Volumetric Clouds & Rain
    const sun = weather.sun;
    const elev = sun.elevation, az = sun.azimuth;
    const dist = 42.0;
    const sx = dist * Math.cos(elev) * Math.sin(az);
    const sy = dist * Math.sin(elev);
    const sz = dist * Math.cos(elev) * Math.cos(az);
    this.sunLight.position.set(sx, Math.max(1.5, sy), sz);
    this.sunGroup.position.set(sx, sy, sz);
    this.sunGroup.visible = elev > -0.04 && (weather.cloud || 0) < 0.78;

    const sunUp = Math.max(0, Math.min(1, (elev + 0.05) / 0.45));
    const cloud = weather.cloud || 0.3;
    const rain = weather.rainIntensity || 0.0;
    const snow = weather.snowIntensity || 0.0;
    const fogBoost = weather.fogDensity || 0.0;
    const nightCol = new THREE.Color(0x0c1626);
    const dawnCol = new THREE.Color(0xe69f6b);
    const dayClear = new THREE.Color(0x7ac0eb);
    const dayOvercast = new THREE.Color(0x7b8d9c);
    const dayRain = new THREE.Color(0x536270);
    const daySnow = new THREE.Color(0xcbd7e2);
    const dayCol = snow > 0.1
      ? dayOvercast.clone().lerp(daySnow, snow)
      : rain > 0.1
      ? dayOvercast.clone().lerp(dayRain, rain)
      : dayClear.clone().lerp(dayOvercast, Math.min(1, cloud * 1.15));

    const skyTarget = sunUp < 0.25
      ? nightCol.clone().lerp(dawnCol, sunUp / 0.25)
      : dawnCol.clone().lerp(dayCol, (sunUp - 0.25) / 0.75);
    this.scene.background.lerp(skyTarget, 0.08);
    this.scene.fog.color.copy(this.scene.background);
    this.scene.fog.density = fogBoost > 0 ? fogBoost : (snow > 0.1 ? 0.0085 : 0.0026);

    this.sunLight.intensity = 0.16 + Math.min(1.0, weather.rad / 650.0) * 2.75;
    this.hemiLight.intensity = 0.22 + sunUp * 0.50;
    this.starMat.opacity = Math.max(0, (0.15 - sunUp) * 5.0 * (1.0 - cloud));
    if (this.starPoints) this.starPoints.visible = this.starMat.opacity > 0.02;

    // Dynamic Plan A + B Skybox Coupling: switch to real snow 360° field in snow weather,
    // tint GroundedSkybox & PMREM intensity with sun elevation / dawn / night / rain / overcast
    const desiredEnv = snow > 0.25 ? "snow" : this.activeRegionKey;
    if (desiredEnv !== this.activeEnvKey) this._applyEnvironmentKey(desiredEnv);

    if (this.groundedSkyboxMat) {
      const dayTint = new THREE.Color(0xffffff);
      const dawnTint = new THREE.Color(0xffcfa3);
      const nightTint = new THREE.Color(0x142038);
      const weatherTint = snow > 0.15
        ? new THREE.Color(0xebf2fa)
        : rain > 0.1
        ? new THREE.Color(0x6e7e8f)
        : dayTint.clone().lerp(new THREE.Color(0xaab8c6), Math.min(0.65, Math.max(0, cloud - 0.30) * 0.9));
      const targetTint = sunUp < 0.25
        ? nightTint.clone().lerp(dawnTint, sunUp / 0.25)
        : dawnTint.clone().lerp(weatherTint, (sunUp - 0.25) / 0.75);
      this.groundedSkyboxMat.color.lerp(targetTint, 0.12);
    }
    if (this.yardMat) {
      const regGrounds = {
        wageningen: 0x8ea868, beijing: 0xa89f78, shanghai: 0x84947a,
        kunming: 0x869e6a, almeria: 0xc2a274, leamington: 0x9aa466,
      };
      const baseHex = snow > 0.25 ? 0xe5eef6 : (regGrounds[this.activeRegionKey] || 0x8ea868);
      this.yardMat.color.lerp(new THREE.Color(baseHex), 0.10);
    }
    if ("environmentIntensity" in this.scene) {
      this.scene.environmentIntensity = 0.18 + sunUp * (rain > 0.1 ? 0.55 : 0.92);
    }
    if (this.cloudDomeMat && this.cloudTex) {
      this.cloudTex.offset.x = (this.cloudTex.offset.x + (0.002 + weather.wind * 0.0007) * dtFrame) % 1.0;
      const extraCloud = Math.max(0.0, Math.min(0.85, (cloud - 0.42) * 1.45 + rain * 0.45));
      this.cloudDomeMat.opacity = extraCloud * (0.25 + 0.75 * sunUp);
      this.cloudDomeMat.color.setHex(rain > 0.1 ? 0x627382 : 0xd8e2ec).lerp(new THREE.Color(0x1f2d42), 1.0 - sunUp);
    }

    // Falling 3D Rain Streaks (hidden completely when dry so zero sky artifacts appear!)
    this.rainMat.opacity = rain * 0.72;
    if (this.rainPoints) this.rainPoints.visible = rain > 0.05;
    if (rain > 0.05) {
      const rArr = this.rainGeo.attributes.position.array;
      const fall = 18.0 * dtFrame;
      const drift = weather.wind * 0.45 * dtFrame;
      for (let i = 0; i < rArr.length; i += 3) {
        rArr[i] += drift;
        rArr[i + 1] -= fall;
        if (rArr[i + 1] < 0.2) {
          rArr[i + 1] = 20 + Math.random() * 4;
          rArr[i] = (Math.random() - 0.5) * 34;
        }
      }
      this.rainGeo.attributes.position.needsUpdate = true;
    }

    // Falling 3D Snowflakes outside the greenhouse
    if (this.snowMat) {
      this.snowMat.opacity = snow * 0.88;
      if (this.snowPoints) this.snowPoints.visible = snow > 0.05;
      if (snow > 0.05) {
        const sArr = this.snowGeo.attributes.position.array;
        const fall = 2.6 * dtFrame;
        const drift = (0.8 + weather.wind * 0.25) * dtFrame;
        for (let i = 0; i < sArr.length; i += 3) {
          sArr[i] += drift + Math.sin(nowMs * 0.0015 + i) * 0.025;
          sArr[i + 1] -= fall;
          if (sArr[i + 1] < 0.1 || Math.abs(sArr[i]) > 24) {
            sArr[i + 1] = 19 + Math.random() * 4;
            sArr[i] = (Math.random() - 0.5) * 40;
          }
        }
        this.snowGeo.attributes.position.needsUpdate = true;
      }
    }

    // Rotate distant Dutch windmills gently with wind speed
    for (const wm of this.refs.windmills) {
      wm.rotation.z -= (0.4 + weather.wind * 0.22) * dtFrame;
    }

    this.controls.update();
    if (this.highQuality && this.post && this.post.rtScene) {
      const p = this.post;
      // Pass 1: Render linear HDR scene into MSAA HalfFloat target (ACES applied once in Pass 4)
      this.renderer.toneMapping = THREE.NoToneMapping;
      this.renderer.setRenderTarget(p.rtScene);
      this.renderer.render(this.scene, this.camera);

      // Pass 2: Bright-pass extract (only HDR highlights > 1.08 bloom)
      p.matBright.uniforms.tDiffuse.value = p.rtScene.texture;
      this.renderer.setRenderTarget(p.rtBloomA);
      this.renderer.render(p.sceneBright, p.cam);

      // Pass 3: 9-tap separable Gaussian Blur (H then V)
      p.matBlur.uniforms.tDiffuse.value = p.rtBloomA.texture;
      p.matBlur.uniforms.uStep.value.set(1.35 / p.bloomW, 0.0);
      this.renderer.setRenderTarget(p.rtBloomB);
      this.renderer.render(p.sceneBlur, p.cam);

      p.matBlur.uniforms.tDiffuse.value = p.rtBloomB.texture;
      p.matBlur.uniforms.uStep.value.set(0.0, 1.35 / p.bloomH);
      this.renderer.setRenderTarget(p.rtBloomA);
      this.renderer.render(p.sceneBlur, p.cam);

      // Pass 4: Filmic ACES Composite + Vignette + Linear->sRGB to screen
      p.matComposite.uniforms.tScene.value = p.rtScene.texture;
      p.matComposite.uniforms.tBloom.value = p.rtBloomA.texture;
      this.renderer.setRenderTarget(null);
      this.renderer.render(p.sceneComposite, p.cam);
    } else {
      this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
      this.renderer.render(this.scene, this.camera);
    }
  }

  setPipeDiameter(mm) {
    const scale = (mm || 51) / 51.0;
    for (const p of this.refs.pipes) {
      p.scale.set(scale, scale, 1.0);
    }
  }
}
