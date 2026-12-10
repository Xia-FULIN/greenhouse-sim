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

function createTomatoLeafTexture() {
  const c = document.createElement("canvas");
  c.width = 256;
  c.height = 256;
  const ctx = c.getContext("2d");
  ctx.clearRect(0, 0, 256, 256);

  // Draw a realistic compound pinnate tomato leaf sprig with serrated leaflets & veins
  ctx.strokeStyle = "#2d6a27";
  ctx.lineWidth = 5;
  ctx.lineCap = "round";
  ctx.beginPath();
  ctx.moveTo(128, 245);
  ctx.quadraticCurveTo(126, 140, 128, 26);
  ctx.stroke();

  const drawLeaflet = (cx, cy, rx, ry, rot, shade) => {
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(rot);
    const grad = ctx.createLinearGradient(-rx, 0, rx, 0);
    grad.addColorStop(0, shade === 0 ? "#1f6124" : "#28752d");
    grad.addColorStop(0.5, shade === 0 ? "#2f8533" : "#3a9c3e");
    grad.addColorStop(1, "#1c5420");
    ctx.fillStyle = grad;
    ctx.beginPath();
    ctx.moveTo(0, -ry);
    const steps = 10;
    for (let i = 1; i <= steps; i++) {
      const a = (i / steps) * Math.PI;
      const jag = (i % 2 === 0 ? 1.12 : 0.88);
      ctx.lineTo(Math.sin(a) * rx * jag, -Math.cos(a) * ry);
    }
    for (let i = steps - 1; i >= 0; i--) {
      const a = (i / steps) * Math.PI;
      const jag = (i % 2 === 0 ? 1.12 : 0.88);
      ctx.lineTo(-Math.sin(a) * rx * jag, -Math.cos(a) * ry);
    }
    ctx.closePath();
    ctx.fill();
    // Central vein
    ctx.strokeStyle = "rgba(150, 215, 130, 0.45)";
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.moveTo(0, -ry * 0.85);
    ctx.lineTo(0, ry * 0.85);
    ctx.stroke();
    ctx.restore();
  };

  // Terminal leaflet + 3 pairs of side leaflets
  drawLeaflet(128, 48, 28, 42, 0, 1);
  drawLeaflet(82, 95, 24, 38, -0.82, 0);
  drawLeaflet(174, 95, 24, 38, 0.82, 1);
  drawLeaflet(72, 148, 28, 44, -1.05, 1);
  drawLeaflet(184, 148, 28, 44, 1.05, 0);
  drawLeaflet(84, 202, 22, 34, -1.18, 0);
  drawLeaflet(172, 202, 22, 34, 1.18, 1);

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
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
    this.camera.position.set(16.5, 9.6, 19.0);

    this.controls = new OrbitControls(this.camera, canvas);
    this.controls.enableDamping = true;
    this.controls.dampingFactor = 0.06;
    this.controls.target.set(0, 1.8, 0);
    this.controls.maxPolarAngle = Math.PI * 0.49;
    this.controls.minDistance = 2.0;
    this.controls.maxDistance = 46;

    this.ghRoot = new THREE.Group();
    this.scene.add(this.ghRoot);
    this.plantsGroup = new THREE.Group();
    this.ghRoot.add(this.plantsGroup);

    this.leafTex = createTomatoLeafTexture();
    this.currentDensity = -1;

    this.refs = {
      leeVents: [],
      windVents: [],
      leeArms: [],
      windArms: [],
      energyScreenGroup: null,
      energyDriveBar: null,
      blackoutScreenGroup: null,
      blackoutDriveBar: null,
      pipeMat: null,
      pipes: [],
      ledStripMat: null,
      ledBeamMat: null,
      ledLights: [],
      plants: [],
      fruitMat: null,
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

    // Volumetric 3D Cloud Deck (drifting clouds for partly-cloudy / overcast / rainy weather)
    this.refs.cloudMat = new THREE.MeshStandardMaterial({
      color: 0xffffff, roughness: 0.95, transparent: true, opacity: 0.0, depthWrite: false,
    });
    const puffGeo = new THREE.DodecahedronGeometry(2.4, 1);
    for (let i = 0; i < 16; i++) {
      const cg = new THREE.Group();
      const puffs = 3 + (i % 3);
      for (let p = 0; p < puffs; p++) {
        const m = new THREE.Mesh(puffGeo, this.refs.cloudMat);
        m.position.set((p - 1) * 2.1, (p % 2) * 0.7, ((p * 3) % 3 - 1) * 1.1);
        m.scale.set(1.3 + (p % 2) * 0.4, 0.65, 1.0);
        cg.add(m);
      }
      cg.position.set((i % 4 - 1.5) * 18 + (i * 3 % 7), 18 + (i % 3) * 3.5, (Math.floor(i / 4) - 1.5) * 18);
      this.scene.add(cg);
      this.refs.clouds.push(cg);
    }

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
    this.starMat = new THREE.PointsMaterial({ color: 0xe2ecff, size: 0.55, transparent: true, opacity: 0.0 });
    this.scene.add(new THREE.Points(starGeo, this.starMat));
  }

  _initEnvironment() {
    this.groundMat = new THREE.MeshStandardMaterial({ color: 0x4a8243, roughness: 0.94 });
    const ground = new THREE.Mesh(new THREE.CircleGeometry(110, 64), this.groundMat);
    ground.rotation.x = -Math.PI / 2;
    ground.position.y = -0.14;
    ground.receiveShadow = true;
    this.scene.add(ground);

    // Concrete foundation apron + perimeter curb around the Venlo glasshouse
    const apron = new THREE.Mesh(
      new THREE.BoxGeometry(14.8, 0.14, 20.8),
      new THREE.MeshStandardMaterial({ color: 0xc5ccc7, roughness: 0.88 })
    );
    apron.position.y = -0.07;
    apron.receiveShadow = true;
    this.scene.add(apron);

    const curbMat = new THREE.MeshStandardMaterial({ color: 0x8e9993, roughness: 0.85 });
    const curbL = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.24, 18.24), curbMat); curbL.position.set(-6.05, 0.12, 0);
    const curbR = curbL.clone(); curbR.position.x = 6.05;
    const curbF = new THREE.Mesh(new THREE.BoxGeometry(12.32, 0.24, 0.22), curbMat); curbF.position.set(0, 0.12, 9.05);
    const curbB = curbF.clone(); curbB.position.z = -9.05;
    this.scene.add(curbL, curbR, curbF, curbB);
  }

  /**
   * Switch regional landscape & horizon silhouettes so each region looks distinct!
   */
  setRegion(regionKey) {
    while (this.bgGroup.children.length) this.bgGroup.remove(this.bgGroup.children[0]);
    this.refs.windmills = [];

    const themes = {
      wageningen: { ground: 0x4a8243, fog: 0.0055 },
      beijing:    { ground: 0x7e7a52, fog: 0.0062 },
      shanghai:   { ground: 0x527d5a, fog: 0.0065 },
      kunming:    { ground: 0x9c6548, fog: 0.0052 },
      almeria:    { ground: 0xc2a576, fog: 0.0050 },
      leamington: { ground: 0x557540, fog: 0.0058 },
    };
    const th = themes[regionKey] || themes.wageningen;
    if (this.groundMat) this.groundMat.color.setHex(th.ground);
    this.scene.fog.density = th.fog;

    if (regionKey === "wageningen") {
      // Dutch polder: rotating wind turbines + neighboring Venlo glasshouses
      const towerMat = new THREE.MeshStandardMaterial({ color: 0xe8eef2, roughness: 0.5 });
      const bladeMat = new THREE.MeshStandardMaterial({ color: 0xf8fafc, roughness: 0.4 });
      [[-32, -46], [28, -52], [44, -22]].forEach(([wx, wz], idx) => {
        const g = new THREE.Group();
        g.position.set(wx, 0, wz);
        const tower = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.55, 16, 10), towerMat);
        tower.position.y = 8;
        g.add(tower);
        const hub = new THREE.Group();
        hub.position.set(0, 15.8, 0.5);
        for (let b = 0; b < 3; b++) {
          const blade = new THREE.Mesh(new THREE.BoxGeometry(0.26, 6.2, 0.08), bladeMat);
          blade.position.y = 3.1;
          const wrap = new THREE.Group();
          wrap.rotation.z = (b * Math.PI * 2) / 3 + idx;
          wrap.add(blade);
          hub.add(wrap);
        }
        g.add(hub);
        this.bgGroup.add(g);
        this.refs.windmills.push(hub);
      });
      // Distant neighbor glasshouses
      const nbMat = new THREE.MeshStandardMaterial({ color: 0x9ec4d6, roughness: 0.35, metalness: 0.25 });
      [[-28, 12], [30, 8]].forEach(([nx, nz]) => {
        const nb = new THREE.Mesh(new THREE.BoxGeometry(10, 4.2, 22), nbMat);
        nb.position.set(nx, 2.1, nz);
        this.bgGroup.add(nb);
      });
    } else if (regionKey === "beijing") {
      // Northern China: Yanshan layered mountain silhouettes on horizon
      const mtnMat = new THREE.MeshStandardMaterial({ color: 0x6b7c88, roughness: 0.95 });
      const mtnDark = new THREE.MeshStandardMaterial({ color: 0x576773, roughness: 0.95 });
      [[-45, -58, 22, 17], [-15, -66, 28, 22], [20, -62, 25, 19], [50, -55, 22, 15], [-55, -25, 18, 13]].forEach(([mx, mz, r, h], i) => {
        const peak = new THREE.Mesh(new THREE.ConeGeometry(r, h, 7), i % 2 ? mtnMat : mtnDark);
        peak.position.set(mx, h / 2 - 0.5, mz);
        peak.scale.set(1.5, 1.0, 0.9);
        this.bgGroup.add(peak);
      });
    } else if (regionKey === "shanghai") {
      // Yangtze delta: distant modern skyline towers + river strip
      const cityMat = new THREE.MeshStandardMaterial({ color: 0x6d7f8f, roughness: 0.6, metalness: 0.3 });
      for (let i = 0; i < 16; i++) {
        const h = 8 + ((i * 7) % 18);
        const w = 2.4 + (i % 3) * 1.1;
        const bldg = new THREE.Mesh(new THREE.BoxGeometry(w, h, w), cityMat);
        bldg.position.set(-46 + i * 6.2, h / 2, -56 - (i % 3) * 6);
        this.bgGroup.add(bldg);
      }
      const river = new THREE.Mesh(new THREE.PlaneGeometry(180, 16), new THREE.MeshStandardMaterial({ color: 0x3b7899, roughness: 0.25, metalness: 0.4 }));
      river.rotation.x = -Math.PI / 2;
      river.position.set(0, -0.09, -40);
      this.bgGroup.add(river);
    } else if (regionKey === "kunming") {
      // Yunnan red-earth plateau + lush rolling green hills
      const hillMat = new THREE.MeshStandardMaterial({ color: 0x3f7842, roughness: 0.92 });
      const hillMat2 = new THREE.MeshStandardMaterial({ color: 0x2f6338, roughness: 0.92 });
      for (let i = 0; i < 10; i++) {
        const ang = (i / 10) * Math.PI * 2;
        const dist = 62 + (i % 2) * 10;
        const h = 9 + (i % 3) * 5;
        const hill = new THREE.Mesh(new THREE.SphereGeometry(18, 12, 8), i % 2 ? hillMat : hillMat2);
        hill.scale.set(1.5, h / 18, 1.1);
        hill.position.set(Math.cos(ang) * dist, -1.5, Math.sin(ang) * dist);
        this.bgGroup.add(hill);
      }
    } else if (regionKey === "almeria") {
      // Mediterranean dry sand + white plastic greenhouse sea + rocky hills
      const polyMat = new THREE.MeshStandardMaterial({ color: 0xe6e8e3, roughness: 0.65 });
      for (let i = 0; i < 10; i++) {
        const gh = new THREE.Mesh(new THREE.BoxGeometry(11, 2.8, 18), polyMat);
        const side = i < 5 ? -1 : 1;
        gh.position.set(side * (24 + (i % 5) * 13), 1.4, -22 + (i % 3) * 22);
        this.bgGroup.add(gh);
      }
      const rockMat = new THREE.MeshStandardMaterial({ color: 0xa68963, roughness: 0.95 });
      [[-32, -62, 24, 15], [14, -66, 28, 18], [48, -56, 20, 13]].forEach(([rx, rz, r, h]) => {
        const rk = new THREE.Mesh(new THREE.ConeGeometry(r, h, 6), rockMat);
        rk.position.set(rx, h / 2 - 1, rz);
        this.bgGroup.add(rk);
      });
    } else if (regionKey === "leamington") {
      // Great Lakes conifer treeline + Lake Erie horizon strip
      const trunkMat = new THREE.MeshStandardMaterial({ color: 0x5c4028, roughness: 0.9 });
      const pineMat = new THREE.MeshStandardMaterial({ color: 0x224c2b, roughness: 0.88 });
      for (let i = 0; i < 26; i++) {
        const tx = -54 + i * 4.4;
        const tz = -34 - (i % 4) * 5;
        const tr = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.28, 2.2, 6), trunkMat);
        tr.position.set(tx, 1.1, tz);
        const cn = new THREE.Mesh(new THREE.ConeGeometry(1.9, 6.2, 7), pineMat);
        cn.position.set(tx, 5.0, tz);
        this.bgGroup.add(tr, cn);
      }
      const lake = new THREE.Mesh(new THREE.PlaneGeometry(180, 26), new THREE.MeshStandardMaterial({ color: 0x2c648e, roughness: 0.22, metalness: 0.35 }));
      lake.rotation.x = -Math.PI / 2;
      lake.position.set(0, -0.09, -62);
      this.bgGroup.add(lake);
    }
  }

  _buildVenloGreenhouse() {
    const W = 12.0, L = 18.0, H = 4.6, ridgeH = 5.65;
    const halfW = W / 2, halfL = L / 2;

    const matWhiteFloor = new THREE.MeshStandardMaterial({ color: 0xeef3f0, roughness: 0.85 });
    const matAisle = new THREE.MeshStandardMaterial({ color: 0xc4ccc7, roughness: 0.9 });
    const matSteel = new THREE.MeshStandardMaterial({ color: 0xf0f4f7, metalness: 0.45, roughness: 0.35 });
    const matAlum = new THREE.MeshStandardMaterial({ color: 0xb8c4cb, metalness: 0.72, roughness: 0.28 });
    const matGlass = new THREE.MeshPhysicalMaterial({
      color: 0x2f6f96, transparent: true, opacity: 0.34, roughness: 0.08, metalness: 0.12, side: THREE.DoubleSide, depthWrite: false,
    });
    const matVentGlass = new THREE.MeshPhysicalMaterial({
      color: 0x1e567a, transparent: true, opacity: 0.48, roughness: 0.08, side: THREE.DoubleSide,
    });

    const floorSheet = new THREE.Mesh(new THREE.PlaneGeometry(W - 0.1, L - 0.1), matWhiteFloor);
    floorSheet.rotation.x = -Math.PI / 2;
    floorSheet.position.y = 0.01;
    floorSheet.receiveShadow = true;
    this.ghRoot.add(floorSheet);

    const centralPath = new THREE.Mesh(new THREE.PlaneGeometry(1.4, L - 0.1), matAisle);
    centralPath.rotation.x = -Math.PI / 2;
    centralPath.position.set(0, 0.015, 0);
    this.ghRoot.add(centralPath);

    // Columns, gutters & Venlo trusses
    const colGeo = new THREE.BoxGeometry(0.11, H, 0.11);
    const trussZ = [-9, -4.5, 0, 4.5, 9];
    for (const bx of [-6, -2, 2, 6]) {
      for (const bz of trussZ) {
        const col = new THREE.Mesh(colGeo, matSteel);
        col.position.set(bx, H / 2, bz);
        col.castShadow = true;
        this.ghRoot.add(col);
      }
      const gutter = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.13, L + 0.12), matAlum);
      gutter.position.set(bx, H, 0);
      this.ghRoot.add(gutter);
    }
    for (const bz of trussZ) {
      const tie = new THREE.Mesh(new THREE.BoxGeometry(W, 0.07, 0.07), matSteel);
      tie.position.set(0, H - 0.08, bz);
      this.ghRoot.add(tie);
      for (const cx of [-4, 0, 4]) {
        const king = new THREE.Mesh(new THREE.BoxGeometry(0.05, ridgeH - H, 0.05), matSteel);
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

    const mullionV = new THREE.BoxGeometry(0.035, H, 0.035);
    for (let z = -halfL; z <= halfL + 0.01; z += 2.25) {
      const mL = new THREE.Mesh(mullionV, matAlum); mL.position.set(-halfW, H / 2, z);
      const mR = new THREE.Mesh(mullionV, matAlum); mR.position.set(halfW, H / 2, z);
      this.ghRoot.add(mL, mR);
    }
    for (let x = -halfW; x <= halfW + 0.01; x += 2.0) {
      const mF = new THREE.Mesh(mullionV, matAlum); mF.position.set(x, H / 2, halfL);
      const mB = new THREE.Mesh(mullionV, matAlum); mB.position.set(x, H / 2, -halfL);
      this.ghRoot.add(mF, mB);
    }

    // 3 Venlo Roof Bays (exact Z-tilted roof glass + triangular gable glass) + 12 Framed Roof Vents
    const slope = Math.atan2(ridgeH - H, 2.0);
    const roofW = Math.hypot(2.0, ridgeH - H);
    const armMat = new THREE.MeshStandardMaterial({ color: 0x64748b, metalness: 0.85, roughness: 0.25 });

    // Pre-orient roof glass geometry flat in XZ plane so rotation.z tilts accurately along each bay slope!
    const roofPaneGeo = new THREE.PlaneGeometry(roofW, L);
    roofPaneGeo.rotateX(-Math.PI / 2);

    // Triangular gable glass shape for front & back roof gables (zero gap!)
    const gableShape = new THREE.Shape();
    gableShape.moveTo(-2.0, 0);
    gableShape.lineTo(2.0, 0);
    gableShape.lineTo(0, ridgeH - H);
    gableShape.closePath();
    const gableGeo = new THREE.ShapeGeometry(gableShape);

    for (const cx of [-4, 0, 4]) {
      const ridge = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.10, L + 0.1), matAlum);
      ridge.position.set(cx, ridgeH, 0);
      this.ghRoot.add(ridge);

      const pL = new THREE.Mesh(roofPaneGeo, matGlass);
      pL.position.set(cx - 1.0, (H + ridgeH) / 2, 0);
      pL.rotation.z = slope;
      const pR = new THREE.Mesh(roofPaneGeo, matGlass);
      pR.position.set(cx + 1.0, (H + ridgeH) / 2, 0);
      pR.rotation.z = -slope;
      this.ghRoot.add(pL, pR);

      // Front & back gable triangles + aluminum rafter bars
      const gF = new THREE.Mesh(gableGeo, matGlass); gF.position.set(cx, H, halfL);
      const gB = new THREE.Mesh(gableGeo, matGlass); gB.position.set(cx, H, -halfL);
      this.ghRoot.add(gF, gB);
      for (const rz of [-halfL, halfL]) {
        const rafL = new THREE.Mesh(new THREE.BoxGeometry(roofW, 0.06, 0.06), matAlum);
        rafL.position.set(cx - 1.0, (H + ridgeH) / 2, rz); rafL.rotation.z = slope;
        const rafR = new THREE.Mesh(new THREE.BoxGeometry(roofW, 0.06, 0.06), matAlum);
        rafR.position.set(cx + 1.0, (H + ridgeH) / 2, rz); rafR.rotation.z = -slope;
        this.ghRoot.add(rafL, rafR);
      }

      for (const vz of [-4.5, 4.5]) {
        const sashLen = 5.4;
        const leePivot = new THREE.Group();
        leePivot.position.set(cx, ridgeH, vz);
        const leePane = new THREE.Mesh(new THREE.BoxGeometry(1.38, 0.04, sashLen), matVentGlass);
        leePane.position.set(-0.69, -0.36, 0); leePane.rotation.z = slope;
        const leeRimTop = new THREE.Mesh(new THREE.BoxGeometry(1.42, 0.07, 0.06), matAlum);
        leeRimTop.position.set(-0.69, -0.36, sashLen / 2); leeRimTop.rotation.z = slope;
        const leeRimBot = leeRimTop.clone(); leeRimBot.position.z = -sashLen / 2;
        const leeEdge = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.07, sashLen + 0.04), matAlum);
        leeEdge.position.set(-1.32, -0.69, 0); leeEdge.rotation.z = slope;
        leePivot.add(leePane, leeRimTop, leeRimBot, leeEdge);
        this.ghRoot.add(leePivot);
        this.refs.leeVents.push(leePivot);

        const leeArm = new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.022, 1.0, 8), armMat);
        leeArm.position.set(cx - 1.15, H + 0.15, vz); leeArm.rotation.z = -0.35;
        this.ghRoot.add(leeArm);
        this.refs.leeArms.push(leeArm);

        const windPivot = new THREE.Group();
        windPivot.position.set(cx, ridgeH, vz);
        const windPane = new THREE.Mesh(new THREE.BoxGeometry(1.38, 0.04, sashLen), matVentGlass);
        windPane.position.set(0.69, -0.36, 0); windPane.rotation.z = -slope;
        const windRimTop = new THREE.Mesh(new THREE.BoxGeometry(1.42, 0.07, 0.06), matAlum);
        windRimTop.position.set(0.69, -0.36, sashLen / 2); windRimTop.rotation.z = -slope;
        const windRimBot = windRimTop.clone(); windRimBot.position.z = -sashLen / 2;
        const windEdge = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.07, sashLen + 0.04), matAlum);
        windEdge.position.set(1.32, -0.69, 0); windEdge.rotation.z = -slope;
        windPivot.add(windPane, windRimTop, windRimBot, windEdge);
        this.ghRoot.add(windPivot);
        this.refs.windVents.push(windPivot);

        const windArm = new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.022, 1.0, 8), armMat);
        windArm.position.set(cx + 1.15, H + 0.15, vz); windArm.rotation.z = 0.35;
        this.ghRoot.add(windArm);
        this.refs.windArms.push(windArm);
      }
    }

    // Dual-layer pleated screens (high-contrast darker energy & blackout curtains)
    this._buildPleatedScreen("energy", 4.38, W - 0.3, L - 0.3, 0x5c768a, 0.78, 0.45);
    this._buildPleatedScreen("blackout", 4.18, W - 0.3, L - 0.3, 0x0b0f14, 0.96, 0.08);

    // 4 Ebb-and-Flow Rolling Benches + Prominent Heating Pipes + Prominent Fluence LED Fixtures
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

    const benchXs = [-4.4, -2.0, 2.0, 4.4];
    const benchW = 2.05, benchL = 15.2, benchY = 0.78;
    const pipeGeo = new THREE.CylinderGeometry(0.062, 0.062, L - 1.2, 12);
    pipeGeo.rotateX(Math.PI / 2);
    const hangerGeo = new THREE.CylinderGeometry(0.014, 0.014, 1.35, 6);

    benchXs.forEach((bx) => {
      // Dark ebb-and-flow tray + aluminum rim + legs
      const tray = new THREE.Mesh(new THREE.BoxGeometry(benchW, 0.06, benchL), matBenchTray);
      tray.position.set(bx, benchY, 0);
      tray.receiveShadow = true;
      const rim = new THREE.Mesh(new THREE.BoxGeometry(benchW + 0.08, 0.09, benchL + 0.08), matBenchRim);
      rim.position.set(bx, benchY - 0.02, 0);
      this.ghRoot.add(rim, tray);

      for (const lz of [-6.8, -2.2, 2.2, 6.8]) {
        const l1 = new THREE.Mesh(new THREE.BoxGeometry(0.06, benchY, 0.06), matAlum); l1.position.set(bx - 0.85, benchY / 2, lz);
        const l2 = new THREE.Mesh(new THREE.BoxGeometry(0.06, benchY, 0.06), matAlum); l2.position.set(bx + 0.85, benchY / 2, lz);
        this.ghRoot.add(l1, l2);
      }

      // Prominent rail heating pipes along bench sides + central aisle rails
      const pL = new THREE.Mesh(pipeGeo, this.refs.pipeMat); pL.position.set(bx - 0.88, 0.28, 0); pL.castShadow = true;
      const pR = new THREE.Mesh(pipeGeo, this.refs.pipeMat); pR.position.set(bx + 0.88, 0.28, 0); pR.castShadow = true;
      this.ghRoot.add(pL, pR);
      this.refs.pipes.push(pL, pR);

      // Prominent suspended Fluence-style LED fixture + suspension rods + translucent light beam
      const ledHousing = new THREE.Mesh(new THREE.BoxGeometry(0.30, 0.09, benchL - 0.5), matLedBody);
      ledHousing.position.set(bx, 3.25, 0);
      ledHousing.castShadow = true;
      const ledStrip = new THREE.Mesh(new THREE.BoxGeometry(0.24, 0.04, benchL - 0.6), this.refs.ledStripMat);
      ledStrip.position.set(bx, 3.19, 0);
      this.ghRoot.add(ledHousing, ledStrip);
      for (const hz of [-6.0, 0, 6.0]) {
        const rod = new THREE.Mesh(hangerGeo, matAlum);
        rod.position.set(bx, 3.92, hz);
        this.ghRoot.add(rod);
      }
      // Subtle downward grow-light glow plane
      const beam = new THREE.Mesh(new THREE.PlaneGeometry(1.9, benchL - 1.0), this.refs.ledBeamMat);
      beam.rotation.x = -Math.PI / 2;
      beam.position.set(bx, 1.38, 0);
      this.ghRoot.add(beam);
    });

    for (const lz of [-5.5, 0, 5.5]) {
      const pl = new THREE.PointLight(0xf270f7, 0.0, 14, 1.5);
      pl.position.set(0, 3.1, lz);
      this.ghRoot.add(pl);
      this.refs.ledLights.push(pl);
    }
  }

  /**
   * Dynamically rebuild potted DWARF TOMATO layout on the 4 rolling benches
   * whenever planting density (10..45 plants/m2) changes!
   */
  _rebuildDwarfTomatoPots(densityPlantsM2) {
    const bucket = Math.round(densityPlantsM2 / 4) * 4;
    if (bucket === this.currentDensity) return;
    this.currentDensity = bucket;

    while (this.plantsGroup.children.length) this.plantsGroup.remove(this.plantsGroup.children[0]);
    this.refs.plants = [];

    const matPot = new THREE.MeshStandardMaterial({ color: 0x3a4248, roughness: 0.72 });
    const matSoil = new THREE.MeshStandardMaterial({ color: 0x3d2b1f, roughness: 0.95 });
    const matStake = new THREE.MeshStandardMaterial({ color: 0xd4b483, roughness: 0.85 });
    const matStem = new THREE.MeshStandardMaterial({ color: 0x3b7d31, roughness: 0.75 });
    const matLeafSprite = new THREE.MeshStandardMaterial({
      map: this.leafTex, alphaTest: 0.35, transparent: true, side: THREE.DoubleSide, roughness: 0.65,
    });
    this.refs.flowerMat = new THREE.MeshStandardMaterial({ color: 0xfde047, emissive: 0xca8a04, emissiveIntensity: 0.25 });
    this.refs.fruitMat = new THREE.MeshStandardMaterial({ color: 0x4ca638, roughness: 0.25, metalness: 0.05 });

    const potGeo = new THREE.CylinderGeometry(0.11, 0.085, 0.15, 10);
    const soilGeo = new THREE.CircleGeometry(0.105, 10);
    soilGeo.rotateX(-Math.PI / 2);
    const stakeGeo = new THREE.CylinderGeometry(0.005, 0.005, 0.34, 5);
    const stemGeo = new THREE.CylinderGeometry(0.014, 0.022, 0.38, 6);
    stemGeo.translate(0, 0.19, 0);
    const leafCardGeo = new THREE.PlaneGeometry(0.32, 0.34);
    leafCardGeo.translate(0, 0.15, 0);
    const flowerGeo = new THREE.SphereGeometry(0.026, 6, 6);
    const fruitGeo = new THREE.SphereGeometry(0.036, 8, 8);

    // Map official AGC density (20 / 30 / 42 / 56 pots/m2) to columns x rows per bench
    const cols = densityPlantsM2 >= 50 ? 4 : densityPlantsM2 >= 36 ? 4 : densityPlantsM2 >= 26 ? 3 : 2;
    const rows = densityPlantsM2 >= 50 ? 12 : densityPlantsM2 >= 36 ? 10 : densityPlantsM2 >= 26 ? 8 : 6;
    const benchXs = [-4.4, -2.0, 2.0, 4.4];
    const benchY = 0.81;

    benchXs.forEach((bx, bIdx) => {
      for (let c = 0; c < cols; c++) {
        const px = bx + ((c + 0.5) / cols - 0.5) * 1.78;
        for (let r = 0; r < rows; r++) {
          const pz = ((r + 0.5) / rows - 0.5) * 14.2;
          const unit = new THREE.Group();
          unit.position.set(px, benchY, pz);

          // Grey nursery pot + soil + 2 wooden bamboo stakes (matching IDEAS overhead photos!)
          const pot = new THREE.Mesh(potGeo, matPot);
          pot.position.y = 0.075;
          pot.castShadow = true;
          const soil = new THREE.Mesh(soilGeo, matSoil);
          soil.position.y = 0.151;
          const stk1 = new THREE.Mesh(stakeGeo, matStake);
          stk1.position.set(0.06, 0.30, 0.04); stk1.rotation.z = -0.10;
          const stk2 = new THREE.Mesh(stakeGeo, matStake);
          stk2.position.set(-0.06, 0.30, -0.04); stk2.rotation.z = 0.10;
          unit.add(pot, soil, stk1, stk2);

          // Dwarf tomato bushy plant rooted in pot (y = 0.15)
          const plant = new THREE.Group();
          plant.position.y = 0.15;
          const stem = new THREE.Mesh(stemGeo, matStem);
          plant.add(stem);

          // 5 radial arched botanical leaf-sprig cards forming a lush dwarf bush!
          const foliage = new THREE.Group();
          const baseRot = (bIdx * 1.7 + c * 2.1 + r * 0.9);
          for (let k = 0; k < 5; k++) {
            const ang = baseRot + (k * Math.PI * 2) / 5;
            const card = new THREE.Mesh(leafCardGeo, matLeafSprite);
            card.rotation.y = ang;
            card.rotation.x = 0.42 + (k % 2) * 0.22;
            card.position.y = 0.04 + (k % 2) * 0.06;
            card.castShadow = true;
            foliage.add(card);
          }
          // Top crown sprig
          const crown = new THREE.Mesh(leafCardGeo, matLeafSprite);
          crown.scale.set(0.75, 0.75, 0.75);
          crown.position.y = 0.16;
          crown.rotation.y = baseRot + 0.6;
          crown.rotation.x = 0.15;
          foliage.add(crown);
          plant.add(foliage);

          // Yellow star blossoms
          const flowers = new THREE.Group();
          for (let f = 0; f < 3; f++) {
            const fl = new THREE.Mesh(flowerGeo, this.refs.flowerMat);
            const a = baseRot + f * 2.1;
            fl.position.set(Math.cos(a) * 0.11, 0.24 + (f % 2) * 0.06, Math.sin(a) * 0.11);
            flowers.add(fl);
          }
          plant.add(flowers);

          // Dwarf cherry tomato clusters nestled around the bush
          const fruits = new THREE.Group();
          for (let fr = 0; fr < 5; fr++) {
            const a = baseRot + fr * 1.25;
            const tom = new THREE.Mesh(fruitGeo, this.refs.fruitMat);
            tom.position.set(Math.cos(a) * 0.135, 0.14 + (fr % 3) * 0.065, Math.sin(a) * 0.135);
            fruits.add(tom);
          }
          plant.add(fruits);

          unit.add(plant);
          this.plantsGroup.add(unit);
          this.refs.plants.push({ plant, foliage, flowers, fruits });
        }
      }
    });
  }

  _buildPleatedScreen(kind, yPos, spanW, lenL, colorHex, opacity, metalness) {
    const wireMat = new THREE.MeshBasicMaterial({ color: 0x94a3b8, transparent: true, opacity: 0.45 });
    for (const wz of [-6.5, -2.2, 2.2, 6.5]) {
      const wire = new THREE.Mesh(new THREE.BoxGeometry(spanW, 0.012, 0.012), wireMat);
      wire.position.set(0, yPos + 0.02, wz);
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
    } else {
      this.refs.blackoutScreenGroup = pivot;
      this.refs.blackoutDriveBar = bar;
      this.refs.blackoutSpanW = spanW;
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
    this.rainMat = new THREE.PointsMaterial({ color: 0xcbe8ff, size: 0.16, transparent: true, opacity: 0.0 });
    this.scene.add(new THREE.Points(this.rainGeo, this.rainMat));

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
    this.snowMat = new THREE.PointsMaterial({ color: 0xffffff, size: 0.24, transparent: true, opacity: 0.0 });
    this.scene.add(new THREE.Points(this.snowGeo, this.snowMat));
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
    const presets = {
      iso: { pos: [16.5, 9.6, 19.0], target: [0, 1.8, 0] },
      aisle: { pos: [0.0, 1.9, 8.8], target: [0, 1.2, -3.5] },
      plant: { pos: [0.4, 1.65, 3.2], target: [2.0, 1.08, 1.2] },
      roof: { pos: [10.2, 8.6, 10.5], target: [0, 5.0, 0] },
      screen: { pos: [4.2, 3.7, 7.6], target: [-1.0, 4.3, -1.0] },
    };
    const p = presets[name] || presets.iso;
    this.camera.position.set(...p.pos);
    this.controls.target.set(...p.target);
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

    // 4. Dwarf Tomato Bush Growth & Harvest Visual
    const p = simState.growthProgress;
    const scaleH = 0.25 + 0.95 * p;
    const scaleW = 0.28 + 0.95 * Math.pow(p, 0.72);
    const hasFruitsOnPlant = (simState.onPlantFruitKgM2 ?? 0) > 0.02;
    const fruitScale = hasFruitsOnPlant ? Math.min(1.15, Math.max(0.25, (simState.onPlantFruitKgM2 / 1.8))) : 0.0;
    if (this.refs.fruitMat) {
      const ripe = Math.max(0, Math.min(1, (p - 0.42) / 0.36));
      this.refs.fruitMat.color.setHex(0x52b035).lerp(new THREE.Color(0xd92626), ripe);
    }
    for (const pl of this.refs.plants) {
      pl.plant.scale.set(scaleW, scaleH, scaleW);
      pl.flowers.visible = p > 0.24 && p < 0.78;
      pl.fruits.visible = p > 0.34 && hasFruitsOnPlant;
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
    this.scene.fog.density = fogBoost > 0 ? fogBoost : (snow > 0.1 ? 0.011 : 0.0058);

    this.sunLight.intensity = 0.15 + Math.min(1.0, weather.rad / 650.0) * 2.3;
    this.hemiLight.intensity = 0.28 + sunUp * 0.72;
    this.starMat.opacity = Math.max(0, (0.15 - sunUp) * 5.0 * (1.0 - cloud));

    // Drift 3D Clouds
    if (this.refs.cloudMat) {
      const cloudVis = Math.max(0, (cloud - 0.18) * 1.2);
      this.refs.cloudMat.opacity = Math.min(0.88, cloudVis * (0.3 + 0.7 * sunUp));
      this.refs.cloudMat.color.setHex(0xffffff).lerp(new THREE.Color(0x6b7c8a), Math.min(1, cloud * 0.9 + rain * 0.4));
      for (const cg of this.refs.clouds) {
        cg.position.x += (0.5 + weather.wind * 0.25) * dtFrame;
        if (cg.position.x > 38) cg.position.x = -38;
      }
    }

    // Falling 3D Rain Streaks
    this.rainMat.opacity = rain * 0.72;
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
