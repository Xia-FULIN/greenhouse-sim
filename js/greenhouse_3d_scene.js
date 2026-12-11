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

function createConcreteApronTexture() {
  const c = document.createElement("canvas");
  c.width = 256;
  c.height = 256;
  const ctx = c.getContext("2d");
  ctx.fillStyle = "#c8ceca";
  ctx.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 1800; i++) {
    const x = (i * 73) % 256;
    const y = (i * 139 + ((i * 19) % 37)) % 256;
    const shade = 186 + (i % 28);
    ctx.fillStyle = `rgba(${shade},${shade + 2},${shade},0.35)`;
    ctx.fillRect(x, y, 2, 2);
  }
  // Subtle concrete expansion joint grid
  ctx.strokeStyle = "rgba(110, 120, 115, 0.28)";
  ctx.lineWidth = 1.5;
  for (let p = 64; p < 256; p += 64) {
    ctx.beginPath(); ctx.moveTo(p, 0); ctx.lineTo(p, 256); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, p); ctx.lineTo(256, p); ctx.stroke();
  }
  const tex = new THREE.CanvasTexture(c);
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.repeat.set(4, 4);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function createNaturalTurfTexture() {
  // Crisp, natural, fine-scale tiled agricultural grass / turf PBR texture (zero stretching at any zoom!)
  const c = document.createElement("canvas");
  c.width = 512;
  c.height = 512;
  const ctx = c.getContext("2d");
  ctx.fillStyle = "#6c8748";
  ctx.fillRect(0, 0, 512, 512);
  // Soft organic tonal patches (prevents visible tiling grid)
  for (let i = 0; i < 420; i++) {
    const x = (i * 151 + ((i * 29) % 73)) % 512;
    const y = (i * 239 + ((i * 43) % 89)) % 512;
    const r = 14 + (i % 32);
    ctx.fillStyle = i % 2 === 0 ? "rgba(92, 118, 56, 0.16)" : "rgba(132, 152, 88, 0.14)";
    ctx.beginPath();
    ctx.arc(x, y, r, 0, Math.PI * 2);
    ctx.fill();
  }
  // Fine crisp grass-blade / soil micro-grain
  for (let i = 0; i < 24000; i++) {
    const x = (i * 97 + ((i * 31) % 53)) % 512;
    const y = (i * 193 + ((i * 17) % 71)) % 512;
    const v = 96 + (i % 48);
    ctx.fillStyle = `rgba(${v}, ${v + 24}, ${v - 28}, 0.28)`;
    ctx.fillRect(x, y, 1.5, 3);
  }
  const tex = new THREE.CanvasTexture(c);
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.repeat.set(36, 36);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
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
    this.leafTex.anisotropy = Math.min(4, this.renderer.capabilities.getMaxAnisotropy());
    this.soilTex = createPeatSoilTexture();
    this.concreteTex = createConcreteApronTexture();
    this.envTextures = {};
    this.envPMREMs = {};
    this.activeRegionKey = "wageningen";
    this.activeEnvKey = "";
    this.currentDensity = -1;
    this.lastDensity = 42;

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
    this._buildVenloGreenhouse();
    this._initWeatherParticles();
    this._rebuildDwarfTomatoPots(42);
    this.setRegion("wageningen");
    this.resize();
  }

  _initLightsAndSky() {
    this.hemiLight = new THREE.HemisphereLight(0xdff2ff, 0x4b634b, 0.85);
    this.scene.add(this.hemiLight);

    this.sunLight = new THREE.DirectionalLight(0xfff6e0, 2.2);
    this.sunLight.position.set(16, 20, 12);
    this.sunLight.castShadow = true;
    this.sunLight.shadow.mapSize.set(2048, 2048);
    this.sunLight.shadow.camera.left = -18; this.sunLight.shadow.camera.right = 18;
    this.sunLight.shadow.camera.top = 18; this.sunLight.shadow.camera.bottom = -18;
    this.sunLight.shadow.bias = -0.0004;
    this.scene.add(this.sunLight);

    // Astronomical Sun Orb
    this.sunGroup = new THREE.Group();
    this.sunGroup.add(
      new THREE.Mesh(new THREE.SphereGeometry(1.15, 24, 24), new THREE.MeshBasicMaterial({ color: 0xfff3b0 })),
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
    // Seamless full-horizon tiled PBR agricultural turf/earth ground:
    // completely replaces the stretched bottom half of the 360° HDRI while keeping
    // the real 360° sky & horizon treeline/buildings crisp above the horizon!
    const turfTex = createNaturalTurfTexture();
    turfTex.anisotropy = Math.min(8, this.renderer.capabilities.getMaxAnisotropy());
    this.yardMat = new THREE.MeshStandardMaterial({
      map: turfTex, color: 0x9bb374, roughness: 0.94, metalness: 0.0,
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
      this.scene.environment = this.envPMREMs[envKey];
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
    next.spans = Math.max(1, Math.min(5, Math.round(Number(next.spans) || 2)));
    next.benchCount = Math.max(1, Math.min(6, Math.round(Number(next.benchCount) || 3)));
    next.benchWidthM = Math.max(1.0, Math.min(2.4, Number(next.benchWidthM) || 1.62));
    next.benchLengthM = Math.max(3.5, Math.min(next.lengthM - 1.4, Number(next.benchLengthM) || 6.12));
    next.ledCount = Math.max(2, Math.min(24, Math.round(Number(next.ledCount) || 8)));
    next.ventAreaScale = Math.max(0.5, Math.min(1.8, Number(next.ventAreaScale) || 1.0));
    next.pipeDiameterMm = Math.max(28, Math.min(80, Number(next.pipeDiameterMm) || 51));
    next.esTransmittancePct = Math.max(25, Math.min(92, Number(next.esTransmittancePct) || 68));
    next.bsOpacityPct = Math.max(70, Math.min(100, Number(next.bsOpacityPct) || 98));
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

    const matWhiteFloor = new THREE.MeshStandardMaterial({ color: 0xeef3f0, roughness: 0.85 });
    const matAisle = new THREE.MeshStandardMaterial({ color: 0xc4ccc7, roughness: 0.9 });
    const matSteel = new THREE.MeshStandardMaterial({ color: 0xf0f4f7, metalness: 0.45, roughness: 0.35 });
    const matAlum = new THREE.MeshStandardMaterial({ color: 0xb8c4cb, metalness: 0.72, roughness: 0.28 });
    const matGlass = new THREE.MeshPhysicalMaterial({
      color: 0xdaf0ff, transparent: true, opacity: 0.28, roughness: 0.06, metalness: 0.08,
      envMapIntensity: 1.45, side: THREE.DoubleSide, depthWrite: false,
    });
    const matVentGlass = new THREE.MeshPhysicalMaterial({
      color: 0x9bd2f0, transparent: true, opacity: 0.42, roughness: 0.08, envMapIntensity: 1.35, side: THREE.DoubleSide,
    });

    const floorSheet = new THREE.Mesh(new THREE.PlaneGeometry(W - 0.08, L - 0.08), matWhiteFloor);
    floorSheet.rotation.x = -Math.PI / 2;
    floorSheet.position.y = 0.01;
    floorSheet.receiveShadow = true;
    this.ghRoot.add(floorSheet);

    // PBR Textured Concrete Foundation Apron & Perimeter Curb sized exactly to W x L
    const apron = new THREE.Mesh(
      new THREE.BoxGeometry(W + 2.4, 0.14, L + 2.4),
      new THREE.MeshStandardMaterial({ map: this.concreteTex, roughness: 0.86, metalness: 0.04 })
    );
    apron.position.y = -0.07;
    apron.receiveShadow = true;
    const curbMat = new THREE.MeshStandardMaterial({ color: 0x8e9993, roughness: 0.85 });
    const curbL = new THREE.Mesh(new THREE.BoxGeometry(0.18, 0.22, L + 0.18), curbMat); curbL.position.set(-halfW - 0.05, 0.11, 0);
    const curbR = curbL.clone(); curbR.position.x = halfW + 0.05;
    const curbF = new THREE.Mesh(new THREE.BoxGeometry(W + 0.24, 0.22, 0.18), curbMat); curbF.position.set(0, 0.11, halfL + 0.05);
    const curbB = curbF.clone(); curbB.position.z = -halfL - 0.05;
    this.ghRoot.add(apron, curbL, curbR, curbF, curbB);

    // Front corridor walkway strip (Bleiswijk CAD: front corridor at +Z side)
    const frontWalkW = Math.max(1.2, Math.min(2.4, L - cfg.benchLengthM - 1.2));
    const frontPath = new THREE.Mesh(new THREE.PlaneGeometry(W - 0.2, frontWalkW), matAisle);
    frontPath.rotation.x = -Math.PI / 2;
    frontPath.position.set(0, 0.014, halfL - frontWalkW / 2 - 0.06);
    this.ghRoot.add(frontPath);

    // Columns, gutters & Venlo trusses
    const colGeo = new THREE.BoxGeometry(0.10, H, 0.10);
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
      const gutter = new THREE.Mesh(new THREE.BoxGeometry(0.15, 0.12, L + 0.12), matAlum);
      gutter.position.set(bx, H, 0);
      this.ghRoot.add(gutter);
    }
    for (const bz of trussZ) {
      const tie = new THREE.Mesh(new THREE.BoxGeometry(W, 0.07, 0.07), matSteel);
      tie.position.set(0, H - 0.10, bz);
      this.ghRoot.add(tie);
      for (let s = 0; s < spans; s++) {
        const cx = -halfW + (s + 0.5) * spanW;
        const king = new THREE.Mesh(new THREE.BoxGeometry(0.05, roofRise, 0.05), matSteel);
        king.position.set(cx, (H + ridgeH) / 2, bz);
        this.ghRoot.add(king);
      }
    }

    // Glass walls & mullions
    const sideGlassGeo = new THREE.PlaneGeometry(L, H);
    const wL = new THREE.Mesh(sideGlassGeo, matGlass); wL.rotation.y = Math.PI / 2; wL.position.set(-halfW, H / 2, 0); this.ghRoot.add(wL);
    const wR = new THREE.Mesh(sideGlassGeo, matGlass); wR.rotation.y = Math.PI / 2; wR.position.set(halfW, H / 2, 0); this.ghRoot.add(wR);
    const endGlassGeo = new THREE.PlaneGeometry(W, H);
    const wF = new THREE.Mesh(endGlassGeo, matGlass); wF.position.set(0, H / 2, halfL); this.ghRoot.add(wF);
    const wB = new THREE.Mesh(endGlassGeo, matGlass); wB.position.set(0, H / 2, -halfL); this.ghRoot.add(wB);

    const mullionV = new THREE.BoxGeometry(0.032, H, 0.032);
    const stepZ = L / Math.max(4, Math.round(L / 2.0));
    for (let z = -halfL; z <= halfL + 0.01; z += stepZ) {
      const mL = new THREE.Mesh(mullionV, matAlum); mL.position.set(-halfW, H / 2, z);
      const mR = new THREE.Mesh(mullionV, matAlum); mR.position.set(halfW, H / 2, z);
      this.ghRoot.add(mL, mR);
    }
    const stepX = W / Math.max(4, Math.round(W / 1.6));
    for (let x = -halfW; x <= halfW + 0.01; x += stepX) {
      const mF = new THREE.Mesh(mullionV, matAlum); mF.position.set(x, H / 2, halfL);
      const mB = new THREE.Mesh(mullionV, matAlum); mB.position.set(x, H / 2, -halfL);
      this.ghRoot.add(mF, mB);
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

    for (let s = 0; s < spans; s++) {
      const cx = -halfW + (s + 0.5) * spanW;
      const ridge = new THREE.Mesh(new THREE.BoxGeometry(0.10, 0.09, L + 0.1), matAlum);
      ridge.position.set(cx, ridgeH, 0);
      this.ghRoot.add(ridge);

      const pL = new THREE.Mesh(roofPaneGeo, matGlass);
      pL.position.set(cx - halfSpan / 2, (H + ridgeH) / 2, 0);
      pL.rotation.z = slope;
      const pR = new THREE.Mesh(roofPaneGeo, matGlass);
      pR.position.set(cx + halfSpan / 2, (H + ridgeH) / 2, 0);
      pR.rotation.z = -slope;
      this.ghRoot.add(pL, pR);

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
      color: 0xd6d3d1, metalness: 0.55, roughness: 0.28, emissive: 0xff3b00, emissiveIntensity: 0.0,
    });
    this.refs.ledStripMat = new THREE.MeshStandardMaterial({
      color: 0x6b21a8, roughness: 0.15, emissive: 0xff47e8, emissiveIntensity: 0.0,
    });
    this.refs.ledBeamMat = new THREE.MeshBasicMaterial({
      color: 0xf052f7, transparent: true, opacity: 0.0, side: THREE.DoubleSide, depthWrite: false,
    });
    const matLedBody = new THREE.MeshStandardMaterial({ color: 0x1e252b, metalness: 0.78, roughness: 0.28 });
    const matBenchTray = new THREE.MeshStandardMaterial({ color: 0x33414a, roughness: 0.8 });
    const matBenchRim = new THREE.MeshStandardMaterial({ color: 0xcbd5e1, metalness: 0.75, roughness: 0.3 });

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
    for (const px of pipeXs) {
      const pMesh = new THREE.Mesh(pipeGeo, this.refs.pipeMat);
      pMesh.position.set(px, pipeY, benchZ);
      pMesh.castShadow = true;
      this.ghRoot.add(pMesh);
      this.refs.pipes.push(pMesh);
    }

    // Build Ebb-and-Flow Tables (0.80m high) with guaranteed zero pipe-leg collision
    const safeLegX = (rawX, bx) => {
      let x = rawX;
      for (const px of pipeXs) {
        if (Math.abs(x - px) < 0.095) {
          x = px + (x >= bx ? 0.105 : -0.105);
        }
      }
      return x;
    };
    benchXs.forEach((bx) => {
      const tray = new THREE.Mesh(new THREE.BoxGeometry(benchW, 0.055, benchL), matBenchTray);
      tray.position.set(bx, benchY, benchZ);
      tray.receiveShadow = true;
      const rim = new THREE.Mesh(new THREE.BoxGeometry(benchW + 0.07, 0.085, benchL + 0.07), matBenchRim);
      rim.position.set(bx, benchY - 0.02, benchZ);
      this.ghRoot.add(rim, tray);

      const legX1 = safeLegX(bx - benchW * 0.445, bx);
      const legX2 = safeLegX(bx + benchW * 0.445, bx);
      const legCols = Math.max(2, Math.round(benchL / 2.2) + 1);
      for (let li = 0; li < legCols; li++) {
        const lz = benchZ - benchL * 0.44 + (li / (legCols - 1)) * (benchL * 0.88);
        const l1 = new THREE.Mesh(new THREE.BoxGeometry(0.05, benchY, 0.05), matAlum);
        l1.position.set(legX1, benchY / 2, lz);
        const l2 = new THREE.Mesh(new THREE.BoxGeometry(0.05, benchY, 0.05), matAlum);
        l2.position.set(legX2, benchY / 2, lz);
        this.ghRoot.add(l1, l2);
      }
    });

    // Suspended Fluence VYPR 4i LED Fixtures (Bleiswijk CAD Fig 4: 8 fixtures in 2 rows x 4 at y = 3.31m)
    const ledY = Math.min(H - 1.05, 3.31);
    const rodLen = Math.max(0.4, (H - 0.46) - ledY);
    const hangerGeo = new THREE.CylinderGeometry(0.012, 0.012, rodLen, 6);
    const ledRows = cfg.ledCount <= 4 ? 1 : (W >= 14 ? 3 : 2);
    const ledsPerRow = Math.max(1, Math.ceil(cfg.ledCount / ledRows));
    const ledRowXs = (isExactAGC && ledRows === 2)
      ? [-2.48, 1.77] // Exact Bleiswijk CAD Fig 4 (2.32m from left wall, 4.25m apart)
      : Array.from({ length: ledRows }, (_, ri) => {
          const minX = benchXs[0], maxX = benchXs[benchXs.length - 1];
          return ledRows === 1 ? (minX + maxX) / 2 : minX + (ri / (ledRows - 1)) * (maxX - minX);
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

  /**
   * Dynamically rebuild potted DWARF TOMATO layout on the 4 rolling benches
   * whenever planting density (10..45 plants/m2) changes!
   */
  _rebuildDwarfTomatoPots(densityPlantsM2) {
    this.lastDensity = densityPlantsM2;
    const bucket = Math.round(densityPlantsM2 / 4) * 4;
    if (bucket === this.currentDensity) return;
    this.currentDensity = bucket;

    while (this.plantsGroup.children.length) this.plantsGroup.remove(this.plantsGroup.children[0]);
    this.refs.plants = [];

    // Authentic Vreugdenhil F1 1284 materials
    const matPot = new THREE.MeshStandardMaterial({ color: 0x6f6258, roughness: 0.64, metalness: 0.04 });
    const matSoil = new THREE.MeshStandardMaterial({ map: this.soilTex, roughness: 0.96 });
    const matStake = new THREE.MeshStandardMaterial({ color: 0xd9be8a, roughness: 0.84 });
    const matTieRing = new THREE.MeshStandardMaterial({ color: 0x475569, roughness: 0.58, metalness: 0.2 });
    const matStem = new THREE.MeshStandardMaterial({ color: 0x3b7a2c, roughness: 0.72 });
    const matLeafMature = new THREE.MeshStandardMaterial({
      map: this.leafTex, alphaTest: 0.42, side: THREE.DoubleSide, roughness: 0.58, metalness: 0.02,
    });
    const matLeafYoung = new THREE.MeshStandardMaterial({
      map: this.leafTex, color: 0xdff5cc, alphaTest: 0.42, side: THREE.DoubleSide, roughness: 0.52, metalness: 0.02,
    });
    const matCalyx = new THREE.MeshStandardMaterial({ color: 0x265c20, roughness: 0.65, side: THREE.DoubleSide });
    this.refs.flowerMat = new THREE.MeshStandardMaterial({
      color: 0xfacc15, emissive: 0xca8a04, emissiveIntensity: 0.22, side: THREE.DoubleSide, roughness: 0.45,
    });
    // 4 staggered ripeness cohorts per plant (glossy cherry tomatoes: deep red, orange-red, amber, green)
    this.refs.fruitMats = [0, 1, 2, 3].map(() => new THREE.MeshStandardMaterial({
      color: 0x4ca638, roughness: 0.16, metalness: 0.06,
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
    const { benchXs, benchW, benchL, benchZ, benchY: baseBenchY } = this.layoutMeta;
    const densityFactor = Math.sqrt(Math.max(10, Math.min(60, densityPlantsM2)) / 36.0);
    const cols = Math.max(2, Math.min(5, Math.round((benchW / 0.52) * densityFactor)));
    const rows = Math.max(4, Math.min(18, Math.round((benchL / 0.72) * densityFactor)));
    const benchY = baseBenchY + 0.025;

    benchXs.forEach((bx, bIdx) => {
      for (let c = 0; c < cols; c++) {
        const px = bx + ((c + 0.5) / cols - 0.5) * (benchW - 0.22);
        for (let r = 0; r < rows; r++) {
          const pz = benchZ + ((r + 0.5) / rows - 0.5) * (benchL - 0.28);
          const unit = new THREE.Group();
          unit.position.set(px, benchY, pz);
          const baseRot = (bIdx * 1.73 + c * 2.19 + r * 0.94);

          // 1. Pöppelmann 14cm taupe grower pot + peat/perlite substrate
          const pot = new THREE.Mesh(potGeo, matPot);
          pot.castShadow = true;
          pot.receiveShadow = true;
          const soil = new THREE.Mesh(soilGeo, matSoil);
          soil.position.y = 0.136;
          unit.add(pot, soil);

          // 2. 3-Stick Bamboo Support Cage + Top Support Ring (inserted at spacing/pollination stage)
          const stakes = new THREE.Group();
          for (let s = 0; s < 3; s++) {
            const sa = baseRot + s * ((Math.PI * 2) / 3);
            const stk = new THREE.Mesh(stakeGeo, matStake);
            // Anchor inside pot soil and splay gently outward to support canopy
            stk.position.set(Math.cos(sa) * 0.078, 0.30, Math.sin(sa) * 0.078);
            stk.rotation.z = -Math.cos(sa) * 0.11;
            stk.rotation.x = Math.sin(sa) * 0.11;
            stakes.add(stk);
          }
          const tieRing = new THREE.Mesh(ringGeo, matTieRing);
          tieRing.position.y = 0.34;
          stakes.add(tieRing);
          unit.add(stakes);

          // 3. Dwarf Tomato F1 1284 Bushy Plant rooted in substrate (y = 0.136)
          const plant = new THREE.Group();
          plant.position.y = 0.136;
          const stem = new THREE.Mesh(stemGeo, matStem);
          plant.add(stem);

          // 3-tier phyllotactic spiral of arched compound tomato leaves (10 branches)
          const foliage = new THREE.Group();
          // Lower spreading tier (4 mature compound leaves)
          for (let k = 0; k < 4; k++) {
            const ang = baseRot + k * (Math.PI / 2) + ((k % 2) * 0.12);
            const card = new THREE.Mesh(leafGeoLower, matLeafMature);
            card.rotation.order = "YXZ";
            card.rotation.y = ang;
            card.rotation.x = 0.78 + (k % 2) * 0.10;
            card.position.y = 0.055 + (k % 2) * 0.025;
            card.castShadow = true;
            foliage.add(card);
          }
          // Middle canopy tier (4 dense compound leaves, rotated 45 deg)
          for (let k = 0; k < 4; k++) {
            const ang = baseRot + Math.PI / 4 + k * (Math.PI / 2);
            const card = new THREE.Mesh(leafGeoMid, matLeafMature);
            card.rotation.order = "YXZ";
            card.rotation.y = ang;
            card.rotation.x = 0.50 + (k % 2) * 0.10;
            card.position.y = 0.135 + (k % 2) * 0.028;
            card.castShadow = true;
            foliage.add(card);
          }
          // Upper young shoot crown (2 fresher green upright compound leaves)
          for (let k = 0; k < 2; k++) {
            const ang = baseRot + 0.65 + k * Math.PI;
            const card = new THREE.Mesh(leafGeoTop, matLeafYoung);
            card.rotation.order = "YXZ";
            card.rotation.y = ang;
            card.rotation.x = 0.24 + k * 0.08;
            card.position.y = 0.215 + k * 0.02;
            foliage.add(card);
          }
          plant.add(foliage);

          // 4. 5-Petal Yellow Star Blossoms
          const flowers = new THREE.Group();
          for (let f = 0; f < 4; f++) {
            const fl = new THREE.Mesh(flowerGeo, this.refs.flowerMat);
            const a = baseRot + f * 1.57 + 0.3;
            fl.position.set(Math.cos(a) * 0.105, 0.22 + (f % 2) * 0.05, Math.sin(a) * 0.105);
            fl.rotation.x = 0.4;
            fl.rotation.y = a;
            flowers.add(fl);
          }
          plant.add(flowers);

          // 5. Multi-stage Glossy Cherry Tomato Trusses (10 berries with star calyxes in 3 drooping clusters)
          const fruits = new THREE.Group();
          for (let tr = 0; tr < 3; tr++) {
            const ta = baseRot + tr * ((Math.PI * 2) / 3) + 0.5;
            const cx = Math.cos(ta) * 0.118;
            const cz = Math.sin(ta) * 0.118;
            const cy = 0.155 + (tr % 2) * 0.045;
            const berriesInTruss = tr === 0 ? 4 : 3;
            for (let b = 0; b < berriesInTruss; b++) {
              const ba = ta + (b - 1) * 0.65;
              const rad = 0.026 + (b % 2) * 0.014;
              const bxOff = cx + Math.cos(ba) * rad;
              const bzOff = cz + Math.sin(ba) * rad;
              const byOff = cy + ((b % 3) - 1) * 0.026;
              const cohortIdx = (tr + b) % 4;
              const tom = new THREE.Mesh(fruitGeo, this.refs.fruitMats[cohortIdx]);
              tom.position.set(bxOff, byOff, bzOff);
              // Slight tomato oblate proportion
              tom.scale.set(1.0, 0.92, 1.0);
              const cal = new THREE.Mesh(calyxGeo, matCalyx);
              cal.position.set(bxOff, byOff + 0.022, bzOff);
              cal.rotation.y = ba;
              fruits.add(tom, cal);
            }
          }
          plant.add(fruits);

          unit.add(plant);
          this.plantsGroup.add(unit);
          this.refs.plants.push({ plant, foliage, flowers, fruits, stakes });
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
    const w = wrap.clientWidth, h = wrap.clientHeight;
    this.renderer.setSize(w, h, false);
    this.camera.aspect = w / Math.max(1, h);
    this.camera.updateProjectionMatrix();
  }

  updateAndRender(simState, weather, dtFrame, nowMs) {
    // 0. Dynamic planting density re-spacing on rolling benches
    if (simState.densityPlantsM2) {
      this._rebuildDwarfTomatoPots(simState.densityPlantsM2);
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

    // 3. Heating pipes & LED grow lights
    if (this.refs.pipeMat && "emissiveIntensity" in this.refs.pipeMat) this.refs.pipeMat.emissiveIntensity = simState.hReq * 2.6;
    const ledFrac = simState.led / 100.0;
    if (this.refs.ledStripMat && "emissiveIntensity" in this.refs.ledStripMat) this.refs.ledStripMat.emissiveIntensity = ledFrac * 3.4;
    if (this.refs.ledBeamMat) this.refs.ledBeamMat.opacity = ledFrac * 0.22;
    for (const pl of this.refs.ledLights) pl.intensity = ledFrac * 24.0;

    // 4. Dwarf Tomato Bush Growth, Support Stakes & Multi-Stage Ripening Visual
    const p = simState.growthProgress;
    const scaleH = 0.24 + 0.96 * p;
    const scaleW = 0.28 + 0.92 * Math.pow(p, 0.72);
    const hasFruitsOnPlant = (simState.onPlantFruitKgM2 ?? 0) > 0.02;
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
      pl.plant.scale.set(scaleW, scaleH, scaleW);
      if (pl.stakes) pl.stakes.visible = showStakes;
      pl.flowers.visible = p > 0.20 && p < 0.78;
      pl.fruits.visible = p > 0.32 && hasFruitsOnPlant;
      if (pl.fruits.visible) pl.fruits.scale.setScalar(fruitScale);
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

    this.sunLight.intensity = 0.15 + Math.min(1.0, weather.rad / 650.0) * 2.3;
    this.hemiLight.intensity = 0.28 + sunUp * 0.72;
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
    this.renderer.render(this.scene, this.camera);
  }

  setPipeDiameter(mm) {
    const scale = (mm || 51) / 51.0;
    for (const p of this.refs.pipes) {
      p.scale.set(scale, scale, 1.0);
    }
  }
}
