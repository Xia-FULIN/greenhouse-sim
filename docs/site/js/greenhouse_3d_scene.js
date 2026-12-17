/**
 * Venlo greenhouse | weather-driven HDR light, modular hardware, instanced crops.
 * Reads simulation telemetry without writing back. Metres; Y up, front gable +Z.
 */

import * as THREE from "three";
import { OrbitControls } from "../vendor/OrbitControls.js";
import { GLTFLoader } from "../vendor/GLTFLoader.js";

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
          if (pos >= bytes.length) throw new Error("Truncated HDR scanline");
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
  for (let p = 0; p <= 512; p += 128) {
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
  return { map: mkTex(c, true), normalMap: mkTex(heightToNormal(cb, 1.5)), roughnessMap: mkTex(cr, false) };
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
  return { normalMap: mkTex(heightToNormal(cb, 0.65)), roughnessMap: mkTex(cr) };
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

// Periodic central differences across tile edges (CanvasTexture inverts Y).
function heightToNormal(canvas, strength) {
  const n = canvas.width;
  const ctx = canvas.getContext("2d");
  const h = ctx.getImageData(0, 0, n, n).data;
  const rgb = ctx.createImageData(n, n);
  const at = (x, y) => h[4 * (((y + n) % n) * n + (x + n) % n)];
  for (let y = 0; y < n; y++) {
    for (let x = 0; x < n; x++) {
      const dx = (at(x - 1, y) - at(x + 1, y)) * strength / 255;
      const dy = (at(x, y + 1) - at(x, y - 1)) * strength / 255;
      const scale = 127 / Math.sqrt(1 + dx * dx + dy * dy);
      const p = 4 * (y * n + x);
      rgb.data[p] = 128 + dx * scale;
      rgb.data[p + 1] = 128 + dy * scale;
      rgb.data[p + 2] = 128 + scale;
      rgb.data[p + 3] = 255;
    }
  }
  ctx.putImageData(rgb, 0, 0);
  return canvas;
}

// Shared prefiltered droplet normals; mipmaps suppress distant sparkling.
function condensationTexture() {
  const n = 256;
  const texels = new Uint8Array(n * n * 4);
  let seed = 41;
  const random = () => ((seed = (Math.imul(1664525, seed) + 1013904223) >>> 0) / 4294967296);
  for (let i = 0; i < n * n; i++) {
    texels[4 * i] = texels[4 * i + 1] = 128;
    texels[4 * i + 3] = 255 * random();
  }
  for (let i = 0; i < 740; i++) {
    const cx = random() * n, cy = random() * n;
    const r = 0.9 + 4.2 * random() ** 3;
    for (let y = Math.floor(cy - r); y <= cy + r; y++) {
      for (let x = Math.floor(cx - r); x <= cx + r; x++) {
        const u = (x - cx) / r, v = (y - cy) / r;
        const z2 = 1 - u * u - v * v;
        if (z2 <= 0) continue;
        const j = (((y + n) % n) * n + (x + n) % n) * 4;
        texels[j] = 128 + 125 * u;
        texels[j + 1] = 128 + 125 * v;
        texels[j + 2] = 255 * Math.sqrt(z2);
      }
    }
  }
  const tex = new THREE.DataTexture(texels, n, n);
  tex.generateMipmaps = true;
  tex.minFilter = THREE.LinearMipmapLinearFilter;
  tex.magFilter = THREE.LinearFilter;
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
  tex.needsUpdate = true;
  return tex;
}

const COVER_FINISH = {
  single_glass: { color: 0x83aeb5, haze: 0.085, roughness: 0.076, ior: 1.52, surfaces: 2 },
  double_glass: { color: 0x719aa7, haze: 0.135, roughness: 0.104, ior: 1.52, surfaces: 4 },
  poly_film:    { color: 0xd1dcd8, haze: 0.30, roughness: 0.36, ior: 1.46, surfaces: 2 },
  pc_sheet:     { color: 0xb9d0d7, haze: 0.37, roughness: 0.29, ior: 1.58, surfaces: 4 },
};

function createGlazing(cfg, isRoof, drops, wetness, horizon) {
  const finish = COVER_FINISH[cfg.coverMaterial] || COVER_FINISH.single_glass;
  const wash = isRoof ? (cfg.whitewashPct || 0) / 60 : 0;
  const ar = cfg.arCoating === "double" ? 1 : cfg.arCoating === "single" ? 0.5 : 0;
  // Accumulate normal-incidence reflectance without additional glass shells
  // and their depth-sorting cost. Three computes the dielectric specular lobe.
  const f0 = ((finish.ior - 1) / (finish.ior + 1)) ** 2 * (1 - 0.58 * ar);
  const reflectance = 1 - (1 - f0) ** finish.surfaces;
  const mat = new THREE.MeshPhysicalMaterial({
    color: new THREE.Color(finish.color).lerp(new THREE.Color(0xf0f4ec), wash * 0.92),
    transparent: true, opacity: finish.haze + reflectance + wash * 0.42,
    roughness: finish.roughness + wash * 0.42, metalness: 0, ior: finish.ior,
    specularIntensity: (1 - ar * 0.45) * (1 - wash * 0.6),
    specularColor: ar ? 0xb3efeb : 0xffffff,
    envMapIntensity: 1.45, side: THREE.DoubleSide, depthWrite: false,
  });
  mat.forceSinglePass = true;
  mat.onBeforeCompile = (shader) => {
    Object.assign(shader.uniforms, horizon);
    shader.uniforms.uWet = wetness;
    shader.uniforms.uDrops = { value: drops };
    shader.uniforms.uWash = { value: wash };
    shader.uniforms.uCover = { value: new THREE.Vector3(
      cfg.coverMaterial === "pc_sheet" ? 1 : 0, cfg.coverMaterial === "poly_film" ? 1 : 0, ar
    ) };
    shader.vertexShader = "varying vec3 vPane;\n" + shader.vertexShader.replace(
      "#include <project_vertex>", `
        #include <project_vertex>
        vec4 pane = vec4(transformed, 1.);
        #ifdef USE_INSTANCING
          pane = instanceMatrix * pane;
        #endif
        vPane = (modelMatrix * pane).xyz;
      `
    );
    shader.fragmentShader = `
      varying vec3 vPane;
      uniform float uWet, uWash;
      uniform vec3 uCover;
      uniform sampler2D uDrops, uSky;
      uniform vec3 uSkyTint;
      uniform float uYaw;
    ` + shader.fragmentShader.replace("#include <normal_fragment_maps>", `
      #include <normal_fragment_maps>
      vec2 paneUV = vec2(vPane.x + vPane.z, vPane.y + vPane.x * 0.6 - vPane.z * 0.6);
      vec4 beads = texture2D(uDrops, paneUV * 1.85);
      float wet = uWet * (1. - 0.7 * uCover.y);
      float ribs = (vPane.x + vPane.z) * 26.;
      float flute = cos(ribs * 6.28318) * uCover.x * (1. - smoothstep(0.23, 0.55, fwidth(ribs)));
      float ripple = sin(22. * paneUV.y + sin(paneUV.x * 5.)) * uCover.y;
      vec3 delta = vec3((beads.rg - 0.5) * wet * 0.56 + vec2(flute, ripple) * 0.045, 0.);
      normal = normalize(normal + delta);
      roughnessFactor = clamp(roughnessFactor + wet * (0.13 - beads.b * 0.18) + 0.036 * flute, 0.045, 0.94);
      diffuseColor.rgb *= 1. + flute * 0.095 + ripple * 0.024 + uWash * 0.14 * (beads.a - 0.5);
    `).replace("#include <opaque_fragment>", `
      float cosine = clamp(abs(dot(normal, normalize(vViewPosition))), 0., 1.);
      float grazing = pow(1. - cosine, 5.);
      float baseAlpha = opacity + wet * (0.06 + 0.24 * beads.b) + flute * 0.045;
      diffuseColor.a = mix(min(0.91, baseAlpha), 0.95, grazing);
      // The HDR probe provides lighting. Match the sharp reflection to the
      // visible regional panorama, including its heading and time of day.
      vec3 r = inverseTransformDirection(reflect(-normalize(vViewPosition), normal), viewMatrix);
      vec2 envUv = vec2(0.5 + atan(r.z, r.x) / 6.283185 - uYaw, 0.5 + asin(clamp(r.y, -1., 1.)) / 3.141593);
      vec3 horizon = texture2D(uSky, envUv, 4. * roughnessFactor).rgb * uSkyTint;
      float mirror = (0.24 + 0.52 * grazing) * (1. - uCover.z * 0.45) * (1. - roughnessFactor);
      outgoingLight = mix(outgoingLight, horizon, mirror) + totalSpecular * (1. - diffuseColor.a);
      #include <opaque_fragment>
    `);
  };
  mat.customProgramCacheKey = () => "venlo-cover-v2";
  return mat;
}

function createContactAOTexture() {
  // Soft rectangular footprint follows the long bench edges and foundation.
  const n = 128;
  const pixels = new Uint8Array(n * n * 4);
  for (let i = 0; i < n * n; i++) {
    const x = Math.abs((i % n + 0.5) * 2 / n - 1);
    const y = Math.abs((Math.floor(i / n) + 0.5) * 2 / n - 1);
    const edge = Math.hypot(Math.max(x - 0.66, 0), Math.max(y - 0.66, 0));
    pixels[4 * i] = 7; pixels[4 * i + 1] = 10; pixels[4 * i + 2] = 13;
    pixels[4 * i + 3] = 255 * (1 - THREE.MathUtils.smoothstep(edge, 0, 0.34));
  }
  const texture = new THREE.DataTexture(pixels, n, n);
  texture.minFilter = texture.magFilter = THREE.LinearFilter;
  texture.needsUpdate = true;
  return texture;
}

const REGION_GROUND = {
  wageningen: 0x869969, beijing: 0xa89f78, shanghai: 0x84947a,
  kunming: 0x869e6a, almeria: 0xc2a274, leamington: 0x9aa466,
};

// One indexed prototype per viewing distance; no leaf cards, per-plant materials or runtime textures.
// Coordinates are in metres relative to the substrate. Organ IDs: -1 hardware, 0 stem,
// 1 blade, 2 blossom, 3 truss, 4+cohort berry, 5 cucumber, 6 attached calyx.
// anatomy.x tags an organ; anatomy.y sets the rank of a berry/pedicel on its truss.
function createCropPrototype(spec, detail) {
  const { lettuce, vine, cucumber, radius: R, height: H, socket, top, tiny, opening } = spec;
  const near = detail === 2, far = detail === 0;
  const V = THREE.Vector3, { sin, cos, PI } = Math, tau = 2 * PI, golden = 2.399963;
  const origin = new V(), up = new V(0, 1, 0);
  const pos = [], color = [], index = [], data = [], anchor = [], anatomy = [];
  const rgb = new THREE.Color();
  const radial = (a, r, y, w = 0) => new V(cos(a)*r - sin(a)*w, y, sin(a)*r + cos(a)*w);
  const plant = (a, r, h, w = 0) => radial(a, r * R, h * H, w * R);
  function vertex(p, col, kind, light = 1, u = 0, v = 0, base = origin, tag = 0, rank = 0) {
    if (kind >= 0) {
      // Reserve a radial margin for the GPU wind and changing crown size.
      const k = Math.min(1, R * 0.967 / (Math.hypot(p.x, p.z) || 1e-7));
      pos.push(p.x * k, Math.max(0, Math.min(H, p.y)), p.z * k);
    } else pos.push(p.x, p.y, p.z);
    rgb.setHex(col);
    color.push(rgb.r * light, rgb.g * light, rgb.b * light);
    data.push(kind, u, v);
    anchor.push(base.x, base.y, base.z);
    anatomy.push(tag,rank);
    return pos.length / 3 - 1;
  }
  function grid(n, m, add, wrap = false) {
    const start = pos.length / 3, stride = wrap ? m : m + 1;
    for (let i = 0; i <= n; i++) {
      for (let j = 0; j < stride; j++) {
        add(i / n, j / m, i, j);
        if (i === n || j === m) continue;
        const a = start + i * stride + j, b = start + i * stride + (j + 1) % stride;
        index.push(a, a + stride, b, b, a + stride, b + stride);
      }
    }
  }
  function tube(points, r0, r1, col = 0x629341, kind = 0, sides = near ? 5 : 3, base = origin, tag = 0, rank = 0) {
    const dir = points.at(-1).clone().sub(points[0]).normalize();
    const x = new V().crossVectors(dir, Math.abs(dir.z) > 0.9 ? up : new V(0, 0, 1)).normalize();
    const z = new V().crossVectors(x, dir);
    grid(points.length - 1, sides, (t, u, i) => {
      const r = r0 + (r1 - r0) * t;
      vertex(points[i].clone().addScaledVector(x, r*cos(tau*u)).addScaledVector(z, r*sin(tau*u)), col, kind, 0.82 + 0.26*t, 0, t, base, tag, rank);
    }, true);
  }
  function profile(rings, sides, kind = -1, center = origin, pivot = origin, bend = 0, tag = 0, rank = 0) {
    grid(rings.length - 1, sides, (t, u, i) => {
      const [y, r, col, light = 1] = rings[i];
      const p = radial(tau*u, r, y).add(center);
      p.x += bend * sin(PI*t);
      vertex(p, col, kind, light, u, t, pivot, tag, rank);
    }, true);
  }
  // The footprint, including the rolled rim, never exceeds its grid cell.
  if (lettuce) {
    const r = opening*.89;
    profile([[-.029,r*.76,0x39352d],[-.005,r*.88,0x786759],[-.004,r,0x46524a],
      [-.003,r*.97,0x58514a],[-.002,r*.74,0x766446],[0,.001,0x4b3d27]],near ? 12 : far && tiny ? 4 : 8);
  }
  if (far && tiny && !vine) {
    // At very large plant counts retain every root, using a folded, faceted
    // crown only outside the two near-field budgets. No alpha or billboard.
    if (!lettuce) profile([[-socket,R*.60,0x574334],[0,R*.85,0x8c7865]],3);
    const n = lettuce ? 8 : 6;
    const foot = vertex(origin,lettuce ? 0x407432 : 0x24582b,1);
    const heart = vertex(plant(0,0,.94),lettuce ? 0xc5db6a : 0x74a63a,1);
    for (let i = 0; i < n; i++) {
      const j = vertex(plant(i*tau/n,.95,.49+.14*sin(i*2.5)),lettuce ? 0x8ab944 : 0x477e38,1);
      const next = heart + 1 + (i + 1)%n;
      index.push(foot,j,next,heart,next,j);
    }
  } else {
    if (!lettuce && !vine) {
      const r = Math.min(0.074, R * 0.9), rim = 0x918371;
      const rings = [[-socket, r*.69, 0x423c36], [-0.002, r*.91, 0x796b5e]];
      if (near) rings.splice(1, 0, [-socket*.91, r*.75, 0x716455], [-.015, r*.89, 0x908271],
        [-.012, r*.96, 0x564b44], [-.006, r, rim], [-.001, r, rim]);
      rings.push([0, r*.86, 0x473a2f], [0, r*.004, 0x281c14]);
      profile(far ? [rings[0], rings[1], rings.at(-1)] : rings, near ? 20 : far ? 4 : 9);
      if (near) {
        // A short drip stake and microtube stay entirely within the pot.
        // AGC #4 used drip irrigation; the common feed line belongs to the bench.
        const feed = .63, stake = radial(feed,r*.54,0);
        const head = radial(feed,r*.54,.018);
        tube([stake,head,radial(feed,r*.72,.018),radial(feed,r*.80,.012)],.0021,.0017,0x38433d,-1,5);
        for (let i = 1; i < 19; i++) {
          const p = radial(golden*i, r*.81*Math.sqrt(i/19), .0004);
          const col = i%5 ? 0x725036 : 0xd3c6b0;
          profile([[0,.0028,col],[.002,.0003,col]], 3, -1, p);
        }
      }
      if (!far) for (let i = 0; i < 3; i++) {
        const a = i*tau/3;
        tube([radial(a,r*.45,-.005),radial(a,r*.64,H*.83)],.0016,.0013,0xc1a16e,-2,3);
      }
    } else if (vine) {
      // Wrapped rockwool cube, exposed mineral cap and high-wire twine.
      const plugR = Math.min(.078,R*.92);
      profile([[-.072,plugR,0xb2c2b5],[-.011,plugR,0xdfe8dc],[-.009,plugR*.95,0xd5be77],[0,.001,0x918457]], 4);
      tube([origin, new V(0,top,0)], .0021, .0021, 0xdacaa7, -1, 3);
    }

    if (lettuce) {
      tube([origin,new V(R*.013,H*.08,0),new V(0,H*.14,0)],Math.min(.007,R*.17),Math.min(.004,R*.10),0x91aa57,0,far ? 3 : 5);
      // Spiral butterhead: open outer skirt, overlapping cupped leaves, folded lime heart.
      const n = near ? 21 : far ? 8 : 15;
      for (let i = 0; i < n; i++) {
        const age = i / (n - 1), a = i*golden + .19*sin(i*1.72);
        const tag = i+1;
        const col = age < .23 ? 0x5b983e : age < .51 ? 0x83bb43 : age < .8 ? 0xabcd4e : 0xb9d25f;
        const h = .27 + .64 * sin(1.94*age) + .042*cos(i*3.5);
        const reach = .92 - .57*age;
        const arc = .22 + .38*age;
        grid(near ? 10 : far ? 2 : 5, near ? 10 : far ? 2 : 4, (t, s) => {
          const u = 1 - 2*s, edge = u*u, vein = sin(PI*t);
          const scallop = sin(9*t + 14*u + i) * cos(18*t - 5*u + a);
          const ripple = (.45 + .55*edge) * t * scallop;
          const belly = sin(t*(1.36 + 1.56*age)) * reach;
          const r = (.032 + belly + arc*vein*.56) * (1 - .34*edge) + .061*ripple;
          const side = u * (.023 + (.62 - .34*age)*Math.pow(sin(t*2.54),.61)) * (1 + .20*ripple);
          const y = t * (h - .084*edge + .038*ripple) + .05*edge*vein + .088*age*sin(t*PI);
          vertex(plant(a, r, y, side), col, 1, .49 + .48*t + .10*scallop + .07*cos(i*2.05), u, t, origin, tag);
        });
      }
    } else {
      const nodes = vine ? 16 : 11;
      const stalk = h => plant(vine ? h*27 : h*6, sin(h*PI) * (vine ? .067 : .128), h);
      const stemR = vine ? .0073 : .0041;
      const stem = [origin];
      for (let i = 0; i < nodes; i++) stem.push(stalk(.135 + .795*i/(nodes - 1)));
      stem.push(stalk(.991));
      tube(far ? [origin, stem.at(-1)] : stem, stemR, stemR*.43, 0x678934, 0, near ? 7 : 3);

      // A raised midrib divides the paired blade facets. Cucumber margins have five
      // palmate lobes; the tomato rachis carries 2-3 opposing pairs plus a terminal leaflet.
      function leaf(base, a, length, width, slope, col, light, palm = false, simple = false, tag = 1) {
        const rows = simple ? 2 : near ? (palm ? 14 : 7) : (palm ? 7 : 3);
        const ribs = simple ? 1 : near ? (palm ? 8 : 4) : (palm ? 4 : 2);
        grid(rows, ribs, (t,s) => {
          const u = 1 - s*2, ab = Math.abs(u), edge = u*u;
          const lobes = palm ? .22*cos(5*PI*t + .18) + .052*cos(13*PI*t) : .18*sin(7*PI*t + a);
          const taper = Math.pow(Math.max(0,sin(PI*t)), palm ? .50 : .69);
          const w = width * (.038 + taper*(1 + lobes*edge)*(palm ? 1.13 - .42*t : 1));
          const r = length*(t - (palm ? .22*edge*taper : 0));
          const y = length*(.18*sin(PI*t) + slope*t - .16*t*t + .08*ab*taper + .052*u*sin(a + t*3));
          const v = radial(a,r,y,u*w + length*.041*sin(a*2.3)*t*t).add(base);
          vertex(v,col,1,light*(.79 + .21*t + .1*ab + lobes*.28),u,t,base,tag);
        });
      }
      for (let k = 0; k < nodes; k++) {
        if (far && !vine && k%4 === 2) continue;
        const a = k*golden + .22*sin(k*8.3), f = k/(nodes-1);
        const originNode = far ? new V(0,stem[k+1].y,0) : stem[k+1];
        const spread = (.974 + .06*sin(k*4.52))*(1 - .29*f*f);
        const col = f < .32 ? 0x30672e : f < .76 ? 0x448236 : 0x6aa437;
        const light = .89 + .25*f + .12*sin(k*1.4);
        const slope = -.05 + .46*f + .12*sin(k*4.22);
        if (far) {
          leaf(originNode,a,spread*R,.51*R,slope,col,light,cucumber,true,5*k+1);
          continue;
        }
        const joint = t => originNode.clone().add(radial(a, t*spread*R,
          R*(t*slope*.94 + sin(t*PI)*.1 - .15*t*t)));
        if (cucumber) {
          const p = joint(.25);
          tube([originNode, joint(.12), p], .0048, .0032);
          leaf(p,a,.78*spread*R,.55*spread*R,slope-.17,col,light,true,false,5*k+1);
          if (near && k%2 === 0) {
            // A tapering tendril springs from the leaf axil.
            const curl = [originNode];
            for (let i = 1; i <= 17; i++) {
              curl.push(plant(a+1.05,.25*i/17, .024*i/17 + .017*sin(i*.84), .04*cos(i*.84)).add(originNode));
            }
            tube(curl,.0018,.0005,0x9dbd52,0,3);
          }
        } else {
          const pairs = near ? 2 : 1;
          const twig = [originNode];
          for (let i = 0; i < pairs; i++) {
            const p = joint(.15 + .43*i/pairs);
            twig.push(p);
            for (const side of [-1,1]) {
              const d = spread * R * (.565 - i*.056);
              leaf(p, a + side*(1.13 - i*.13 + .17*sin(k*1.63)), d, d*.49, slope-.24, col, light, false, !near,5*k+2*i+(side===1 ? 2 : 1));
            }
          }
          twig.push(joint(.525));
          tube(twig,stemR*.67,stemR*.24);
          leaf(twig.at(-1),a,.50*spread*R,.235*spread*R,slope-.29,col,light,false,!near,5*k+5);
        }
      }

      // Dwarf tomato's short axillary shoots branch out before turning skyward.
      if (!vine && !far) {
        for (let i = 0; i < 3; i++) {
          const a = .61 + i*tau/3, node = stem[i+2], tip = plant(a,.49,.59+i*.085);
          const bend = plant(a,.33,.36+i*.098);
          tube([node,bend,tip],.0033,.0015);
          for (let k = 0; k < 4; k++) {
            const p = bend.clone().lerp(tip,k/3);
            const bearing = a + (k%2 ? -1 : 1)*1.16;
            leaf(p,bearing,.51*R,.22*R,.32-.09*k,0x4d8c39,.94+.045*k,false,!near,56+4*i+k);
          }
        }
      }
      function star(p, a, radius, kind, col, base = origin, tag = 0, rank = 0) {
        const center = vertex(p, col, kind, 1, 0, 0, base, tag, rank);
        for (let j = 0; j < 10; j++) {
          const theta = j * PI / 5, r = radius * (j%2 ? .37 : 1);
          const petal = kind === 2 ? radial(a, r*.33, r*cos(theta), r*sin(theta)) : radial(theta, r, -r*.32);
          vertex(petal.add(p), col, kind, j%2 ? .74 : 1.2, 0, 0, base, tag, rank);
          index.push(center, center + j + 1, center + (j + 1)%10 + 1);
        }
      }
      const trusses = vine ? 4 : 3;
      for (let i = 0; i < trusses; i++) {
        if (far && i%2 && !(vine && !cucumber && i===3)) continue;
        const k = vine ? 5 + i*3 : 3 + i*2;
        const node = far ? new V(0,stem[k+1].y,0) : stem[k+1], a = k*golden - 1.05, truss=i+1;
        const fork = node.clone().add(plant(a,.52,.024));
        if (!far) tube([node,fork],stemR*.65,stemR*.45,0x67942d,3,3,origin,100+truss,0);
        if (cucumber) {
          const p = fork.clone().add(plant(a,.11,-.02));
          tube(far ? [node,p] : [fork,p],.0037,.0035,0x64873b,3,3,p,truss,i);
          const len = Math.min(.30,H*.184)*(.98 - .08*i), r = Math.min(.025, R*.17);
          const rind = 0x257039;
          const rings = [[-len,.001,0x99a941],[-len*.92,r*.88,rind],[-len*.12,r*.85,0x19542b],[0,.003,0x618c38]];
          if (near) rings.splice(2,0,[-len*.76,r*.99,rind],[-len*.49,r,0x1c6a38],[-len*.22,r*.95,0x23552e]);
          profile(rings,near ? 11 : far ? 4 : 6,5,p,p,.017,truss,i);
          if (near) star(p.clone().add(new V(0,-len,0)),a,.009,6,0xd9aa46,p,truss,i);
        } else {
          const count = far ? 1 : near ? (vine ? 6 : 4) : 3;
          const berryR = Math.min(vine ? .022 : .016,R*.153,H*.04);
          let prev = fork;
          for (let j = 0; j < count; j++) {
            const r = berryR*(1-.048*j);
            const join = fork.clone().add(radial(a,.35*j*berryR,-1.02*j*berryR));
            const side = (j%2 ? 1 : -1) * 1.27*berryR;
            const p = join.clone().add(radial(a,.74*berryR,-.94*berryR,side));
            const tag=10*truss+j, rank=j;
            if (!far) {
              if (j) tube([prev,join],.0019,.0013,0x6f8934,3,3,origin,100+truss,0);
              tube([join,p],.0016,.0012,0x6f8934,3,3,p,tag,rank);
            }
            if (far) {
              // A tapered peduncle connects even the coarsest fruit cluster.
              const b = vertex(node,0x72923b,3,1,0,0,p,tag,rank);
              vertex(p.clone().add(radial(a,0,0,r*.32)),0x72923b,3,1,0,0,p,tag,rank);
              vertex(p.clone().add(radial(a,0,0,-r*.32)),0x72923b,3,1,0,0,p,tag,rank);
              index.push(b,b+1,b+2);
            }
            prev = join;
            const rings = [[-1.92*r,.001,0xffffff,.74],[-r,r,0xffffff,1],[0,.001,0xffffff,.94]];
            if (!near && (!far || vine)) rings.splice(1,1,[-1.56*r,.8*r,0xffffff,.91],[-.43*r,.87*r,0xffffff,1]);
            if (near) {
              rings.splice(2,0,[-.41*r,.84*r,0xffffff,1.12],[-.10*r,.48*r,0xffedcd,.94]);
              rings.splice(1,0,[-1.61*r,.75*r,0xffffff,.90]);
            }
            profile(rings,near ? 10 : far ? 3 : 5,4 + .115*i + .058*j,p,p,0,tag,rank);
            if (near) star(p,a,.78*r,6,0x67872e,p,tag,rank);
          }
        }
      }
      if (!far) {
        const node = stem[nodes-1], fork = node.clone().add(plant(1.1,.27,.038));
        tube([node,fork],.0027,.0016,0x94ac3c,2);
        for (let i = 0; i < (near ? 5 : 2); i++) {
          const a = i*1.52 + .47, p = fork.clone().add(plant(a,.26,.04*cos(a)));
          const size = Math.min(R*.185, cucumber ? .027 : .019);
          tube([fork,p],.0018,.001,0x8b9a31,2,3);
          star(p,a,size,2,0xffd22b);
          if (near) tube([p,p.clone().add(radial(a,.64*size,.001))],.27*size,.13*size,0xf59314,2);
        }
      }
    }
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute("position",new THREE.Float32BufferAttribute(pos,3));
  geo.setAttribute("color",new THREE.Float32BufferAttribute(color,3));
  geo.setAttribute("botany",new THREE.Float32BufferAttribute(data,3));
  geo.setAttribute("organPivot",new THREE.Float32BufferAttribute(anchor,3));
  geo.setAttribute("anatomy",new THREE.Float32BufferAttribute(anatomy,2));
  geo.setIndex(index);
  geo.computeVertexNormals();
  return geo;
}

// Use the same deformation in the sun depth pass. Growth is a uniform change, never a
// per-frame rewrite of tens of thousands of instance matrices. Hardware stays fixed.
function cropShaders(mat, uniforms, depth) {
  mat.customProgramCacheKey = () => depth ? "gh-crop-depth-4" : "gh-crop-leaf-4";
  mat.onBeforeCompile = shader => {
    Object.assign(shader.uniforms,uniforms);
    shader.vertexShader = `
      attribute vec3 botany;
      attribute vec3 organPivot;
      attribute vec2 anatomy;
      uniform vec4 uCropScale, uCropTime, uCropStyle;
      varying vec3 vOrgan;
    ` + shader.vertexShader.replace("#include <begin_vertex>", `
      #include <begin_vertex>
      vOrgan = botany;
      float kind = botany.x;
      if (kind < -1.5 && uCropScale.z <= .18) transformed = vec3(0.);
      // Clear every living organ, in both the color and shadow passes,
      // without disturbing plugs, pots, stakes or trellis (negative IDs).
      if (kind >= 0. && uCropScale.y == 0.) {
        transformed = vec3(0.);
      } else if (kind >= 0.) {
        vec2 site = instanceMatrix[3].xz;
        float seed = fract(dot(site,vec2(2.891,1.577)) + instanceMatrix[0].x);
        float phase = dot(site,vec2(1.31,1.04)) + seed*2.;
        float span = uCropScale.x * (.917 + .083*seed);
        float rise = uCropScale.y * (.872 + .128*fract(seed*3.72));
        float organ = fract(sin(11.23 * anatomy.x + seed*53.1)*1421.3);
        float attitude = fract(sin(7.32 * anatomy.x + seed*29.8)*1572.7);
        float fruitTone = organ;
        float setMask = 1.;
        if (kind >= 3. && anatomy.x > 0.) {
          float stalkOnly=step(100.,anatomy.x);
          if (uCropStyle.x > .5) {
            float truss=stalkOnly>.5 ? anatomy.x-100. : floor(anatomy.x*.1);
            // AGC #2 picked whole trusses. Keep the youngest cluster and
            // bias low-load states toward removing lower mature clusters.
            float pickThreshold=.11+.21*(4.-truss)+.17*fract(sin(8.3*truss+seed*34.2)*1271.2);
            setMask=truss>=4. ? 1. : step(pickThreshold,.28+.72*uCropStyle.z);
          }
          if (stalkOnly < .5) {
            float setLimit=uCropStyle.y > .5 ? 1.65+2.25*organ : 2.25+2.85*organ;
            setMask*=step(anatomy.y,setLimit);
          }
        }
        if (kind == 1. && anatomy.x > 0.) {
          vec3 limb = position-organPivot;
          float turnLeaf=(organ-.5)*.63;
          limb.xz=mat2(cos(turnLeaf),sin(turnLeaf),-sin(turnLeaf),cos(turnLeaf))*limb.xz;
          limb.xz*=.76+.24*attitude;
          limb.y=limb.y*(.84+.16*organ)+length(limb.xz)*(.21*attitude-.08);
          transformed=organPivot+limb;
        }
        if (kind >= 4.) {
          float ripeningProgress = uCropScale.z - .55*(kind-4.) + .1*(seed-.5);
          float berrySize = uCropStyle.x > .5
            ? mix(.45,1.,smoothstep(.28,.68,ripeningProgress))
            : uCropScale.w;
          float organSize=(.82+.18*organ)*berrySize;
          vec3 offset=(position-organPivot)*organSize;
          offset.y*=min(2.1,span/max(.001,rise));
          transformed=organPivot+offset;
        }
        transformed.y=clamp(transformed.y,0.,1./uCropTime.w);
        // Clamp only crop geometry, not twine or the hardware plug. The cell
        // budget also reserves space for flexion when the wind is animated.
        transformed.xz *= min(1.,.970*uCropStyle.w/max(.0001,length(transformed.xz)));
        float turn=(seed-.5)*.97*transformed.y*uCropTime.w;
        transformed.xz=mat2(cos(turn),sin(turn),-sin(turn),cos(turn))*transformed.xz;
        transformed.xz*=span;
        transformed.y*=rise;
        float flex=clamp(transformed.y*uCropTime.w,0.,1.);
        float sway=uCropTime.x+phase;
        vec2 gust=vec2(sin(sway+flex),.48*cos(sway*1.43));
        transformed.xz+=gust*(uCropTime.y*flex*uCropScale.x);
        if ((kind > 1.5 && kind < 2.5 && uCropTime.z == 0.) ||
            (kind > 2.5 && (uCropScale.w == 0. || setMask == 0.))) transformed=vec3(0.);
        #ifdef USE_COLOR
          if (kind > 3.99 && kind < 4.99) {
            float ripe = smoothstep(.32,.71,uCropScale.z - .74*(kind-4.) + .18*(seed-.5) + .11*(fruitTone-.5));
            vec3 amber = vec3(1.,.29,.013);
            vColor.rgb *= mix(mix(vec3(.19,.43,.035),amber,smoothstep(0.,.53,ripe)),
              vec3(.78,.027,.009),smoothstep(.48,.97,ripe));
          } else if (kind == 1.) {
            vColor.rgb *= vec3(.80 + .32*seed,.89 + .24*seed,1.03 - .16*seed) * (.92 + .15*organ);
          }
        #endif
      }
    `);
    if (depth) return;
    shader.fragmentShader = "varying vec3 vOrgan;\n" + shader.fragmentShader
      .replace("#include <color_fragment>", `
        #include <color_fragment>
        if (abs(vOrgan.x-5.) < .01) {
          float streak = sin(vOrgan.y*56.55 + .32*cos(vOrgan.z*15.));
          diffuseColor.rgb *= 1. + (.11+.2*max(0.,.7-vOrgan.z))*streak;
        }
        if (abs(vOrgan.x-1.) < .1) {
          // A central raised vein and fine oblique branches, filtered out at distance.
          float x = abs(vOrgan.y), t = vOrgan.z;
          float pattern = 6.*t - 1.95*x + .42*x*x;
          float vein = 1.-smoothstep(.0,.066,x);
          float side = 1.-smoothstep(.0,.085,abs(fract(pattern)-.5));
          float fade = 1.-smoothstep(.16,.60,fwidth(pattern));
          diffuseColor.rgb += (.26*vein + .10*side) * fade * (1.-.68*t) * vec3(.54,.76,.17);
        }
      `)
      .replace("#include <roughnessmap_fragment>", `
        #include <roughnessmap_fragment>
        if (vOrgan.x > 3.99 && vOrgan.x < 5.1) roughnessFactor = .31;
      `)
      .replace("#include <opaque_fragment>", `
        if (abs(vOrgan.x-1.) < .1) {
          vec3 view = normalize(vViewPosition);
          float rim = 1. - saturate(dot(normal,view));
          outgoingLight += reflectedLight.indirectDiffuse * (.22*rim*rim);
          #if NUM_DIR_LIGHTS > 0
            vec3 lightDir = directionalLights[0].direction;
            float through = saturate(-dot(normal,lightDir));
            float scatter = through * (.045 + .135*pow(saturate(-dot(view,lightDir)),3.));
            outgoingLight += diffuseColor.rgb * vec3(1.28,1.,.48) * directionalLights[0].color * scatter;
          #endif
        }
        #include <opaque_fragment>
      `);
  };
  return mat;
}

// A continuous-looking, perforated board covers the hydroponic support tray.
// Styled after drilled float panels (Cornell CEA, Hydroponic Lettuce Handbook,
// chapter 4), not a claim that this replaces the AGC #3 NFT hydraulics.
function addLettuceDeck(group, beds, benchW, benchL, benchZ, tray, base, opening) {
  const spanX = benchW*.5 - .027, spanZ = benchL*.5 - .036;
  const y = base - .003, underside = y - .026;
  const n = 16, d = 2*Math.PI/n;
  const verts = [], colors = [], ix = [];
  const pale = new THREE.Color(0xe5e9e2), lining = new THREE.Color(0xa1aca0);
  function put(x,h,z,co,light=1) {
    const i = verts.length/3;
    verts.push(x,h,z);
    colors.push(co.r*light,co.g*light,co.b*light);
    return i;
  }
  function join(a,b,c,e) { ix.push(a,b,c,a,c,e); }
  function skirt(ax,az,bx,bz) {
    const first=put(ax,y,az,pale);
    put(bx,y,bz,pale);
    put(bx,underside,bz,lining);
    put(ax,underside,az,lining);
    join(first,first+1,first+2,first+3);
  }
  for (const bed of beds) {
    const { x:bx, cols:bedCols, rows:bedRows } = bed;
    const x0=bx-spanX, x1=bx+spanX, z0=benchZ-spanZ, z1=benchZ+spanZ;
    // Separating the side wall from the deck face retains a crisp foam edge.
    skirt(x0,z0,x1,z0); skirt(x1,z0,x1,z1); skirt(x1,z1,x0,z1); skirt(x0,z1,x0,z0);
    for (let c=0; c<bedCols.length; c++) {
      const x=bedCols[c], left=c ? (bedCols[c-1]+x)*.5 : x0;
      const right=c+1<bedCols.length ? (bedCols[c+1]+x)*.5 : x1;
      for (let r=0; r<bedRows.length; r++) {
        const z=bedRows[r], near=r ? (bedRows[r-1]+z)*.5 : z0;
        const far=r+1<bedRows.length ? (bedRows[r+1]+z)*.5 : z1;
        const start=verts.length/3;
        // The outer ring follows the exact cell perimeter. Corner directions
        // are interpolated into equal quarter-arcs so uneven margins still tile.
        for (let k=0; k<n; k++) {
          const q=Math.floor(k/4), s=(k%4)/4;
          const ox=q===0 ? right : q===1 ? right+(left-right)*s : q===2 ? left : left+(right-left)*s;
          const oz=q===0 ? near+(far-near)*s : q===1 ? far : q===2 ? far+(near-far)*s : near;
          const angle=(k-2)*d;
          const hx=x+opening*Math.cos(angle), hz=z+opening*Math.sin(angle);
          put(ox,y,oz,pale);
          put(hx,y,hz,pale,.96);
          // Separate normals keep the face flat instead of rounding every hole.
          put(hx,y,hz,lining,.91);
          put(hx,underside,hz,lining,.49);
        }
        for(let k=0;k<n;k++) {
          const a=start+4*k, b=start+4*((k+1)%n);
          join(a,a+1,b+1,b);
          join(a+2,a+3,b+3,b+2);
        }
      }
    }
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute("position",new THREE.Float32BufferAttribute(verts,3));
  geo.setAttribute("color",new THREE.Float32BufferAttribute(colors,3));
  geo.setIndex(ix);
  geo.computeVertexNormals();
  const deck=new THREE.Mesh(geo,new THREE.MeshStandardMaterial({
    side:THREE.DoubleSide, vertexColors:true, roughness:.76, metalness:.0, envMapIntensity:.46
  }));
  deck.name="Butterhead · perforated planting board";
  deck.receiveShadow=true;
  group.add(deck);

  // Basin walls sit entirely beneath the deck. No solid cover or top surfaces
  // cross the openings; the dark channel floor is well below the seated plugs.
  const basin=new THREE.BoxGeometry(2*spanX,.033,2*spanZ);
  const floor=new THREE.InstancedMesh(basin,new THREE.MeshStandardMaterial({
    color:0x77898b, roughness:.64, metalness:.04
  }),beds.length);
  floor.name="Butterhead · nutrient tray";
  const m=new THREE.Matrix4();
  beds.forEach((bed,i) => floor.setMatrixAt(i,m.makeTranslation(bed.x,tray+.0165,benchZ)));
  floor.receiveShadow=true;
  group.add(floor);
}



function addCropChannels(group, spec, axes, length, z, y) {
  const {vine, pitch, socket, top} = spec;
  const section = Math.min(pitch*.90,pitch-.008,vine ? .21 : .15);
  const mt = new THREE.Matrix4();
  function rails(name, parts, color, metalness = .02) {
    const mat = new THREE.MeshStandardMaterial({ color, metalness, roughness: .58 });
    const batch = new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1), mat, axes.length*parts.length);
    batch.name = name;
    let i = 0;
    for (const x of axes) for (const [w,h,d,dx,dy,dz] of parts) {
      mt.makeScale(w,h,d).setPosition(x+dx,y+dy,z+dz);
      batch.setMatrixAt(i++,mt);
    }
    batch.receiveShadow = true;
    group.add(batch);
  }
  const h = vine ? socket-.072 : socket-.012;
  rails(vine ? "Rockwool · sleeve" : "NFT · channel", [[section,h,length,0,h*.5,0]], vine ? 0xd3dfd2 : 0xe3ebea);
  rails("Supply · end collars", [-1,1].map(s => [section+.006,h,.014,0,h*.5,s*(length+.014)*.5]), 0x789899);
  if (vine) {
    const wire = top + socket;
    rails("Trellis · stainless steel", [[.006,.006,length,0,wire+.003,0],
      ...[-1,1].map(s => [.014,wire-h,.014,0,(wire+h)*.5,s*(length-.014)*.5])], 0xa3afaf, .63);
    rails("Drip · manifold", [[.011,.011,length-.06,section*.43,h+.0055,0]],0x273d40);
  } else {
    rails("NFT · folded lips",[-1,1].map(s=>[.008,.009,length,s*(section-.008)*.5,h+.0045,0]),0xa4bfca);
  }
}

// Sort only the small near field, and only after noticeable camera motion. Every
// real planting site is drawn once, including in full-density panoramic views.
function selectCropDetail(crop, camera) {
  const { eye, aim, sites, candidates, lod, vine, radius, base, height, instances } = crop;
  const p = camera.position;
  if (eye.distanceToSquared(p) < .0064 && 1-Math.abs(aim.dot(camera.quaternion)) < .00017) return;
  eye.copy(p);
  aim.copy(camera.quaternion);
  const forward = camera.getWorldDirection(crop.forward);
  const dMax = vine ? 10 : Math.min(7,3 + 21*radius);
  const dNear = vine ? 4.5 : 2.0;
  const dy = THREE.MathUtils.clamp(p.y,base,base+height)-p.y;
  const yView = base + height*.5 - p.y;
  candidates.length = 0;
  for (const site of sites) {
    const dx = site.x - p.x, dz = site.z - p.z;
    const dist2 = dx*dx + dz*dz + dy*dy;
    site.level = 0;
    if (dist2 > dMax*dMax) continue;
    const front = dx*forward.x + yView*forward.y + dz*forward.z;
    if (front + height*.5 + radius < .46*Math.sqrt(dist2)) continue;
    site.score = dist2 + Math.max(0, dist2 - front*front)*.75;
    candidates.push(site);
  }
  candidates.sort((a,b) => a.score - b.score);
  let high = lod[2].capacity, mid = lod[1].capacity;
  for (const site of candidates) {
    if (high && site.score < dNear*dNear) { site.level = 2; high--; }
    else if (mid) { site.level = 1; mid--; }
    else break;
  }
  for (const batch of lod) batch.count = 0;
  for (const site of sites) {
    const batch = lod[site.level], out = batch.instanceMatrix.array;
    const offset = 16*batch.count++;
    for (let k = 0; k < 16; k++) out[offset+k] = instances[site.start+k];
  }
  for (const batch of lod) {
    batch.visible = batch.count > 0;
    batch.instanceMatrix.needsUpdate = true;
  }
}

export class Greenhouse3DScene {
  constructor(canvas) {
    this.canvas = canvas;
    this.renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: "high-performance" });
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 1.25));
    this.renderer.shadowMap.enabled = true;
    this.renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure = 0.96;

    this.scene = new THREE.Scene();
    this.scene.background = new THREE.Color(0x8ec5e8);
    this.scene.fog = new THREE.FogExp2(0x8ec5e8, 0.0038);

    this.camera = new THREE.PerspectiveCamera(42, 1, 0.1, 240);
    this.camera.position.set(12.2, 7.6, 13.8);

    this.controls = new OrbitControls(this.camera, canvas);
    this._autoFrame = true;
    this.controls.addEventListener("start", () => { this._autoFrame = false; });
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
    this.concreteMaps = createConcreteApronTextures();
    this.metalMaps = createBrushedMetalTextures();
    this.contactAOTex = createContactAOTexture();
    this._drops = condensationTexture();
    this._sharedMaps = new Set([
      ...Object.values(this.metalMaps), ...Object.values(this.concreteMaps), this.contactAOTex, this._drops,
    ]);
    for (const tex of this._sharedMaps) tex.anisotropy = Math.min(4, this.renderer.capabilities.getMaxAnisotropy());
    this._roofWet = { value: 0 };
    this._wallWet = { value: 0 };
    this._iblScales = new Map();
    this._ibl = 0.85;
    this._mix = new THREE.Color();
    this._tint = new THREE.Color();
    this._shadowSun = new THREE.Vector3();
    this._shadowTick = this._lampTick = this._lastScreen = 0;
    this._modelRevision = 0;
    this._modelVentClosedZ = new WeakMap();
    this._modelEmitterMaterials = null;
    this.envTextures = new Map();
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
    this._finishGreenhouse();
    this._initWeatherParticles();
    this._rebuildDwarfTomatoPots(42);
    this.setRegion("wageningen");
    this.resize();
  }

  setQualityMode(high) {
    this.highQuality = !!high;
    if (this.highQuality && !this.post) this._initPostProcessing();
    if (!this.highQuality && this.post) {
      for (const slot of ["rtScene", "rtBloomA", "rtBloomB"]) {
        this.post[slot]?.dispose();
        this.post[slot] = null;
      }
      for (const u of [this.post.matComposite.uniforms, this.post.matBright.uniforms, this.post.matBlur.uniforms]) {
        for (const entry of Object.values(u)) if (entry.value?.isTexture) entry.value = null;
      }
    }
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
        try {
          this._envTarget = this.pmremGenerator.fromEquirectangular(hdrTex);
          this.scene.environment = this.hdrEnvMap = this._envTarget.texture;
        } finally {
          hdrTex.dispose();
        }
      })
      .catch((err) => {
        console.warn("[Greenhouse3D] HDR IBL fallback to LDR PMREM:", err);
        this._useLdr = true;
        this._fallbackEnvironment();
      });
  }

  _fallbackEnvironment() {
    if (!this._useLdr || !this.groundedSkyboxMat.map) return;
    const target = this.pmremGenerator.fromEquirectangular(this.groundedSkyboxMat.map);
    this.scene.environment = target.texture;
    this._envTarget?.dispose();
    this._envTarget = target;
  }

  _initPostProcessing() {
    // Self-contained WebGL2 HalfFloat HDR Bloom + ACES Filmic Contrast post-processor
    if (!this.renderer.capabilities.isWebGL2 || !this.renderer.extensions.has('EXT_color_buffer_float')) return;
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
          uBloomStrength: { value: 0.13 },
        },
        vertexShader: baseVert,
        fragmentShader: `
          uniform sampler2D tScene;
          uniform sampler2D tBloom;
          uniform float uBloomStrength;

          varying vec2 vUv;

          void main() {
            vec3 sceneCol = texture2D(tScene, vUv).rgb;
            vec3 bloomCol = texture2D(tBloom, vUv).rgb;
            vec3 hdr = (sceneCol + bloomCol * uBloomStrength);
            // Subtle architectural lens vignette
            float dist = length((vUv - 0.5) * vec2(1.45, 1.15));
            hdr *= (1.0 - 0.09 * smoothstep(0.55, 1.35, dist));
            gl_FragColor = vec4(hdr, 1.);
            #include <tonemapping_fragment>
            #include <colorspace_fragment>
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
    this.sunLight.shadow.bias = -0.00015;
    this.sunLight.shadow.normalBias = 0.009;
    this.sunLight.shadow.autoUpdate = false;
    this.sunLight.shadow.needsUpdate = true;
    this.scene.add(this.sunLight);

    // Pure 360° CC0 Equirectangular Sky & Horizon Sphere (no warped ground projection!)
    this.groundedSkyboxMat = new THREE.MeshBasicMaterial({
      color: 0xffffff, side: THREE.BackSide, depthWrite: false, fog: false,
    });
    this._horizon = {
      uSky: { value: null }, uSkyTint: { value: this.groundedSkyboxMat.color }, uYaw: { value: 0 },
    };
    // Draw a directional sun at infinity, not a nearby mesh. Camera movement
    // then changes the view of the sun without introducing any parallax.
    this._solarSky = {
      uSolarDir: { value: new THREE.Vector3(0, 1, 0) },
      uSolarColor: { value: new THREE.Color(1, .93, .78) },
      uSolarVisibility: { value: 0 },
    };
    this.groundedSkyboxMat.onBeforeCompile = shader => {
      Object.assign(shader.uniforms, this._solarSky);
      shader.vertexShader = "varying vec3 vSolarWorld;\n" + shader.vertexShader.replace(
        "#include <begin_vertex>", "#include <begin_vertex>\nvSolarWorld = (modelMatrix * vec4(transformed, 1.0)).xyz;"
      );
      shader.fragmentShader = `
        varying vec3 vSolarWorld;
        uniform vec3 uSolarDir, uSolarColor;
        uniform float uSolarVisibility;
      ` + shader.fragmentShader.replace("#include <color_fragment>", `
        #include <color_fragment>
        vec3 skyRay = normalize(vSolarWorld - cameraPosition);
        float angularChord = distance(skyRay, uSolarDir);
        float aa = max(0.00035, 0.65 * fwidth(angularChord));
        // 0.266 degree angular radius; the haze is wider but much fainter.
        float disc = 1.0 - smoothstep(max(0.0, 0.00464-aa), 0.00464+aa, angularChord);
        float haze = 1.0 - smoothstep(0.004, 0.034, angularChord);
        float horizon = smoothstep(-0.0008, 0.001, skyRay.y);
        diffuseColor.rgb += uSolarColor * (4.0*disc + 0.24*haze*haze) * uSolarVisibility * horizon;
      `);
    };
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
    // Fade turf into the *photographic* ground in the panorama at grazing
    // distances instead of leaving a crisp, circular horizon seam.
    this.yardMat.transparent = true;
    this._snowCover = { value: 0 };
    this.yardMat.onBeforeCompile = (shader) => {
      shader.uniforms.uSnow = this._snowCover;
      shader.vertexShader = "varying vec2 vYard;\n" + shader.vertexShader.replace(
        "#include <begin_vertex>", "#include <begin_vertex>\nvYard = position.xy;"
      );
      shader.fragmentShader = "varying vec2 vYard;\nuniform float uSnow;\n" + shader.fragmentShader.replace(
        "#include <map_fragment>", `
          #include <map_fragment>
          float bands = sin(vYard.x * 1.58 + vYard.y * 0.36);
          float mottling = sin(vYard.x * .49 + sin(vYard.y * .24)) * cos(vYard.y * .69);
          diffuseColor.rgb *= 1. + 0.07 * bands + 0.085 * mottling;
          diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.81, .875, .95), uSnow);
          diffuseColor.a *= 1. - smoothstep(34., 128., length(vYard));
        `
      );
    };
    this._iblScales.set(this.yardMat, this.yardMat.envMapIntensity);
    const groundMesh = new THREE.Mesh(new THREE.CircleGeometry(142, 64), this.yardMat);
    groundMesh.renderOrder = -100;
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
    const applyTex = (tex) => {
      if (this.activeEnvKey !== envKey || !tex.image) return;
      this.groundedSkyboxMesh.rotation.y = rotYs[envKey] ?? 0;
      if (!this.groundedSkyboxMat.map) this.groundedSkyboxMat.needsUpdate = true;
      this.groundedSkyboxMat.map = this._horizon.uSky.value = tex;
      this._horizon.uYaw.value = this.groundedSkyboxMesh.rotation.y / (2 * Math.PI);
      this._fallbackEnvironment();
    };
    // Keep a region/snow pair warm. Never sample incomplete async loads or
    // retain a PMREM cube per region when the common HDR probe is available.
    if (this.envTextures.has(envKey)) {
      const tex = this.envTextures.get(envKey);
      this.envTextures.delete(envKey);
      this.envTextures.set(envKey, tex);
      applyTex(tex);
    } else {
      const tex = this.texLoader.load(url, () => {
        if (this.envTextures.get(envKey) === tex) applyTex(tex);
      }, undefined, () => {
        if (this.envTextures.get(envKey) === tex) this.envTextures.delete(envKey);
      });
      tex.colorSpace = THREE.SRGBColorSpace;
      tex.wrapS = THREE.RepeatWrapping;
      this.envTextures.set(envKey, tex);
    }
    for (const [key, tex] of this.envTextures) {
      if (this.envTextures.size <= 2) break;
      if (key !== envKey && tex !== this.groundedSkyboxMat.map) {
        this.envTextures.delete(key);
        tex.dispose();
      }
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
  // Geometry rebuilds share only the scene-level PBR maps. Dispose instancing
  // buffers, shadow/depth materials, and GLB maps once per object identity.
  _releaseGroup(group) {
    const geometry = new Set(), materials = new Set(), textures = new Set(), skeletons = new Set();
    const collect = (mat) => {
      if (Array.isArray(mat)) { mat.forEach(collect); return; }
      if (!mat || materials.has(mat)) return;
      materials.add(mat);
      for (const val of Object.values(mat)) if (val?.isTexture) textures.add(val);
      if (mat.uniforms) {
        for (const u of Object.values(mat.uniforms)) if (u.value?.isTexture) textures.add(u.value);
      }
    };
    group.traverse((obj) => {
      if (obj.geometry) geometry.add(obj.geometry);
      if (obj.isInstancedMesh) obj.dispose();
      if (obj.isLight && obj.shadow) obj.shadow.dispose();
      if (obj.skeleton) skeletons.add(obj.skeleton);
      collect(obj.material);
      collect(obj.customDepthMaterial);
      collect(obj.customDistanceMaterial);
    });
    for (const g of geometry) g.dispose();
    for (const s of skeletons) s.dispose();
    for (const mat of materials) {
      this._iblScales.delete(mat);
      mat.dispose();
    }
    for (const tex of textures) {
      if (this._sharedMaps.has(tex)) continue;
      tex.dispose();
      tex.image?.close?.();
    }
    group.clear();
    this.renderer.shadowMap.needsUpdate = true;
  }

  _clearGreenhouse() {
    this._modelEmitterMaterials = null;
    this._modelVentClosedZ = new WeakMap();
    this.plantsGroup.removeFromParent();
    this._disposeCrops();
    this._releaseGroup(this.ghRoot);
    this.refs.roofGlassMat = null;
    this._lampGlow = this._lampKey = null;
    this.currentDensity = -1;
    this.currentCropKey = "";
  }

  _trackIBL(root) {
    // The vendored Three r160 predates scene.environmentIntensity. Cache the
    // base strength per material; no scene traversal during steady frames.
    root.traverse((obj) => {
      if (!obj.material) return;
      for (const m of Array.isArray(obj.material) ? obj.material : [obj.material]) {
        if (m.isMeshStandardMaterial && !this._iblScales.has(m)) {
          this._iblScales.set(m, m.envMapIntensity);
          m.envMapIntensity *= this._ibl;
        }
      }
    });
  }

  _finishGreenhouse() {
    const {widthM, lengthM, gutterHeightM} = this.geomConfig;
    const extent = 1 + Math.hypot(widthM / 2, lengthM / 2, gutterHeightM + 1.2);
    const cam = this.sunLight.shadow.camera;
    cam.left = cam.bottom = -extent;
    cam.right = cam.top = extent;
    cam.near = 42 - extent;
    cam.far = 42 + extent;
    cam.updateProjectionMatrix();
    this.sunLight.shadow.needsUpdate = true;
    this._trackIBL(this.ghRoot);
    this._addLampLighting();
  }

  _addLampLighting() {
    const lamps = this.refs.lampCenters;
    if (!lamps?.length) return;
    // Three small Gaussian lobes along each strip in a single draw. No
    // full-screen blur in the standard path, no sharp light planes over crops.
    const geo = new THREE.PlaneGeometry(0.55, 0.55);
    const mat = new THREE.ShaderMaterial({
      uniforms: { power: { value: 0 } },
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
      vertexShader: `
        varying vec2 vUv;
        void main() {
          vUv = uv;
          vec4 center = modelViewMatrix * instanceMatrix * vec4(0., 0., 0., 1.);
          center.xy += position.xy;
          gl_Position = projectionMatrix * center;
        }
      `,
      fragmentShader: `
        varying vec2 vUv;
        uniform float power;
        void main() {
          vec2 p = vUv - 0.5;
          float halo = exp(-dot(p,p) * 25.);
          gl_FragColor = vec4(1., .66, .82, halo * power);
          #include <colorspace_fragment>
        }
      `,
    });
    const glow = new THREE.InstancedMesh(geo, mat, lamps.length * 3);
    const pose = new THREE.Matrix4();
    let i = 0, key = lamps[0];
    for (const lamp of lamps) {
      for (const offset of [-1, 0, 1]) {
        glow.setMatrixAt(i++, pose.makeTranslation(lamp.x, lamp.y - 0.042, lamp.z + offset * (lamp.length || 1.00) * 0.30));
      }
      if (Math.abs(lamp.x) + Math.abs(lamp.z) < Math.abs(key.x) + Math.abs(key.z)) key = lamp;
    }
    glow.visible = false;
    this._lampGlow = glow;
    this.ghRoot.add(glow);

    // A single shadow-casting key underneath a real luminaire, with broad
    // unshadowed fills for adjacent rows. Never allocate N shadow maps.
    const light = new THREE.SpotLight(0xffdfeb, 0, 6, 0.98, 0.88, 2);
    light.position.set(key.x, key.y - 0.08, key.z);
    light.target.position.set(key.x, 0, key.z - 0.01);
    light.castShadow = true;
    light.shadow.mapSize.set(512, 512);
    light.shadow.camera.near = 0.08;
    light.shadow.bias = -0.0004;
    light.shadow.normalBias = 0.007;
    light.shadow.autoUpdate = false;
    light.shadow.needsUpdate = true;
    this._lampKey = light;
    this.ghRoot.add(light, light.target);
  }

  _updateOptics(st, weather, dt, now) {
    const flux = st.fluxes;
    const rain = weather.rainIntensity || 0;
    const target = flux?.roofWet ? 0.32 + 0.68 * Math.min(1, (flux.roofCondGm2h || 0) / 12) : 0;
    const easing = 1 - Math.exp(-dt * 3);
    this._roofWet.value += (Math.max(target, rain) - this._roofWet.value) * easing;
    this._wallWet.value += (Math.max(target * 0.38, rain * 0.84) - this._wallWet.value) * easing;
    if (this._lampGlow) {
      const power = THREE.MathUtils.clamp((st.led || 0) / 100, 0, 1);
      this._lampGlow.visible = power > 0.001;
      this._lampGlow.material.uniforms.power.value = power * 0.42;
      this._lampKey.intensity = power * 7.5;
      if (power > 0 && now - this._lampTick > 150) {
        this._lampKey.shadow.needsUpdate = true;
        this._lampTick = now;
      }
    }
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
    this._modelRevision++;
    this.geomConfig = next;
    this._clearGreenhouse();
    this.ghRoot.add(this.plantsGroup);
    this._buildVenloGreenhouse();
    this._finishGreenhouse();
    if (this._autoFrame) this._fitOverview();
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
      color: 0xdadbd4, roughness: 0.91, normalMap: this.concreteMaps.normalMap,
      normalScale: new THREE.Vector2(0.18, 0.18), envMapIntensity: 0.68,
    });
    const matAisle = new THREE.MeshStandardMaterial({
      map: this.concreteMaps.map, normalMap: this.concreteMaps.normalMap, color: 0xb9c0ba,
      normalScale: new THREE.Vector2(0.6, 0.6), roughness: 0.9, roughnessMap: this.concreteMaps.roughnessMap,
    });
    // Roughness is multiplied by the authored map (mean 0.32 for brushed aluminium).
    const matSteel = new THREE.MeshStandardMaterial({
      color: 0xd4d9d8, metalness: 0.26, roughness: 1, roughnessMap: this.metalMaps.roughnessMap,
      normalMap: this.metalMaps.normalMap, normalScale: new THREE.Vector2(0.42, 0.42),
    });
    const matAlum = new THREE.MeshStandardMaterial({
      color: 0xb1bfc6, metalness: 0.83, roughness: 0.88, roughnessMap: this.metalMaps.roughnessMap,
      normalMap: this.metalMaps.normalMap, envMapIntensity: 1.28,
    });
    const matGasket = new THREE.MeshStandardMaterial({ color: 0x1b2228, roughness: 0.88, metalness: 0.04 });
    const matGlass = createGlazing(cfg, false, this._drops, this._wallWet, this._horizon);
    const matRoofGlass = createGlazing(cfg, true, this._drops, this._roofWet, this._horizon);
    const matVentGlass = matRoofGlass;
    this.refs.roofGlassMat = matRoofGlass;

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
        normalMap: this.concreteMaps.normalMap,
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
      color: 0x8e9993, normalMap: this.concreteMaps.normalMap, roughness: 0.85,
    });
    const curbL = new THREE.Mesh(new THREE.BoxGeometry(0.18, 0.22, L - 0.08), curbMat); curbL.position.set(-halfW - 0.05, 0.11, 0);
    const curbR = curbL.clone(); curbR.position.x = halfW + 0.05;
    const curbF = new THREE.Mesh(new THREE.BoxGeometry(W + 0.28, 0.22, 0.18), curbMat); curbF.position.set(0, 0.11, halfL + 0.05);
    const curbB = curbF.clone(); curbB.position.z = -halfL - 0.05;
    this.ghRoot.add(apron, apronAO, curbL, curbR, curbF, curbB);

    // Front corridor walkway strip (Bleiswijk CAD: front corridor at +Z side)
    const frontWalkW = Math.max(1.2, Math.min(2.4, L - cfg.benchLengthM - 1.2));
    const frontPath = new THREE.Mesh(new THREE.PlaneGeometry(W - 0.2, frontWalkW), matAisle);
    frontPath.rotation.x = -Math.PI / 2;
    frontPath.position.set(0, 0.014, halfL - frontWalkW / 2 - 0.06);
    frontPath.receiveShadow = true;
    this.ghRoot.add(frontPath);

    this._resetHardwareRefs();
    const kit = this._venloParts();
    Object.assign(kit, {
      cfg, W, L, H, spans, spanW, roofRise, ridgeH, halfW, halfL,
      steel: matSteel, alloy: matAlum, seal: matGasket, glass: matGlass,
      roof: matRoofGlass, sash: matVentGlass,
      dark: new THREE.MeshStandardMaterial({ color: 0x40505a, roughness: 0.42, metalness: 0.64 }),
      accent: new THREE.MeshStandardMaterial({ color: 0x16746e, roughness: 0.39, metalness: 0.26 }),
    });
    this._venloFrame(kit);
    this._ventedEnvelope(kit);
    if (this.refs.padMat) this._padService(kit);
    this._venloRoof(kit);
    this._installBenches(kit);
    this._installLightsAndHAF(kit);
    if (cfg.dehumSpec && cfg.dehumSpec !== "none") this._heatRecoveryUnit(kit);
    kit.finish();
  }

  _resetHardwareRefs() {
    Object.assign(this.refs, {
      leeVents: [], windVents: [], leeArms: [], windArms: [], sideVents: [],
      pipes: [], pipeMat: null, ledLights: [], ledStripMat: null, ledBeamMat: null,
      lampCenters: [], interLightMat: null, growManifolds: [], rackLinks: [], ventDrives: [],
      fanBlades: [], hafRotors: [], louvers: [], fanFlowLines: [], airDamper: [],
      padMat: null, wetFilm: null, dehumLedMat: null, hardwareSync: null,
      energyScreenGroup: null, blackoutScreenGroup: null, energyDriveBar: null, blackoutDriveBar: null,
      energyScreenMat: null, blackoutScreenMat: null, extShadeCurtain: null, screenDrives: [],
    });
  }

  // Build unit profiles only when needed. A carrier represents a transform alone:
  // even moving parts share instanced draws. Only dirty carriers rewrite matrices.
  _venloParts() {
    const groups = new Map(), moving = new Map();
    const pi = Math.PI, tau = 2 * pi, p = new THREE.Object3D();
    const profiles = {
      box: () => new THREE.BoxGeometry(),
      beam: () => createBeveledBeamGeo(1, 1, 1, 0.12),
      cylinder: () => new THREE.CylinderGeometry(1, 1, 1, 12),
      drum: () => new THREE.CylinderGeometry(1, 1, 1, 32, 1, true),
      ring: () => new THREE.TorusGeometry(1, 0.032, 5, 32),
      wire: () => new THREE.TorusGeometry(1, 0.012, 4, 28),
      pane: () => new THREE.PlaneGeometry(),
      gable: () => {
        const shape = new THREE.Shape();
        shape.moveTo(-0.5, 0); shape.lineTo(0, 1); shape.lineTo(0.5, 0); shape.closePath();
        return new THREE.ShapeGeometry(shape);
      },
      fanCollar: () => {
        const plate = new THREE.Shape();
        plate.moveTo(-0.448, -0.448); plate.lineTo(-0.448, 0.448);
        plate.lineTo(0.448, 0.448); plate.lineTo(0.448, -0.448); plate.closePath();
        const hole = new THREE.Path();
        hole.absarc(0, 0, 0.433, 0, tau, false);
        plate.holes.push(hole);
        return new THREE.ExtrudeGeometry(plate, { depth: 0.010, bevelEnabled: false, curveSegments: 16 });
      },
      blade: () => {
        const shape = new THREE.Shape();
        shape.moveTo(-0.045, 0.16);
        shape.bezierCurveTo(-0.24, 0.38, -0.27, 0.70, -0.08, 0.93);
        shape.quadraticCurveTo(0.05, 0.97, 0.20, 0.90);
        shape.bezierCurveTo(0.05, 0.60, 0.14, 0.36, 0.07, 0.16);
        shape.closePath();
        const g = new THREE.ExtrudeGeometry(shape, { depth: 0.022, bevelEnabled: false, curveSegments: 5 });
        g.translate(0, 0, -0.011); g.rotateY(0.43);
        return g;
      },
    };
    const pivot = (x, y, z) => {
      const node = new THREE.Object3D(); node.position.set(x, y, z); return node;
    };
    const add = (type, mat, x, y, z, w, h, d, rot = 0, owner = null) => {
      if (!(w > 0 && h > 0 && d > 0)) return;
      p.position.set(x, y, z); p.scale.set(w, h, d);
      if (Array.isArray(rot)) p.rotation.set(rot[0], rot[1], rot[2], rot[3] || "XYZ");
      else p.rotation.set(0, 0, rot, "XYZ");
      p.updateMatrix();
      const key = type + ":" + mat.id + (owner ? ":dynamic" : ":fixed");
      if (!groups.has(key)) groups.set(key, { type, mat, parts: [], dynamic: !!owner });
      const batch = groups.get(key), idx = batch.parts.length;
      const local = p.matrix.clone();
      batch.parts.push(local);
      if (!owner) return;
      if (!moving.has(owner)) moving.set(owner, { last: new THREE.Matrix4(), entries: [] });
      moving.get(owner).entries.push({ batch, local, idx });
    };
    const box = (...args) => add("box", ...args);
    const beam = (...args) => add("beam", ...args);
    const pane = (m, x, y, z, w, h, rot, owner) => add("pane", m, x, y, z, w, h, 1, rot, owner);
    const tube = (m, x, y, z, r, len, axis = "z", owner) =>
      add("cylinder", m, x, y, z, r, len, r, axis === "z" ? [pi / 2, 0, 0] : axis === "x" ? pi / 2 : 0, owner);
    const finish = () => {
      const dynamicBatches = [];
      for (const b of groups.values()) {
        const mesh = new THREE.InstancedMesh(profiles[b.type](), b.mat, b.parts.length);
        mesh.name = "Venlo / " + b.type + (b.dynamic ? " / articulated" : "");
        mesh.castShadow = !b.mat.transparent && ["beam", "box", "blade"].includes(b.type);
        mesh.receiveShadow = !b.mat.transparent;
        b.mesh = mesh;
        if (b.dynamic) {
          mesh.frustumCulled = false;
          mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
          dynamicBatches.push(b);
        } else b.parts.forEach((matrix, i) => mesh.setMatrixAt(i, matrix));
        b.parts = null;
        this.ghRoot.add(mesh);
      }
      groups.clear();
      const world = new THREE.Matrix4();
      this.refs.hardwareSync = (force = false) => {
        for (const [owner, state] of moving) {
          owner.updateMatrix();
          if (!force && state.last.equals(owner.matrix)) continue;
          state.last.copy(owner.matrix);
          for (const e of state.entries) {
            e.batch.mesh.setMatrixAt(e.idx, world.multiplyMatrices(owner.matrix, e.local));
            e.batch.dirty = true;
          }
        }
        for (const b of dynamicBatches) if (b.dirty) {
          b.mesh.instanceMatrix.needsUpdate = true;
          b.dirty = false;
        }
      };
      this.refs.hardwareSync(true);
    };
    return { add, box, beam, pane, tube, pivot, finish, pi, tau };
  }

  _venloFrame(k) {
    const { W, L, H, spans, spanW, halfW, halfL, roofRise, steel, alloy, dark, box, beam, tube, pi } = k;
    const bays = Math.max(2, Math.round(L / 4.2));
    k.trussZ = Array.from({ length: bays + 1 }, (_, i) => -halfL + (i / bays) * L);
    // Clear-span lattice carries inner gutters above beds, not through AGC crop rows.
    const top = H - 0.105, bottom = H - 0.38;
    const nWeb = Math.max(2, 2 * Math.round(spanW / 1.65));
    const step = spanW / nWeb;
    for (const z of k.trussZ) {
      for (const sign of [-1, 1]) {
        const x = sign * halfW;
        beam(steel, x, (H + 0.16) / 2, z, 0.104, 0.104, H - 0.28, [pi / 2, 0, 0]);
        box(dark, x, 0.24, z, 0.148, 0.04, 0.142);
        box(alloy, x, H - 0.32, z, 0.128, 0.49, 0.122);
        for (let b = 0; b < 3; b++) tube(dark, x, H - 0.18 - b * 0.13, z, 0.016, 0.146, "x");
      }
      box(steel, 0, top, z, W - 0.10, 0.052, 0.061);
      box(steel, 0, bottom, z, W - 0.10, 0.046, 0.052);
      for (let i = 0; i < spans; i++) {
        const x0 = -halfW + i * spanW;
        box(steel, x0 + spanW / 2, H + roofRise / 2 - 0.065, z, 0.047, roofRise + 0.045, 0.045);
        for (let j = 0; j < nWeb; j++) {
          const sign = j % 2 ? -1 : 1;
          const run = step - 0.037, rise = top - bottom - 0.039;
          box(steel, x0 + (j + 0.5) * step, (top + bottom) / 2, z,
            Math.hypot(run, rise), 0.032, 0.032, sign * Math.atan2(rise, run));
          if (i || j) {
            const x = x0 + j * step, y = (j % 2 ? top : bottom) + sign * 0.025;
            for (const f of [-1, 1]) box(alloy, x, y, z + f * 0.035, 0.122, 0.098, 0.009);
            for (const dx of [-0.034, 0.034]) tube(dark, x + dx, y, z, 0.010, 0.091);
          }
        }
      }
    }
    // Open U-channel profile, turned edges, downpipes and wall saddles.
    for (let b = 0; b <= spans; b++) {
      const x = -halfW + b * spanW;
      box(alloy, x, H - 0.067, 0, 0.154, 0.019, L + 0.28);
      for (const side of [-1, 1]) {
        box(alloy, x + side * 0.072, H - 0.009, 0, 0.012, 0.101, L + 0.28);
        beam(steel, x + side * 0.076, H + 0.044, 0, 0.028, 0.013, L + 0.28);
      }
      const z = halfL + 0.19;
      box(alloy, x, H - 0.084, z - 0.055, 0.121, 0.064, 0.19);
      tube(alloy, x, H / 2 + 0.08, z, 0.045, H - 0.34, "y");
      for (const y of [0.38, H * 0.52, H - 0.28]) {
        tube(dark, x, y, z, 0.051, 0.037, "y");
        box(dark, x, y, z - 0.084, 0.039, 0.022, 0.104);
      }
      tube(alloy, x, 0.245, z + 0.074, 0.046, 0.19);
    }
  }

  _ventedEnvelope(k) {
    const { cfg, H, L, W, halfW, halfL, steel, alloy, dark, glass, seal, spans, box, beam, tube, pane, pivot, pi } = k;
    const sideWindows = cfg.sideVentSpec && cfg.sideVentSpec !== "none";
    const top = Math.min(2.85, H - 0.79), height = cfg.sideVentSpec === "large" ? 1.55 : 1.10;
    const bot = top - height;
    for (const side of [-1, 1]) {
      const x = side * halfW, len = L - 0.25;
      const sheet = (a, b) => pane(glass, x, (a + b) / 2, 0, L - 0.10, b - a, [0, pi / 2, 0]);
      const rail = y => box(alloy, x, y, 0, 0.055, 0.044, L - 0.10);
      rail(0.25); rail(H - 0.13);
      let win;
      if (sideWindows) {
        sheet(0.25, bot); sheet(top, H - 0.13); rail(top); rail(bot);
        win = pivot(side * (halfW + 0.085), top, 0);
        win.userData.side = side;
        this.refs.sideVents.push(win);
        pane(glass, 0, -height / 2, 0, len - 0.04, height - 0.04, [0, pi / 2, 0], win);
        for (const y of [0, -height]) {
          beam(alloy, 0, y, 0, 0.055, 0.057, len, 0, win);
          box(seal, side * 0.03, y, 0, 0.006, 0.018, len, 0, win);
        }
        for (const z of [-len / 2, len / 2]) {
          box(alloy, 0, -height / 2, z, 0.052, height, 0.043, 0, win);
          box(steel, x, (top + bot) / 2, z, 0.060, height, 0.149);
        }
        const points = [];
        for (const y of [top,bot]) {
          box(alloy, x+side*.022,y,0,.065,.045,len);
          box(seal, x+side*.055,y,0,.010,.028,len);
        }
        for (let i = 1; i < k.trussZ.length; i++) {
          const z = (k.trussZ[i - 1] + k.trussZ[i]) / 2;
          points.push({leaf:win, z, dx:-side * 0.021, dy:-height + 0.034});
          tube(dark, x + side * 0.078, top + 0.014, z, 0.022, 0.135);
          box(alloy, x+side*.023,top+.012,z,.064,.039,.075);
        }
        this._ventDrive(k,points,"side",side,x-side*.175,len-.15);
      } else {
        sheet(0.25, H - 0.13); rail(H * 0.35); rail(H * 0.68);
      }
      const divisions = (k.trussZ.length - 1) * 3;
      for (let i = 1; i < divisions; i++) {
        const z = -halfL + L * i / divisions;
        const trim = (a, b) => {
          box(alloy, x, (a + b) / 2, z, 0.048, b - a, 0.038);
          box(seal, x + side * 0.026, (a + b) / 2, z, 0.005, b - a, 0.055);
          box(steel, x + side * 0.031, (a + b) / 2, z, 0.006, b - a, 0.031);
        };
        if (sideWindows) {
          if (i % 3) { trim(0.25, bot); trim(top, H - 0.13); }
          box(alloy, 0, -height / 2, z, 0.041, height - 0.05, 0.047, 0, win);
        } else if (i % 3) trim(0.25, H - 0.13);
      }
    }
    // No uncut panes behind intake pad or exhaust blades.
    const pad = cfg.padFanSpec && cfg.padFanSpec !== "none";
    const exhaust = pad || cfg.forcedVentM3M2H > 0.1;
    const fanCount = Math.max(2, Math.min(4, spans));
    const fanY = Math.min(H - 1.11, 2.35), fanW = 1.04;
    const padHeight = Math.min(2, H * 0.47);
    if (pad) this._padMaterials();
    for (const front of [true, false]) {
      const z = front ? halfL : -halfL, active = front ? pad : exhaust;
      const n = front ? spans : fanCount;
      const lo = front ? 0.49 : fanY - fanW / 2;
      const hi = front ? lo + padHeight + 0.28 : fanY + fanW / 2;
      const rail = y => box(alloy, 0, y, z, W, 0.046, 0.051);
      const sheet = (x0, x1, y0, y1) => pane(glass, (x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0);
      const trim = (x, a, b) => {
        box(alloy, x, (a + b) / 2, z, 0.042, b - a, 0.049);
        box(seal, x, (a + b) / 2, z + (front ? 0.026 : -0.026), 0.012, b - a, 0.006);
      };
      rail(0.25); rail(H - 0.075);
      if (!active) {
        sheet(-halfW, halfW, 0.25, H - 0.075); rail(H * 0.34); rail(H * 0.68);
      } else {
        sheet(-halfW, halfW, 0.25, lo);
        sheet(-halfW, halfW, hi, H - 0.075);
        rail(lo); rail(hi);
      }
      const bay = W / n;
      for (let i = 0; i < n; i++) {
        const x0 = -halfW + i * bay, x1 = x0 + bay, x = x0 + bay / 2;
        const width = front ? Math.min(bay * 0.84, bay - 0.23) : fanW;
        const a = x - width / 2, b = x + width / 2;
        if (i) trim(x0, 0.25, H - 0.075);
        if (active) {
          sheet(x0, a, lo, hi); sheet(b, x1, lo, hi);
          trim(a, lo, hi); trim(b, lo, hi);
          if (front) this._padBay(k, x, width, padHeight);
          else this._exhaustBay(k, x, fanY, fanW);
        }
        const m = Math.ceil(bay / 1.52);
        for (let j = 1; j < m; j++) {
          const px = x0 + bay * j / m;
          if (!active || px < a - 0.06 || px > b + 0.06) trim(px, 0.25, H - 0.075);
          else { trim(px, 0.25, lo); trim(px, hi, H - 0.075); }
        }
      }
    }
  }

  // Fixed-length links on translating push/pull rails. Model the clevis in the
  // vent profile and solve the carriage from the hinge, rather than scaling teeth.
  _ventPoint(leaf, dx, dy, angle = leaf.rotation.z) {
    const c = Math.cos(angle), s = Math.sin(angle);
    return [leaf.position.x + dx * c - dy * s, leaf.position.y + dy * c + dx * s];
  }

  _ventDrive(k, points, orient, side, guide, railLen) {
    const { box, tube, steel, alloy, dark, accent, pivot, pi, halfL } = k;
    const isRoof = orient === "roof", alongZ = points[0].z;
    let maxOffset = 0, travelStart = Infinity, travelEnd = -Infinity;
    // Select a roof drive elevation that keeps both translating rails on their
    // own side of the ridge, below fixed glazing, throughout the hinge sweep.
    if (isRoof) {
      const p = points[0], ridge = p.leaf.position.x - side * .095 *
        Math.cos(Math.atan2(k.roofRise, k.spanW / 2));
      const tilt = 2 * k.roofRise / k.spanW;
      const samples = Array.from({length:25},(_,i)=>this._ventPoint(p.leaf,p.dx,p.dy,side*.72*i/24));
      for (let y = k.H + .015; y < k.ridgeH - .044; y += .012) {
        const length = Math.max(...samples.map(v=>Math.abs(v[1]-y))) + .031;
        if (samples.every(([u,v])=>{
          const x=side*(u-ridge)-Math.sqrt(Math.max(0,length*length-(v-y)**2));
          return x >= .068 && k.ridgeH-x*tilt-y >= .046;
        })) { guide=y; break; }
      }
    }
    // Opposite leaves have the same travel but separate rails; the fixed rod
    // may extend toward the ridge, so offset them longitudinally.
    for (const p of points) {
      for (let j = 0; j <= 24; j++) {
        const v = this._ventPoint(p.leaf, p.dx, p.dy, side * j / 24 * (isRoof ? 0.72 : 0.68));
        maxOffset = Math.max(maxOffset, Math.abs(v[isRoof ? 1 : 0] - guide));
      }
    }
    const length = maxOffset + (isRoof ? 0.031 : 0.034);
    const rail = pivot(0, 0, 0);
    for (const p of points) {
      const { leaf, z, dx, dy } = p;
      const shaft = pivot(0, 0, z);
      shaft.scale.y = length;
      const link = { leaf, shaft, dx, dy, rail, guide, side, orient, length };
      this.refs.rackLinks.push(link);
      for (let j = 0; j <= 24; j++) {
        const [u,v] = this._ventPoint(leaf, dx, dy, side * j / 24 * (isRoof ? 0.72 : 0.68));
        const q = this._ventSlide(link, u, v);
        travelStart = Math.min(travelStart, q);
        travelEnd = Math.max(travelEnd, q);
      }
      tube(alloy, 0, 0.50, 0, 0.010, 0.99, "y", shaft);
      tube(dark, 0, 0.50, 0, 0.013, Math.min(0.16, 0.075 / length), "y", shaft);
      tube(steel, 0, 0.0, 0, 0.017, 0.045, "z", shaft);
      tube(dark, dx, dy, z - leaf.position.z, 0.018, 0.048, "z", leaf);
      box(alloy, dx, dy + 0.013, z - leaf.position.z, 0.050, 0.028, 0.035, 0, leaf);
      this._positionRack(link);
    }
    const driverZ = -halfL + 0.32 + (side > 0 ? 0.23 : 0);
    const mid = (travelStart + travelEnd) / 2, stroke = travelEnd - travelStart;
    tube(dark, 0, 0, 0, 0.015, railLen, "z", rail);
    const mX = isRoof ? mid : guide, mY = isRoof ? guide - 0.067 : mid;
    const gear = pivot(mX + (isRoof ? 0 : side * 0.064), mY, driverZ + 0.043);
    const rackLen = stroke * 1.12 + 0.17, teeth = Math.round(rackLen / 0.021);
    if (isRoof) {
      box(alloy, 0, -0.030, driverZ, rackLen, 0.012, 0.019, 0, rail);
      for (let j = 0; j < teeth; j++) box(steel, rackLen * ((j + .5) / teeth - .5), -.04, driverZ, .009, .010, .016, 0, rail);
      box(dark, mid, guide - 0.053, driverZ - 0.038, 0.095, 0.090, 0.054);
      box(accent, mid + 0.053, guide - 0.061, driverZ - 0.045, 0.071, 0.061, 0.092);
      for (const z0 of k.trussZ) {
        const z = Math.max(-halfL + 0.101, Math.min(halfL - 0.101, z0));
        box(alloy, mid, guide - 0.039, z, stroke + 0.111, 0.037, 0.041);
        box(alloy, mid + side * stroke*.42, (guide+k.H-.15)/2, z, .025, guide-k.H+.078, .037);
        for (const sign of [-1, 1]) box(dark, mid + sign * (stroke / 2 + 0.050), guide + 0.002, z, 0.018, 0.068, 0.048);
      }
    } else {
      box(alloy, side * 0.027, 0, driverZ, 0.012, rackLen, 0.019, 0, rail);
      for (let j = 0; j < teeth; j++) box(steel, side * 0.037, rackLen * ((j + .5) / teeth - .5), driverZ, .010, .009, .016, 0, rail);
      box(dark, guide + side * 0.045, mid, driverZ - 0.035, 0.096, 0.092, 0.054);
      box(accent, guide + side * 0.048, mid + 0.056, driverZ - 0.035, 0.08, 0.073, 0.086);
      for (const z0 of k.trussZ) {
        const z = Math.max(-halfL + .135, Math.min(halfL - .135, z0));
        box(alloy, guide + side * 0.058, mid, z, .035, stroke + .12, .034);
        for (const sign of [-1,1]) box(alloy, guide + side * .119, mid + sign * (stroke/2 + .053), z, .125, .028, .039);
      }
    }
    tube(steel, 0, 0, 0, 0.026, 0.078, "z", gear);
    for (let i = 0; i < 8; i++) {
      const angle = i * pi / 4;
      box(alloy, Math.cos(angle) * 0.028, Math.sin(angle) * 0.028, 0, 0.007, 0.011, 0.043, angle, gear);
    }
    this.refs.ventDrives.push({ rail, gear, isRoof, mid });
  }

  _ventSlide(link, x, y) {
    const { length, orient, side, guide } = link;
    const roof = orient === "roof";
    const h = (roof ? y : x) - guide;
    const run = Math.sqrt(Math.max(0, length * length - h * h));
    return roof ? x - side * run : y + run;
  }

  _positionRack(link) {
    const { leaf, shaft, dx, dy, rail, guide, orient } = link;
    const [x,y] = this._ventPoint(leaf, dx, dy);
    const slide = this._ventSlide(link, x, y);
    const roof = orient === "roof";
    shaft.position.x = rail.position.x = roof ? slide : guide;
    shaft.position.y = rail.position.y = roof ? guide : slide;
    shaft.rotation.z = Math.atan2(shaft.position.x - x, y - shaft.position.y);
  }


  _venloRoof(k) {
    const { cfg, W, L, H, halfW, halfL, spans, spanW, ridgeH, roofRise, steel, alloy, dark, glass,
      roof, sash, box, beam, pane, add, tube, pivot, pi } = k;
    const slope = Math.atan2(roofRise, spanW / 2), c = Math.cos(slope), s = Math.sin(slope);
    const width = Math.hypot(spanW / 2, roofRise), scale = Math.sqrt(cfg.ventAreaScale || 1);
    const count = L < 15 ? 1 : 2, hinge = 0.095;
    const len = Math.min(L / count * 0.78, Math.min(4.8, L / count * 0.56) * scale);
    const sw = Math.min(width - 0.22, Math.min(1.42, width * 0.56) * scale);
    for (let b = 0; b < spans; b++) {
      const cx = -halfW + (b + 0.5) * spanW;
      beam(alloy, cx, ridgeH, 0, 0.12, 0.087, L + 0.12);
      tube(steel, cx, ridgeH + 0.043, 0, 0.022, L + 0.08);
      for (const z of [-halfL, halfL]) add("gable", glass, cx, H, z, spanW, roofRise, 1);
      for (const side of [-1, 1]) {
        const rot = -side * slope, planeRot = [-pi / 2, 0, rot, "ZXY"];
        const x = u => cx + side * u * c, y = u => ridgeH - u * s;
        const fixed = (u0, u1, z0, z1) => {
          const u = (u0 + u1) / 2;
          if (u1 > u0 && z1 > z0) pane(roof, x(u), y(u), (z0 + z1) / 2, u1 - u0, z1 - z0, planeRot);
        };
        // U = distance down the roof. Glaze around each openable sash, never through it.
        const sill = hinge + sw + 0.014;
        fixed(sill, width - 0.069, -halfL, halfL);
        fixed(0.05, hinge, -halfL, halfL);
        const points = [];
        for (let i = 0; i < count; i++) {
          const z0 = -halfL + L * i / count, z1 = z0 + L / count, z = (z0 + z1) / 2;
          fixed(hinge, sill, z0, z - len / 2); fixed(hinge, sill, z + len / 2, z1);
          const leaf = pivot(x(hinge), y(hinge) + 0.032, z);
          (side < 0 ? this.refs.leeVents : this.refs.windVents).push(leaf);
          const dx = side * sw * c, dy = -sw * s;
          pane(sash, dx / 2, dy / 2, 0, sw - 0.029, len - 0.041, planeRot, leaf);
          for (const edge of [0, 1]) {
            beam(alloy, dx * edge, dy * edge, 0, 0.042, 0.051, len, rot, leaf);
            box(dark, dx * edge, dy * edge - 0.026, 0, 0.029, 0.009, len, rot, leaf);
          }
          const bars = Math.ceil(len / 1.2);
          for (let j = 0; j <= bars; j++) {
            const localZ = (j / bars - 0.5) * len;
            box(steel, dx / 2, dy / 2, localZ, sw, 0.048, 0.035, rot, leaf);
          }
          for (const ratio of [-0.30, 0.30]) {
            let rz = z + len * ratio + side * .115;
            if (k.trussZ.some(tz => Math.abs(rz - tz) < 0.055)) rz += side * .10;
            tube(dark, x(hinge), y(hinge) + 0.038, rz, 0.022, 0.15);
            points.push({leaf,z:rz,dx:dx*.96,dy:dy*.96-.024});
          }
          beam(alloy, x(sill), y(sill) - 0.024, z, 0.046, 0.051, len + 0.05, rot);
        }
        this._ventDrive(k, points, "roof", side, H - 0.027, L - 0.21);
        const bars = Math.ceil(L / 1.25);
        for (let i = 0; i <= bars; i++) {
          const z = -halfL + L * i / bars;
          const inVent = Math.abs((i / bars * count) % 1 - 0.5) * L / count < len / 2 + 0.04;
          const start = inVent ? sill : 0.045, end = width - 0.056, u = (start + end) / 2;
          box(alloy, x(u), y(u), z, end - start, 0.034, 0.025, rot);
          box(steel, x(u), y(u) + 0.019, z, end - start, 0.007, 0.037, rot);
          box(k.seal, x(u), y(u)-.016, z, end-start, .005, .022, rot);
        }
      }
    }
    // Separate the full articulation envelope, support trellis and textile planes.
    this._screenDrive(k, "energy", H - 0.44, 1 - cfg.esTransmittancePct / 100);
    this._screenDrive(k, "blackout", H - 0.566, Math.min(0.98, cfg.bsOpacityPct / 100));
    if (cfg.extShadePct > 0) {
      const extY = ridgeH + Math.max(0.64, sw * Math.sin(0.72 - slope) + 0.36);
      for (const side of [-1, 1]) {
        const x = side * (halfW + 0.032);
        beam(steel, x, extY - 0.101, 0, 0.053, 0.062, L);
        for (const z of k.trussZ) {
          tube(steel, x, (H + extY) / 2 - 0.033, z, 0.026, extY - H - 0.075, "y");
          box(dark, x, H + 0.087, z, 0.085, 0.122, 0.079);
        }
      }
      const n = Math.ceil(W / 0.75), run = W / n;
      for (const z of k.trussZ) {
        for (const depth of [0.083, 0.194]) box(steel, 0, extY - depth, z, W, 0.032, 0.034);
        for (let i = 0; i < n; i++) {
          box(alloy, (i + 0.5) * run - halfW, extY - 0.138, z,
            Math.hypot(run, 0.11), 0.02, 0.02, (i % 2 ? 1 : -1) * Math.atan2(0.11, run));
        }
      }
      // Ridges carry opposed hinged braces; gutters remain below and clear.
      for (let i=0; i<spans; i++) {
        const x=-halfW+(i+.5)*spanW;
        for (const z of k.trussZ) {
          const jointZ=Math.max(-halfL+.075,Math.min(halfL-.075,z));
          const b=new THREE.Vector3(x,extY-.178,jointZ);
          const feetCenter=Math.max(-halfL+.36,Math.min(halfL-.36,jointZ));
          for (const sign of [-1,1]) {
            const a=new THREE.Vector3(x,ridgeH+.052,feetCenter+sign*.28);
            const v=b.clone().sub(a);
            const q=new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),v.clone().normalize());
            const e=new THREE.Euler().setFromQuaternion(q);
            add("cylinder",alloy,x,(a.y+b.y)/2,(a.z+b.z)/2,.017,v.length(),.017,[e.x,e.y,e.z]);
            box(alloy,x,a.y,a.z,.071,.032,.058);
          }
          box(dark,x,b.y+.036,(b.z+z)/2,.057,.105,Math.abs(b.z-z)+.055);
        }
      }
      this._screenDrive(k, "external", extY, cfg.extShadePct / 100);
    }
  }

  _hardwareTexture(draw, rx, ry) {
    const canvas = document.createElement("canvas");
    canvas.width = canvas.height = 128;
    draw(canvas.getContext("2d"));
    const tex = new THREE.CanvasTexture(canvas);
    tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
    tex.repeat.set(rx, ry);
    tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  }

  // Independently woven UV tile with matched stripe and tie-thread scales. This
  // is original procedural texture art, not a manufacturer's photograph.
  _weaveScreen(kind, shade, w, len) {
    const ext = kind === "external", energy = kind === "energy";
    return this._hardwareTexture(ctx => {
      const image = ctx.createImageData(128, 128), out = image.data;
      const width = ext ? 6 + Math.round(shade * 6) : energy ? 13 : 15;
      for (let py = 0; py < 128; py++) for (let px = 0; px < 128; px++) {
        const x = px % 16, y = py % 16;
        const stripe = x < width, tie = y < (ext ? 3 : 2);
        const glint = (x === 2 || y === 1) ? 13 : -8;
        const knot = (px >> 4 ^ py >> 4) & 1;
        let col, alpha;
        if (ext) {
          col = stripe || tie ? 122 + glint + 6 * knot + ((px >> 4) % 3 === 0 ? 19 : 0) : 54;
          alpha = stripe || tie ? 235 : 8;
        } else if (energy) {
          col = stripe ? 217 + glint + 5 * knot : 165;
          alpha = stripe ? 133 : tie ? 170 : 53;
        } else {
          col = 114 + glint + 9 * knot;
          alpha = 255;
        }
        const i = 4 * (py * 128 + px);
        out[i] = col; out[i + 1] = col + (ext ? 6 : 0); out[i + 2] = col + 5; out[i + 3] = alpha;
      }
      ctx.putImageData(image, 0, 0);
    }, Math.round(w * 9), Math.round(len * 9));
  }

  _screenDrive(k, kind, y, rating) {
    const { W, L, halfL, box, beam, tube, steel, dark, alloy, accent, pivot } = k;
    const ext = kind === "external", energy = kind === "energy";
    const w = W - (ext ? 0.22 : 0.29), len = L - (ext ? 0.32 : 0.27);
    const edges = k.trussZ.map((z,i) => i === 0 ? -.5 * len : i === k.trussZ.length - 1 ? .5 * len : z);
    const texture = this._weaveScreen(kind, rating, w, len);
    const opacity = ext ? 0.98 : energy ? Math.min(1,0.62 + rating * 0.43) : rating;
    const mat = new THREE.MeshStandardMaterial({
      map: texture, color: ext ? 0x76908e : energy ? 0xe7e5dc : 0x596166,
      side: THREE.DoubleSide, transparent:true, opacity, alphaTest: 0.022,
      roughness: energy ? 0.64 : 0.85, metalness: 0.035, depthWrite: false,
      envMapIntensity: 0.76,
    });
    // Keep the fabric's UV parametrization in its own coordinates. Only the
    // span projected onto the support wires changes; alternating folds deepen
    // as it parks instead of compressing a flat picture of an unfolded net.
    const uniforms = { uTravel: { value: 0 }, uPack: { value: Math.min(0.36, 0.18 + w * 0.009) / w },
      uFoldHeight: { value: ext ? 0.072 : energy ? 0.044 : 0.047 } };
    mat.onBeforeCompile = shader => {
      Object.assign(shader.uniforms, uniforms);
      shader.vertexShader = `
        attribute vec2 aPleat;
        uniform float uTravel;
        uniform float uPack;
        uniform float uFoldHeight;
      ` + shader.vertexShader.replace("#include <begin_vertex>", `
        #include <begin_vertex>
        transformed.x *= mix(uPack, 1., uTravel);
        transformed.y -= aPleat.x * mix(uFoldHeight, 0.005, uTravel);
        transformed.y -= aPleat.y * 0.013 * uTravel;
      `).replace("#include <beginnormal_vertex>", `
        #include <beginnormal_vertex>
        objectNormal.x -= (aPleat.x - 0.5) * (1. - uTravel) * 0.33;
      `);
      if (!ext && !energy) shader.fragmentShader = shader.fragmentShader.replace("#include <map_fragment>", `
        #include <map_fragment>
        if (gl_FrontFacing) diffuseColor.rgb *= vec3(2.3,2.2,2.1);
      `);
    };
    mat.customProgramCacheKey = () => "venlo-textile-" + kind;
    const folds = Math.max(32, Math.min(160, Math.ceil(w / 0.28) * 2));
    const pos = [], uv = [], pleat = [], indices = [];
    for (let i = 1; i < edges.length; i++) {
      const z0 = edges[i - 1] + (i > 1 ? 0.012 : 0), z1 = edges[i] - (i < edges.length - 1 ? 0.012 : 0);
      const rows = Math.ceil((z1 - z0) * 2), first = pos.length/3;
      for (let j = 0; j <= rows; j++) {
        const p = j / rows;
        for (let u = 0; u <= folds; u++) {
          const a = u / folds, z = z0 + p*(z1-z0);
          pos.push(a*w,0,z); uv.push(a, z / len + .5);
          pleat.push((u % 2) * Math.sin(Math.PI*a) ** 0.48, Math.sin(Math.PI*p) * Math.sin(Math.PI*a));
          if (!j || !u) continue;
          const q=first+j*(folds+1)+u, o=q-folds-1;
          indices.push(o-1,q-1,o,o,q-1,q);
        }
      }
      beam(alloy, -w / 2, y + 0.014, (z0+z1)/2, .050,.047,z1-z0);
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.Float32BufferAttribute(pos,3));
    geo.setAttribute("uv", new THREE.Float32BufferAttribute(uv,2));
    geo.setAttribute("aPleat", new THREE.Float32BufferAttribute(pleat,2));
    geo.setIndex(indices); geo.computeVertexNormals();
    const cloth = new THREE.Mesh(geo, mat);
    cloth.name = "Venlo / " + kind + " screen";
    cloth.position.set(-w / 2, y, 0);
    cloth.receiveShadow = true;
    cloth.userData.travel = 0;
    this.ghRoot.add(cloth);

    const park = uniforms.uPack.value * w;
    const bar = pivot(-w / 2 + park, y + 0.008, 0);
    const spindleX = -w * 0.50 - 0.020;
    const spindle = pivot(spindleX, y - (ext ? 0.095 : 0.053), 0);
    const radius = ext ? 0.035 : 0.025;
    tube(steel, 0, 0, 0, radius, len + 0.08, "z", spindle);
    for (const sign of [-1,1]) {
      beam(alloy, sign*w*.5, y - 0.065, 0, 0.044, 0.037, len + 0.08);
    }
    const driveZ = -halfL + (ext ? .203 : .218);
    box(dark, spindleX, spindle.position.y, driveZ, .115,.093,.120);
    box(accent, spindleX+.060, spindle.position.y-.006, driveZ, .090,.076,.102);

    for (let i = 1; i < edges.length; i++) {
      const z0 = edges[i - 1] + (i > 1 ? 0.013 : 0), z1 = edges[i] - (i < edges.length - 1 ? 0.013 : 0);
      const zMid = (z0+z1)/2;
      beam(alloy, 0, 0, zMid, .045,.049,z1-z0, 0, bar);
      const sub = Math.max(2,Math.ceil((z1-z0)/.96));
      for (let j = 0; j <= sub; j++) {
        const z = z0 + .055 + (j/sub)*(z1-z0-.110);
        // Support/hold-down wire pairs with through-clips, and outer return blocks.
        box(alloy, 0, y + 0.011, z, w + 0.043, .004,.004);
        box(dark, 0, y - (ext ? 0.083 : 0.055), z, w + 0.043, .005,.004);
        box(dark, 0, 0, z, .052,.053,.022, 0, bar);
      }
      for (const sign of [-1,1]) {
        const x = sign * (w/2 + .013);
        tube(steel, x, y - 0.044, zMid, .027,.025);
        tube(dark, x, y - 0.045, zMid, .024,.014);
      }
      tube(dark, 0, 0, zMid, radius * 1.21, .067, "z", spindle);
      box(alloy, radius * 1.24, 0, zMid, .008,.010,.071, 0, spindle);
      box(steel, 0, y - .032, zMid, w, .004,.004);
      box(steel, 0, y - .065, zMid, w, .004,.004);
      box(dark, 0, -.027, zMid, .029,.041,.021, 0, bar);
    }
    this.refs.screenDrives.push({kind, bar, cloth, spindle, w, radius, park, uniforms, travel:0});
    if (ext) this.refs.extShadeCurtain = cloth;
    else {
      this.refs[kind + "ScreenGroup"] = cloth;
      this.refs[kind + "DriveBar"] = bar;
      this.refs[kind + "ScreenMat"] = mat;
    }
  }


  _installBenches(k) {
    const { W, L, H, halfW, halfL, cfg, dark, steel, seal, alloy, accent, box, beam, tube, pane, pivot, pi } = k;
    // The UI already resolves infeasible layouts; guard direct setGeometryConfig callers too.
    const n = Math.min(cfg.benchCount, Math.floor((W - 0.60 + 1e-6) / 1.5));
    const benchW = Math.min(cfg.benchWidthM, (W - 1.06 - (n - 1) * 0.49) / n);
    const benchL = Math.min(cfg.benchLengthM, L - 1.40);
    const exact = Math.abs(W - 9.6) < 0.05 && Math.abs(L - 10) < 0.05 && n === 3 && Math.abs(benchW - 1.62) < 0.03;
    const pitch = (W - 1.1 - benchW) / Math.max(1, n - 1);
    const benchXs = exact ? [-2.79, -0.36, 2.07] :
      Array.from({ length: n }, (_, i) => (i - (n - 1) / 2) * pitch);
    const clearance = L - benchL;
    const benchZ = Math.max(0.38 - clearance / 2, Math.min(clearance / 2 - 1.00, exact ? -0.74 : -clearance * 0.18));
    const front = benchZ + benchL / 2, rear = benchZ - benchL / 2;
    const pipeXs = [], pairs = exact ? 6 : Math.max(3, Math.round(W / 1.55));
    for (let i = 0; i < pairs; i++) {
      const x = exact ? -halfW + 0.4525 + i * 1.525 : -halfW + 0.45 + (i + 0.5) * (W - 0.9) / pairs - 0.31;
      pipeXs.push(x, x + 0.62);
    }
    this.layoutMeta = { benchXs, benchW, benchL, benchZ, benchY: 0.80, trayTopY: 0.825,
      cropTopY: Math.min(H - 1.18, 3.18), pipeXs, legXs: [] };
    const pipe = this.refs.pipeMat = new THREE.MeshStandardMaterial({
      color: 0xc9d0d4, metalness: 0.67, roughness: 0.34, roughnessMap: this.metalMaps.roughnessMap,
      // Hydronic rail steel does not incandesce at greenhouse water temperatures.
      emissiveIntensity: 0,
    });
    const pipeStart = Math.max(-halfL + 0.22, rear - 0.60);
    const pipeEnd = Math.min(halfL - 0.97, front + 0.6);
    const legs = 1 + Math.ceil(benchL / 2.2), stands = 1 + Math.ceil((pipeEnd - pipeStart) / 2.2);
    for (const x of pipeXs) {
      const axis = pivot(x, 0.15, (pipeStart + pipeEnd) / 2);
      axis.scale.set(cfg.pipeDiameterMm / 51, cfg.pipeDiameterMm / 51, 1);
      tube(pipe, 0, 0, 0, 0.0255, pipeEnd - pipeStart, "z", axis);
      this.refs.pipes.push(axis);
      for (let i = 0; i < stands; i++) {
        const z = pipeStart + 0.12 + i * (pipeEnd - pipeStart - 0.24) / (stands - 1);
        box(dark, x, 0.021, z, 0.10, 0.016, 0.059);
        for (const sign of [-1, 1]) box(alloy, x + sign * 0.046, 0.089, z, 0.010, 0.126, 0.021);
        tube(dark, 0, 0, z - axis.position.z, 0.029, 0.035, "z", axis);
        // The band follows the pipe diameter. Axle ears are outside the bore.
        for (const side of [-1, 1]) box(dark, side * 0.036, 0, z - axis.position.z,
          0.016, 0.009, 0.021, 0, axis);
      }
    }
    const aoMat = new THREE.MeshBasicMaterial({
      map: this.contactAOTex, transparent: true, opacity: 0.37, depthWrite: false,
    });
    const grow = cfg.growPipeSpec && cfg.growPipeSpec !== "none";
    if (cfg.interLightPar > 0) this.refs.interLightMat = new THREE.MeshStandardMaterial({
      color: 0xe5cbdc, emissive: 0xfb78cf, emissiveIntensity: 0, roughness: 0.29,
    });
    for (const bx of benchXs) {
      box(dark, bx, 0.799, benchZ, benchW, 0.052, benchL);
      pane(aoMat, bx, 0.016, benchZ, benchW + 0.38, benchL + 0.31, [-pi / 2, 0, 0]);
      for (const side of [-1, 1]) {
        const edge = bx + side * (benchW / 2 + 0.016);
        beam(alloy, edge, 0.794, benchZ, 0.032, 0.079, benchL + 0.05);
        box(steel, edge + side * 0.017, 0.819, benchZ, 0.004, 0.008, benchL);
        box(alloy, bx, 0.794, benchZ + side * (benchL / 2 + 0.012), benchW, 0.077, 0.024);
        box(alloy, bx + side * benchW * 0.33, 0.751, benchZ, 0.077, 0.042, benchL);
        if (grow || cfg.interLightPar > 0) this._benchServices(k, edge, side);
      }
      // Solve inboard from the rim. Ø80 pipe, saddle, post and foot fit even for max diameter.
      const legX = sign => {
        const x = bx + sign * (benchW / 2 - 0.067);
        const nearest = pipeXs.find(px => Math.abs(px - x) < 0.105);
        return nearest === undefined ? x : nearest - sign * 0.108;
      };
      const left = legX(-1), right = legX(1), mid = (left + right) / 2, span = right - left;
      this.layoutMeta.legXs.push(left, right);
      for (let i = 0; i < legs; i++) {
        const z = rear + 0.16 + i * (benchL - 0.32) / (legs - 1);
        for (const x of [left, right]) {
          box(seal, x, 0.023, z, 0.085, 0.023, 0.082);
          box(alloy, x, 0.34, z, 0.049, 0.615, 0.049);
          box(dark, x, 0.063, z, 0.057, 0.049, 0.055);
        }
        box(alloy, mid, 0.34, z, span - 0.048, 0.03, 0.03);
        box(steel, mid, 0.655, z, span + 0.084, 0.042, 0.074);
        tube(alloy, bx, 0.703, z, 0.027, benchW - 0.027, "x");
        for (const sign of [-1, 1]) {
          const end = bx + sign * (benchW / 2 - 0.019);
          tube(dark, end, 0.703, z, 0.034, 0.021, "x");
          // Anti-tip keepers flank the transverse roller under the tray lip.
          box(dark, end + sign * 0.020, 0.743, z, 0.018, 0.045, 0.063);
          box(seal, end + sign * 0.025, 0.720, z, 0.013, 0.021, 0.044);
        }
      }
      // Bench feed manifold with stub-outs at the tray edge; shown as hardware, not a timed water shot.
      const z = front + 0.060;
      tube(seal, bx, 0.765, z, 0.013, benchW * 0.88, "x");
      tube(dark, bx, 0.597, z, 0.019, 0.337, "y");
      tube(seal, bx, 0.426, front - 0.091, 0.013, 0.321);
      tube(accent, bx, 0.438, z, 0.024, 0.049, "y");
      tube(seal, bx, 0.592, front - 0.25, 0.013, 0.348, "y");
      box(accent, bx, 0.594, z, 0.068, 0.041, 0.054);
      box(accent, bx + 0.039, 0.594, z + 0.036, 0.116, 0.015, 0.012);
      for (let i = -2; i <= 2; i++) {
        const x = bx + i * benchW * 0.20;
        tube(accent, x, 0.765, z, 0.018, 0.028, "x");
        tube(seal, x, 0.765, front + 0.035, 0.008, 0.056);
        tube(seal, x, 0.799, front + 0.042, 0.008, 0.083, "y");
        tube(seal, x, 0.836, front + 0.026, 0.008, 0.034);
      }
    }
  }

  _benchServices(k, edge, side) {
    const { cfg, dark, steel, alloy, box, tube, pivot } = k;
    const { benchL, benchZ } = this.layoutMeta;
    const grow = cfg.growPipeSpec && cfg.growPipeSpec !== "none";
    const lamp = this.refs.interLightMat;
    const x = edge + side * 0.059, len = benchL - 0.12;
    const lampRail = pivot(x, 1.20, benchZ), pipeRail = pivot(x, 1.06, benchZ);
    const supports = pivot(x + side * 0.041, 0.786, benchZ);
    this.refs.growManifolds.push({ lampRail, pipeRail, supports });
    if (lamp) {
      // Plug-connected sections, with the diffusing lens facing the aisle-side canopy.
      const segments = Math.ceil(len / 2.4), step = len / segments, length = step - 0.043;
      for (let i = 0; i < segments; i++) {
        const z = (i + 0.5) * step - len / 2;
        box(dark, 0, 0, z, 0.055, 0.046, length, 0, lampRail);
        box(lamp, -side * 0.029, 0, z, 0.008, 0.031, length - 0.042, 0, lampRail);
        for (const sign of [-1, 1]) box(steel, 0, 0, z + sign * length / 2, 0.057, 0.046, 0.013, 0, lampRail);
        if (i) tube(dark, side * 0.011, -0.009, z - step / 2, 0.005, 0.054, "z", lampRail);
      }
    }
    const r = cfg.growPipeSpec === "35" ? 0.0175 : 0.014;
    if (grow) {
      tube(this.refs.pipeMat, 0, 0, 0, r, len, "z", pipeRail);
      for (const end of [-1, 1]) {
        tube(alloy, 0, 0, end * (len / 2 - 0.024), r + 0.003, 0.042, "z", pipeRail);
        tube(dark, 0, 0, end * len / 2, r + 0.001, 0.013, "z", pipeRail);
      }
    }
    const count = Math.ceil(len / 2.3);
    for (let i = 0; i <= count; i++) {
      const z = (i / count - 0.5) * (len - 0.19);
      box(dark, edge + side * 0.052, 0.786, benchZ + z, 0.104, 0.029, 0.042);
      box(alloy, 0, 0.5, z, 0.016, 1, 0.023, 0, supports);
      if (grow) {
        tube(dark, 0, 0, z, r + 0.005, 0.029, "z", pipeRail);
        box(dark, side * 0.030, 0, z, 0.026, 0.012, 0.022, 0, pipeRail);
      }
      if (lamp) box(alloy, side * 0.035, 0, z, 0.02, 0.053, 0.037, 0, lampRail);
    }
  }

  _installLightsAndHAF(k) {
    const { W, L, H, halfW, halfL, cfg, spans, box, beam, tube, steel, alloy, dark, accent } = k;
    const { benchW, benchL, benchZ, benchXs } = this.layoutMeta;
    const ledY = Math.min(H - 1.05, 3.31), supportY = H - 0.715;
    const ledRows = cfg.ledCount ? Math.min(cfg.ledCount, cfg.ledRows || 2) : 0;
    const ledXs = [];
    if (ledRows) {
      const strips = this.refs.ledStripMat = new THREE.MeshStandardMaterial({
        color: 0xf0e8e9, roughness: 0.31, emissive: 0xff8ac5, emissiveIntensity: 0,
      });
      const left = benchXs[0], right = benchXs[benchXs.length - 1];
      const spread = Math.max(right - left + 0.5 * benchW, 0.45 * (ledRows - 1));
      for (let row = 0; row < ledRows; row++) {
        const lx = ledRows === 2 && left === -2.79 && right === 2.07 ? [-2.48, 1.77][row] :
          (left + right) / 2 + (ledRows === 1 ? 0 : (row / (ledRows - 1) - 0.5) * spread);
        ledXs.push(lx);
        const perRow = Math.floor(cfg.ledCount / ledRows) + (row < cfg.ledCount % ledRows ? 1 : 0);
        const pitch = benchL / perRow, len = Math.min(1.12, pitch * 0.88);
        box(alloy, lx, supportY, 0, 0.032, 0.036, L - 0.48);
        for (let i = 0; i < perRow; i++) {
          const z = benchZ + (i + 0.5 - perRow / 2) * pitch;
          beam(dark, lx, ledY, z, 0.17, 0.061, len);
          const length = len * 0.95;
          box(strips, lx, ledY - 0.039, z, 0.139, 0.018, length);
          this.refs.lampCenters.push({ x: lx, y: ledY - 0.048, z, length });
          for (let j = -2; j <= 2; j++) box(alloy, lx + j * 0.027, ledY + 0.037, z, 0.008, 0.017, length);
          for (const sign of [-1, 1]) {
            tube(alloy, lx, (supportY + ledY + 0.026) / 2, z + sign * len * 0.364,
              0.008, supportY - ledY - 0.061, "y");
            box(accent, lx, ledY, z + sign * (len / 2 - 0.007), 0.174, 0.064, 0.011);
          }
        }
      }
      const n = Math.max(1, Math.min(3, Math.ceil(L / 6)));
      for (let i = 0; i < n; i++) {
        const lamp = new THREE.PointLight(0xffadd7, 0, Math.max(8, W * 0.88), 1.65);
        lamp.position.set((left + right) / 2, ledY - 0.091, benchZ + ((i + 0.5) / n - 0.5) * benchL);
        this.ghRoot.add(lamp); this.refs.ledLights.push(lamp);
      }
    }
    const haf = cfg.hafFanSpec && cfg.hafFanSpec !== "none";
    if (ledRows || haf) {
      for (const z of k.trussZ) {
        const sz = Math.max(-halfL + 0.24, Math.min(halfL - 0.24, z));
        box(steel, 0, H - 0.674, sz, W - 0.14, 0.047, 0.046);
        for (const sign of [-1, 1]) {
          box(dark, sign * (halfW - 0.054), H - 0.674, sz, 0.094, 0.055, 0.056);
          box(alloy, sign * (halfW - 0.049), H - 0.588, sz, 0.022, 0.167, 0.025);
        }
      }
    }
    if (!haf) return;
    // Select free longitudinal lanes before adding hangers; allow extra rows on narrow spans.
    const slots = [];
    for (let x = -halfW + 0.49; x <= halfW - 0.49; x += 0.04) {
      if (ledXs.every(lx => Math.abs(lx - x) > 0.39)) { slots.push(x); x += 0.51; }
    }
    const n = Math.max(2, spans) * (cfg.hafFanSpec === "high" ? 2 : 1);
    const cols = Math.min(slots.length, Math.max(2, spans)), rows = Math.ceil(n / cols);
    const y = H - 0.908;
    for (let i = 0; i < n; i++) {
      const col = i % cols, row = Math.floor(i / cols);
      const x = slots[Math.floor((col + 0.5) / cols * slots.length)];
      const z = rows === 1 ? (col % 2 ? 0.18 : -0.18) * L : (row / (rows - 1) - 0.5) * 0.53 * L;
      if (!row) box(steel, x, H - 0.712, 0, 0.029, 0.029, L - 0.48);
      box(dark, x, y + 0.188, z, 0.443, 0.026, 0.037);
      for (const sign of [-1, 1]) {
        box(alloy, x + sign * 0.208, y + 0.092, z, 0.018, 0.190, 0.035);
        tube(dark, x + sign * 0.197, y, z, 0.022, 0.051, "x");
      }
      this._axialFan(k, x, y, z, 0.18, false, col % 2 === 0 ? -1 : 1);
    }
  }

  _axialFan(k, x, y, z, r, exhaust, direction = -1) {
    const { steel, alloy, dark, accent, seal, tube, box, pivot, add, pi, tau } = k;
    // Real through-bore duct with pitched, swept blades and concentric guard wires.
    const rotor = pivot(x, y, z), depth = exhaust ? 0.216 : 0.183;
    rotor.rotation.order = "YXZ";
    rotor.rotation.y = direction > 0 ? pi : 0;
    rotor.userData.direction = direction;
    add("drum", steel, x, y, z, r, depth, r, [pi / 2, 0, 0]);
    tube(dark, 0, 0, 0, r * 0.219, depth * 0.58, "z", rotor);
    tube(accent, 0, 0, depth * 0.33, r * 0.169, depth * 0.09, "z", rotor);
    const blades = exhaust ? 6 : 5;
    for (let i = 0; i < blades; i++) add("blade", exhaust ? alloy : dark, 0, 0, 0, r, r, r, i * tau / blades, rotor);
    for (const sign of [-1, 1]) {
      const face = z + sign * depth / 2;
      add("ring", alloy, x, y, face, r, r, r);
      if (exhaust && sign < 0) continue;
      const guardZ = face + sign * 0.014;
      for (let i = 1; i < 6; i++) {
        const rad = r * i / 6;
        add("wire", dark, x, y, guardZ, rad, rad, rad);
      }
      for (let j = 0; j < 6; j++) box(dark, x, y, guardZ, r * 2, 0.006, 0.006, j * pi / 6);
      tube(seal, x, y, guardZ, r * 0.089, 0.014);
    }
    (exhaust ? this.refs.fanBlades : this.refs.hafRotors).push(rotor);
  }

  _exhaustBay(k, x, y, width) {
    const { halfL, box, dark, alloy, steel, pivot, tube } = k;
    const z = -halfL;
    this._axialFan(k, x, y, z, 0.438, true);
    k.add("fanCollar", alloy, x, y, z + 0.094, 1, 1, 1);
    for (const sign of [-1, 1]) {
      box(alloy, x + sign * (width / 2 - 0.039), y, z - 0.052, 0.077, width, 0.353);
      box(steel, x, y + sign * (width / 2 - 0.039), z - 0.052, width - 0.147, 0.076, 0.353);
      for (const other of [-1, 1]) {
        const u = x + sign * 0.362, v = y + other * 0.362;
        box(dark, u, v, z + 0.106, 0.142, 0.069, 0.008, -sign * other * Math.PI / 4);
        tube(steel, u, v, z + 0.112, 0.014, 0.015);
      }
    }
    for (let i = 0; i < 8; i++) {
      const hingeY = y - 0.334 + i * 0.111;
      const vane = pivot(x, hingeY, z - 0.218);
      box(alloy, 0, -0.054, 0, 0.884, 0.112, 0.008, 0, vane);
      box(dark, 0, -0.107, 0.004, 0.884, 0.006, 0.009, 0, vane);
      for (const sign of [-1, 1]) tube(dark, x + sign * 0.440, hingeY, z - 0.218, 0.006, 0.018, "x");
      this.refs.louvers.push(vane);
    }
  }

  _padMaterials() {
    // Evaporative cellulose has cross-fluted corrugated layers. Repeating
    // diagonal passages rather than closed honeycomb cells visualize the air path.
    const honey = this._hardwareTexture(ctx => {
      ctx.fillStyle = "#583e2a"; ctx.fillRect(0, 0, 128, 128);
      for (const [slope, shade, highlight] of [
        [-0.5, "#815b3c", "#b48258"], [1, "#a37652", "#d3a474"],
      ]) {
        for (let x = -128; x <= 256; x += 16) {
          ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x + slope * 128, 128);
          ctx.lineWidth = 5; ctx.strokeStyle = shade; ctx.stroke();
          ctx.beginPath(); ctx.moveTo(x + 2, 0); ctx.lineTo(x + 2 + slope * 128, 128);
          ctx.lineWidth = 1.2; ctx.strokeStyle = highlight; ctx.stroke();
        }
      }
    }, 9, 7);
    this.refs.padMat = new THREE.MeshStandardMaterial({
      color: 0xd7af84, roughness: 0.89, map: honey, bumpMap: honey, bumpScale: 0.0035,
    });
    const water = this._hardwareTexture(ctx => {
      for (let i = 0; i < 68; i++) {
        const x = (i * 17) % 128, y = (i * 43) % 128;
        const grad = ctx.createLinearGradient(x, y, x, y + 24);
        grad.addColorStop(0, "rgba(169,213,238,0)"); grad.addColorStop(1, "rgba(197,238,251,0.88)");
        ctx.fillStyle = grad; ctx.fillRect(x, y, 1.6, 24);
      }
    }, 7, 3);
    this.refs.wetFilm = new THREE.MeshBasicMaterial({
      map: water, transparent: true, depthWrite: false, opacity: 0, side: THREE.DoubleSide,
    });
  }

  _padBay(k, x, width, height) {
    const { halfL, alloy, dark, steel, box, tube, pane, accent } = k;
    const y = 0.65 + height / 2, z = halfL, n = Math.max(1, Math.ceil(width / 1.2));
    box(this.refs.padMat, x, y, z, width - 0.07, height, 0.143);
    for (const side of [-1, 1]) {
      if (side > 0) pane(this.refs.wetFilm, x, y, z + 0.074, width - 0.07, height);
      box(alloy, x + side * (width / 2 - 0.022), y, z, 0.046, height, 0.184);
    }
    box(alloy, x, 0.57, z, width, 0.155, 0.247);
    box(dark, x, 0.645, z + 0.091, width - 0.04, 0.012, 0.037);
    box(steel, x, 0.71 + height, z, width, 0.12, 0.207);
    // The perforated distribution header feeds the top of the media; the
    // catch gutter below, not the glass ledge, takes return water to the sump.
    tube(dark, x, height + 0.703, z + 0.115, 0.021, width - 0.04, "x");
    tube(dark, x, 0.50, z + 0.149, 0.021, 0.109, "z");
    tube(dark, x, height + 0.703, z + 0.173, 0.015, 0.121, "z");
    for (let i = 1; i < n; i++) box(dark, x + width * (i / n - 0.5), y, z, 0.028, height, 0.18);
  }

  _padService(k) {
    // Schematic, serviceable recirculating installation outside the gable:
    // sump strainer/pump -> pressurized header -> wetted flutes -> gutter.
    const { cfg, halfW, halfL, H, box, tube, dark, accent, steel, seal } = k;
    const tankX = -halfW + 0.39, tankZ = halfL + 0.79;
    const pipeZ = halfL + 0.23, tankRight = tankX + 0.31;
    const first = -halfW + halfW / cfg.spans, last = -first;
    const supplyY = Math.min(2, H * 0.47) + 0.703;
    // Header also works for a single pad section at the center of the wall.
    const supplyX = tankX - 0.04, lineEnd = last + 0.013;
    box(dark, tankX, 0.233, tankZ, 0.62, 0.432, 0.52);
    box(steel, tankX, 0.459, tankZ, 0.657, 0.029, 0.562);
    box(seal, tankX + 0.14, 0.481, tankZ + 0.06, 0.205, 0.012, 0.191);
    tube(accent, tankX - 0.117, 0.528, tankZ - 0.044, 0.048, 0.123, "x");
    tube(steel, tankX - 0.173, 0.528, tankZ - 0.044, 0.054, 0.032, "x");
    tube(dark, supplyX, (0.55 + supplyY) / 2, pipeZ, 0.020, supplyY - 0.55, "y");
    tube(dark, supplyX, 0.55, (pipeZ + tankZ - 0.044) / 2, 0.018,
      tankZ - 0.044 - pipeZ, "z");
    tube(dark, (supplyX + lineEnd) / 2, supplyY, pipeZ, 0.016, lineEnd - supplyX, "x");
    tube(seal, (tankRight + lineEnd) / 2, 0.50, pipeZ - 0.033, 0.021,
      lineEnd - tankRight, "x");
    // Very narrow first bay can start before the tank side; keep its drop tied in.
    if (first < tankRight) tube(seal, (first + tankRight) / 2, 0.50, pipeZ - 0.033,
      0.021, tankRight - first, "x");
    tube(seal, tankRight, 0.50, (tankZ + pipeZ - 0.033) / 2, 0.021,
      tankZ - pipeZ + 0.033, "z");
    tube(seal, tankRight, 0.451, tankZ, 0.021, 0.103, "y");
  }

  _heatRecoveryUnit(k) {
    // Front service pocket: between the wet pad and the reserved end of the rail pipes.
    const { halfW, halfL, box, beam, dark, seal, steel, accent, alloy, cfg, tube } = k;
    const x = halfW - 0.93, z = halfL - 0.533, front = z - 0.278;
    const width = cfg.dehumSpec === "high" ? 1.05 : 0.912;
    for (const side of [-1, 1]) {
      box(seal, x + side * width * 0.37, 0.052, z, 0.091, 0.078, 0.54);
      box(alloy, x + side * (width / 2 - 0.027), 0.773, z, 0.055, 1.375, 0.54);
    }
    beam(steel, x, 0.767, z, width - 0.082, 1.343, 0.519);
    box(dark, x, 0.831, front, width - 0.08, 0.032, 0.038);
    box(accent, x, 1.428, front, width - 0.08, 0.037, 0.026);
    for (const v of [0.452, 1.145]) {
      box(seal, x - 0.057, v, front + 0.008, width - 0.275, 0.458, 0.023);
      // Low return feeds the cold coil; warmed dry air returns inside from
      // the fixed upper discharge. The internal heat-pump fan is concealed.
      for (let i = 0; i < 10; i++) {
        const grilleY = v - 0.199 + i * 0.044;
        box(alloy, x - 0.057, grilleY, front - 0.026, width - 0.295, 0.025, 0.025,
          [v > 1 ? -0.48 : 0.31, 0, 0]);
      }
    }
    // Condensate outlet and shallow trap dropping into a covered tundish.
    const drainX = x - width * 0.25, drainZ = front - 0.052;
    tube(seal, drainX, 0.252, drainZ + 0.047, 0.012, 0.095, "z");
    tube(seal, drainX, 0.173, drainZ, 0.012, 0.157, "y");
    tube(seal, drainX + 0.027, 0.099, drainZ, 0.012, 0.054, "x");
    tube(seal, drainX + 0.054, 0.116, drainZ, 0.012, 0.036, "y");
    tube(dark, drainX + 0.054, 0.043, drainZ, 0.038, 0.057, "y");
    const controlX = x + width / 2 - 0.129;
    box(dark, controlX, 1.219, front, 0.11, 0.192, 0.034);
    box(accent, controlX, 1.253, front - 0.018, 0.085, 0.075, 0.006);
    this.refs.dehumLedMat = new THREE.MeshStandardMaterial({
      color: 0x5de6a1, emissive: 0x49edaa, emissiveIntensity: 0.15,
    });
    tube(this.refs.dehumLedMat, controlX, 1.168, front - 0.019, 0.017, 0.012);
    for (const y of [0.45, 0.96]) box(alloy, controlX, y, front - 0.012, 0.027, 0.139, 0.039);
  }

  _updateHardware(simState, dtFrame, nowMs) {
    const r = this.refs, flux = simState.fluxes || {}, cfg = this.geomConfig;
    const dt = Math.min(0.08, Math.max(0, dtFrame ?? 1 / 60));
    const ease = 1 - Math.exp(-10 * dt);
    const pct = n => Math.max(0, Math.min(1, (n || 0) / 100));
    const follow = (x, target) => Math.abs(x - target) < 1e-5 ? target : x + (target - x) * ease;
    for (const v of r.leeVents) v.rotation.z = follow(v.rotation.z, (this._modelVentClosedZ.get(v) ?? 0) - 0.72 * pct(simState.ventLee));
    for (const v of r.windVents) v.rotation.z = follow(v.rotation.z, (this._modelVentClosedZ.get(v) ?? 0) + 0.72 * pct(simState.ventWind));
    for (const v of r.sideVents) v.rotation.z = follow(v.rotation.z, v.userData.side * 0.68 * pct(flux.sideVentPct));
    for (const link of r.rackLinks) this._positionRack(link);
    for (const {rail,gear,isRoof,mid} of r.ventDrives) {
      gear.rotation.z = ((isRoof ? rail.position.x : rail.position.y) - mid) / .026;
    }
    for (const d of r.screenDrives) {
      // extShadeNow is the configured optical rating when cooling is called,
      // otherwise zero. 50%/70% denotes the fabric, not a partial rail stroke.
      const target = d.kind === "external" ? (cfg.extShadePct > 0 && flux.extShadeNow > 0 ? 1 : 0) :
        pct(d.kind === "energy" ? simState.es : simState.bs);
      const delta = target - d.travel;
      if (Math.abs(delta) > 0.00001) {
        const step = dt * (d.kind === "external" ? 1.37 : 1.65) * Math.min(1, Math.max(.24,Math.abs(delta)*8));
        d.travel += Math.sign(delta) * Math.min(Math.abs(delta), step);
      } else d.travel = target;
      d.uniforms.uTravel.value = d.cloth.userData.travel = d.travel;
      const distance = d.park + d.travel * (d.w - d.park);
      d.bar.position.x = d.cloth.position.x + distance;
      d.spindle.rotation.z = -distance / d.radius;
    }
    const ledFrac = pct(simState.led);
    // Custom GLBs may animate emissive indicators explicitly. Keep installed
    // procedural hydronic steel non-emissive: heat telemetry lives in the overlay.
    if (this._modelEmitterMaterials) {
      const { heating, lighting } = this._modelEmitterMaterials;
      for (const material of heating) material.emissiveIntensity = (simState.hReq || 0) * 1.25;
      for (const material of lighting) material.emissiveIntensity = ledFrac * 3.2;
    }
    if (r.ledStripMat && "emissiveIntensity" in r.ledStripMat) r.ledStripMat.emissiveIntensity = ledFrac * 3.2;
    for (const lamp of r.ledLights) lamp.intensity = ledFrac * 5;
    if (r.interLightMat) {
      const setting = Math.max(1, cfg.interLightPar || 0);
      const fraction = flux.interParNow == null ? 1 : Math.min(1, Math.max(0, flux.interParNow / setting));
      r.interLightMat.emissiveIntensity = flux.interLightActive ? 2.45 * fraction : 0;
    }
    const high = this.cropKey === "cherry_tomato" || this.cropKey === "cucumber";
    for (const m of r.growManifolds) {
      const y = m.lampRail.position.y = high ? 1.84 : 1.20;
      const p = m.pipeRail.position.y = high ? 1.59 : 1.06;
      m.supports.scale.y = (r.interLightMat ? y : p) - m.supports.position.y;
    }
    const exhaust = Math.max(0, flux.forcedVentM3M2H ?? cfg.forcedVentM3M2H ?? 0);
    const flow = exhaust + (flux.padFanActive ? (cfg.padFanSpec === "high" ? 36 : 25) : 0);
    // Illustrative shaft speed, not a calculated fan curve. Outside shutters
    // lift outward under air pressure; HAF circulates in opposite lanes.
    for (const rotor of r.fanBlades) if (flow > 0.1) rotor.rotation.z = (rotor.rotation.z - (8 + flow * 0.32) * dt) % (2 * Math.PI);
    for (const vane of r.louvers) vane.rotation.x = follow(vane.rotation.x, flow > 0.1 ? 1.29 : 0);
    for (const rotor of r.hafRotors) if (flux.hafActive !== false) {
      rotor.rotation.z = (rotor.rotation.z - dt * (cfg.hafFanSpec === "high" ? 11 : 7)) % (2 * Math.PI);
    }
    if (r.padMat) {
      const wet = !!flux.padFanActive;
      const t = 1 - Math.exp(-dt * (wet ? 3.5 : 1.1));
      r.wetFilm.opacity += ((wet ? 0.31 : 0) - r.wetFilm.opacity) * t;
      if (wet) r.wetFilm.map.offset.y = (r.wetFilm.map.offset.y + dt * 0.34) % 1;
      r.padMat.roughness = follow(r.padMat.roughness, wet ? 0.44 : 0.89);
      r.padMat.color.setHex(wet ? 0xa58968 : 0xd7af84);
    }
    if (r.dehumLedMat) r.dehumLedMat.emissiveIntensity = flux.dehumActive ? 2.65 : 0.06;
    if (r.hardwareSync) r.hardwareSync();
  }

  setCropType(cropKey) {
    const next = cropKey || "dwarf_tomato";
    if (next === this.cropKey) return;
    this.cropKey = next;
    this.currentDensity = -1;
    this._rebuildDwarfTomatoPots(this.lastDensity || 24, next);
  }

  _disposeCrops() {
    this._releaseGroup(this.plantsGroup);
    this._cropBatch = null;
    this._cropHeight = 0;
    this.refs.plants = [];
    this.currentDensity = -1;
  }

  _rebuildDwarfTomatoPots(densityPlantsM2, cropKeyOverride = null) {
    const key = cropKeyOverride || this.cropKey || "dwarf_tomato";
    const cucumber = key === "cucumber", lettuce = key === "lettuce";
    const vine = cucumber || key === "cherry_tomato";
    this.cropKey = key;
    this.lastDensity = densityPlantsM2;
    // Preserve the original density buckets and re-spacing cadence. Model
    // replacements must not reinterpret simulation density as a new site count.
    const bucketStep = vine ? 1 : 4;
    const bucket = Math.max(1, Math.round(densityPlantsM2 / bucketStep) * bucketStep);
    // A GLB can replace the entire building. Don't rebuild invisible benches
    // until setGeometryConfig explicitly restores the procedural scene.
    if (this.plantsGroup.parent !== this.ghRoot) return;
    if (this.currentDensity === bucket && this.currentCropKey === key) return;
    this._disposeCrops();
    this.currentDensity = bucket;
    this.currentCropKey = key;

    const { benchXs, benchW, benchL, benchZ, benchY, trayTopY, cropTopY } = this.layoutMeta;
    const tray = trayTopY ?? benchY+.0275;
    // Original rolling-bench layout and species-specific grid formulas.
    // The upgraded benches can compress geometry for clearance, but that
    // does not change the logical number of planting sites.
    const cfg = this.geomConfig, originalBenches = cfg.benchCount;
    const originalBenchW = Math.min(cfg.benchWidthM,
      Math.max(.85,(cfg.widthM - .8 - Math.max(0,originalBenches - 1)*.45) / originalBenches));
    const originalBenchL = Math.min(cfg.benchLengthM,cfg.lengthM - 1.4);
    let cols, rows;
    if (lettuce) {
      const factor = Math.sqrt(Math.max(12,Math.min(60,densityPlantsM2)) / 32.0);
      cols = Math.max(3,Math.min(6,Math.round((originalBenchW / .36)*factor)));
      rows = Math.max(6,Math.min(20,Math.round((originalBenchL / .48)*factor)));
    } else if (vine) {
      cols = 2;
      rows = Math.max(4,Math.min(12,Math.round((originalBenchL / (cucumber ? .95 : .72)) *
        Math.sqrt(Math.max(1,densityPlantsM2) / (cucumber ? 2.0 : 4.5)))));
    } else {
      const factor = Math.sqrt(Math.max(10,Math.min(60,densityPlantsM2)) / 36.0);
      cols = Math.max(2,Math.min(5,Math.round((originalBenchW / .52)*factor)));
      rows = Math.max(4,Math.min(18,Math.round((originalBenchL / .72)*factor)));
    }
    const columns = cols * originalBenches;
    const maxCols = Math.ceil(columns / benchXs.length);
    const span = benchW - (lettuce ? .18 : vine ? .06 : .22);
    const pitch = vine && maxCols === 2 ? benchW * .52 : span / maxCols;
    const run = benchL - (lettuce ? .22 : vine ? .36 : .28);
    // Keep full-size foliage inside the allocated cells even at the peak
    // of the original growth curves (which can reach above scale 1).
    const maxWidthScale = lettuce ? 1.29 : vine ? 1.10 : 1.20;
    const maxHeightScale = vine ? 1.04 : 1.20;
    const radius = Math.min(.48*Math.min(pitch,run/rows)/maxWidthScale,vine ? .42 : .18);
    const socket = lettuce ? .068 : vine ? .15 : Math.min(.137,1.72*radius);
    const base = tray + socket;
    const top = (cropTopY ?? Math.min(3.18,cfg.gutterHeightM-1.18)) - base - .018;
    const height = Math.min((top-.026)/maxHeightScale, vine ? (cucumber ? 2.75 : 2.55) : lettuce ? Math.min(.22,1.80*radius) : Math.min(.445,3.74*radius));
    const count = columns * rows;
    const sites = [], axes = [], beds = [], mt = new THREE.Matrix4();
    const instances = new Float32Array(count*16);
    let seed = 42;
    const random = () => ((seed = (Math.imul(seed,1664525) + 1013904223) >>> 0) / 4294967296);
    const boardRows = lettuce ? Array.from({length:rows},(_,j) => benchZ + ((j + .5)/rows - .5)*run) : [];
    for (let bed = 0; bed < benchXs.length; bed++) {
      // Feasible UI layouts keep the original grid on each bench. If a direct
      // caller supplies an infeasible footprint, spread the same logical grid
      // over the safe visible benches rather than dropping plants.
      const bedCols = Math.round(columns*(bed+1)/benchXs.length) - Math.round(columns*bed/benchXs.length);
      const boardCols = [];
      if (lettuce) beds.push({x:benchXs[bed],cols:boardCols,rows:boardRows});
      for (let i = 0; i < bedCols; i++) {
        const offset = vine && bedCols === 2 ? (i === 0 ? -.26 : .26)*benchW :
          ((i + .5)/bedCols - .5)*span;
        const x = benchXs[bed] + offset;
        axes.push(x);
        if (lettuce) boardCols.push(x);
        for (let j = 0; j < rows; j++) {
          const z = benchZ + ((j + .5)/rows - .5)*run;
          const yaw = vine ? Math.PI*(.25 + Math.floor(random()*4)*.5) + .21*(random()-.5) : random()*Math.PI*2;
          const start = sites.length*16;
          mt.makeRotationY(yaw).setPosition(x,base,z).toArray(instances,start);
          sites.push({x,z,start,score:0,level:0});
        }
      }
    }

    const opening=lettuce ? Math.min(.027,.68*radius) : 0;
    const spec = { lettuce, vine, cucumber, radius, height, socket, top, pitch, opening, tiny:count > 4200 };
    if (lettuce) addLettuceDeck(this.plantsGroup,beds,benchW,benchL,benchZ,tray,base,opening);
    if (vine) addCropChannels(this.plantsGroup,spec,axes,benchL-.09,benchZ,tray);
    const uniforms = {
      uCropScale: {value:new THREE.Vector4(.46,.25,.02,0)},
      uCropTime: {value:new THREE.Vector4(0,.016*radius,0,1/height)},
      uCropStyle: {value:new THREE.Vector4(key==="cherry_tomato" ? 1 : 0,cucumber ? 1 : 0,0,radius)}
    };
    const material = cropShaders(new THREE.MeshStandardMaterial({
      side:THREE.DoubleSide, vertexColors:true, roughness:.64, envMapIntensity:.65
    }),uniforms,false);
    const depth = cropShaders(new THREE.MeshDepthMaterial({
      side:THREE.DoubleSide, depthPacking:THREE.RGBADepthPacking
    }),uniforms,true);
    const lod = [0,1,2].map(detail => {
      const geo = createCropPrototype(spec,detail);
      const budget = detail === 2 ? 92000 : (count > 1200 ? 74000 : 90000);
      const capacity = detail ? Math.min(count,Math.max(1,Math.floor(3*budget/geo.index.count))) : count;
      const batch = new THREE.InstancedMesh(geo,material,capacity);
      batch.name = key + [" · canopy"," · row"," · specimen"][detail];
      batch.capacity = capacity;
      batch.customDepthMaterial = depth;
      batch.castShadow = !!detail || !spec.tiny;
      batch.receiveShadow = true;
      // LOD membership changes: do not reuse a cached sphere for an earlier set.
      batch.frustumCulled = false;
      batch.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      this.plantsGroup.add(batch);
      return batch;
    });
    this._cropBatch = {
      ...spec, base, sites, instances, lod, uniforms, candidates:[],
      eye:new THREE.Vector3(Infinity,0,0), aim:new THREE.Quaternion(), forward:new THREE.Vector3()
    };
    this.refs.plants = sites;
    this._trackIBL(this.plantsGroup);
    this._cropHeight = socket + height*.25;
    selectCropDetail(this._cropBatch,this.camera);
  }

  _updateCrops(state, nowMs, wind) {
    const crop = this._cropBatch;
    if (!crop) return;
    const { vine, lettuce, height, radius, socket, uniforms } = crop;
    const p = state.growthProgress ?? 0;
    // A once-over harvest clears the crop regardless of species. A batch
    // harvest can set the on-plant fruit mass to zero without clearing vines.
    const cleared = state.stage === "已清园采收";
    // The instanced shader consumes the original canopy scaling and phase
    // thresholds; wind and material variation do not alter crop state.
    const h = cleared ? 0 : lettuce ? .28 + .92*Math.pow(p,.75) :
      vine ? .12 + .92*Math.pow(p,.78) : .24 + .96*p;
    const width = cleared ? 0 : lettuce ? .24 + 1.05*Math.pow(p,.72) :
      vine ? .45 + .65*Math.pow(p,.65) : .28 + .92*Math.pow(p,.72);
    const mass = cleared ? 0 : (state.onPlantFruitKgM2 ?? 0);
    const fruit = p > .28 && mass > .02 ? Math.min(1.18,Math.max(.35,mass/1.6)) : 0;
    const blooming = !cleared && p > .20 && (vine || p < .78);
    this._cropHeight = socket + height*h;
    // High-wire cherry's hanging load controls retained fruit, not berry
    // diameter. Once berries ripen, a simulated pick never miniaturizes them.
    const cherry = vine && !crop.cucumber;
    uniforms.uCropScale.value.set(width,h,p,cherry && fruit > 0 ? 1 : fruit);
    uniforms.uCropStyle.value.z = cherry ? THREE.MathUtils.clamp((mass - .06)/.32,0,1) : 0;
    uniforms.uCropTime.value.set((nowMs || 0)*.00163,radius*(.010+.012*Math.min(1,(wind || 0)/8)),blooming ? 1 : 0,1/height);
    selectCropDetail(crop,this.camera);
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
    const revision = ++this._modelRevision;
    loader.load(url, (gltf) => {
      URL.revokeObjectURL(url);
      if (revision !== this._modelRevision) {
        this._releaseGroup(gltf.scene);
        return;
      }
      this._clearGreenhouse();
      this._resetHardwareRefs();
      const root = gltf.scene;
      const heating = new Set(), lighting = new Set();
      this._modelEmitterMaterials = { heating, lighting };
      root.traverse((obj) => {
        if (obj.name.startsWith("RoofVent_Lee_Pivot")) {
          this.refs.leeVents.push(obj);
          this._modelVentClosedZ.set(obj, obj.rotation.z);
        }
        if (obj.name.startsWith("RoofVent_Wind_Pivot")) {
          this.refs.windVents.push(obj);
          this._modelVentClosedZ.set(obj, obj.rotation.z);
        }
        const emitters = obj.name.startsWith("HeatingPipe") ? heating : obj.name.startsWith("LEDBar") ? lighting : null;
        if (obj.isMesh && obj.material && emitters) {
          for (const material of Array.isArray(obj.material) ? obj.material : [obj.material]) {
            if (material && "emissiveIntensity" in material) emitters.add(material);
          }
        }
      });
      this.ghRoot.add(root);
      this._trackIBL(root);
      if (onLoaded) onLoaded(file.name);
    }, undefined, (error) => {
      URL.revokeObjectURL(url);
      console.warn("[Greenhouse3D] Model not loaded:", error);
    });
  }

  _fitOverview() {
    // Project the four foundation corners and the shade gantry through the
    // actual canvas aspect. Do not reframe a manually orbited camera on resize.
    const cfg = this.geomConfig;
    const W = cfg.widthM, L = cfg.lengthM;
    const ridge = cfg.gutterHeightM + Math.min(1.15, 0.21 * W / cfg.spans);
    const top = ridge + (cfg.extShadePct ? 1.65 : 0.48);
    const target = this.controls.target.set(0, top * 0.41, 0);
    const axis = new THREE.Vector3(0.88, 0.49, 1).normalize();
    const right = new THREE.Vector3().crossVectors(this.camera.up, axis).normalize();
    const up = new THREE.Vector3().crossVectors(axis, right);
    const vTan = Math.tan(THREE.MathUtils.degToRad(this.camera.fov * 0.5));
    const hTan = Math.max(0.18, this.camera.aspect) * vTan;
    const corner = new THREE.Vector3();
    let distance = 0;
    for (const y of [0, top]) {
      const edge = y ? 0.18 : 1.2;
      for (const x of [-1, 1]) for (const z of [-1, 1]) {
        corner.set(x * (W / 2 + edge), y, z * (L / 2 + edge)).sub(target);
        distance = Math.max(distance, corner.dot(axis) + 1.055 * Math.max(
          Math.abs(corner.dot(up)) / vTan, Math.abs(corner.dot(right)) / hTan
        ));
      }
    }
    this.controls.maxDistance = Math.min(119, Math.max(46, distance * 1.7));
    this.camera.position.copy(target).addScaledVector(axis, Math.min(distance, 115));
    this.controls.update();
  }

  setCameraPreset(name) {
    this._autoFrame = name === "iso";
    if (this._autoFrame) { this._fitOverview(); return; }
    const { widthM: W, lengthM: L, gutterHeightM: H } = this.geomConfig;
    const { benchXs, benchZ, benchY } = this.layoutMeta;
    const midX = benchXs[Math.floor(benchXs.length / 2)] || 0;
    const spanScale = Math.max(W, L);
    const cropH = Math.max(0.12, this._cropHeight || 0.46);
    const front = benchZ + this.layoutMeta.benchL / 2;
    const offset = Math.min(1.35, Math.max(0.5, cropH * 0.65 + 0.4));
    const targetY = benchY + 0.58 * cropH;
    const aisleX = benchXs.length > 1 ? 0.5 * (midX + benchXs[Math.floor(benchXs.length / 2) - 1])
      : midX - this.layoutMeta.benchW / 2 - 0.4;
    const presets = {
      iso: { pos: [W * 1.26, H * 1.68, L * 1.38], target: [0, H * 0.34, 0] },
      aisle: { pos: [aisleX, 1.64, L * 0.43], target: [aisleX + 0.13, 1.25, benchZ - 1.5] },
      plant: { pos: [midX - 0.52 * offset, targetY + 0.41 * offset, Math.min(L * 0.5 - 0.38, front + offset)],
        target: [midX, targetY, front - 0.28] },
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
    if (this._autoFrame) this._fitOverview();

    if (this.highQuality && this.post) {
      const dpr = this.renderer.getPixelRatio();
      const rtW = Math.max(2, Math.floor(w * dpr));
      const rtH = Math.max(2, Math.floor(h * dpr));
      const bloomW = Math.max(2, Math.floor(rtW / 2));
      const bloomH = Math.max(2, Math.floor(rtH / 2));
      if (this.post.rtScene?.width === rtW && this.post.rtScene.height === rtH) return;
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
    if (this.plantsGroup.parent && (simState.densityPlantsM2 || activeCrop !== this.currentCropKey)) {
      this._rebuildDwarfTomatoPots(simState.densityPlantsM2 || this.lastDensity || 24, activeCrop);
    }

    this._updateHardware(simState, dtFrame, nowMs);
    if (this.refs.roofGlassMat) {
      this._updateOptics(simState, weather, dtFrame || 1 / 60, nowMs ?? performance.now());
    }

    // 4. Instanced canopy, growth, wind and harvest
    this._updateCrops(simState, nowMs, weather.wind);

    // 5. True Astronomical Sun, Volumetric Clouds & Rain
    const {elevation: elev, azimuth: az} = weather.sun;
    const smooth = THREE.MathUtils.smoothstep;
    const clamp = THREE.MathUtils.clamp;
    const dt = clamp(dtFrame || 1 / 60, 0.001, 0.10);
    const time = nowMs ?? performance.now();
    const ease = this._hadWeather ? 1 - Math.exp(-dt * 7) : 1;
    this._hadWeather = true;
    const cloud = clamp(weather.cloud ?? 0.3, 0, 1);
    const rain = clamp(weather.rainIntensity || 0, 0, 1);
    const snow = clamp(weather.snowIntensity || 0, 0, 1);
    const overcast = Math.max(smooth(cloud, 0.16, 1), rain, snow * 0.83);
    const day = smooth(elev, -0.13, 0.28);
    const beam = smooth(elev, 0, 0.16);
    const warm = smooth(elev, -0.13, 0.02) * (1 - smooth(elev, 0.02, 0.42)) * (1 - overcast);
    const radiant = Math.sqrt(clamp((weather.rad || 0) / 740, 0, 1.2));
    const solarDir = this._solarSky.uSolarDir.value;
    solarDir.set(Math.cos(elev) * Math.sin(az), Math.sin(elev), Math.cos(elev) * Math.cos(az));
    // Use the same astronomical vector for the disc and shadow direction.
    this.sunLight.position.copy(solarDir).multiplyScalar(42);
    const direct = beam * radiant * 3.05 * (1 - 0.91 * overcast);
    this.sunLight.intensity = elev <= 0 ? 0 :
      this.sunLight.intensity + (direct - this.sunLight.intensity) * ease;
    const tint = this._tint;
    const mix = this._mix;
    this._solarSky.uSolarVisibility.value = smooth(elev, -.0047, .014) *
      (1 - smooth(cloud, .44, .74)) * (1 - smooth(rain, .1, .60)) *
      (1 - smooth(snow, .1, .62)) * (1 - smooth(weather.fogDensity || 0, .003, .016));
    this._solarSky.uSolarColor.value.setHex(0xfff2dc)
      .lerp(mix.setHex(0xff8c45), 1 - smooth(elev, .005, .24));
    this.sunLight.color.lerp(tint.setHex(0xfff4e2).lerp(mix.setHex(0xff9959), warm), ease);
    this.hemiLight.color.lerp(tint.setHex(0xc8dcff).lerp(mix.setHex(0xeadcd6), warm), ease);
    this.hemiLight.groundColor.lerp(tint.setHex(0x868b75).lerp(mix.setHex(0xcad6e1), snow), ease);
    this.hemiLight.intensity += (0.16 + day * (0.57 + 0.44 * overcast) - this.hemiLight.intensity) * ease;

    // Cache shadow maps between small wind motions. Invalidate promptly on
    // simulated time jumps, geometry changes and large screen movements.
    const sunMoved = this._shadowSun.distanceToSquared(this.sunLight.position) > 0.018;
    const screen = (simState.es || 0) + (simState.bs || 0);
    if (sunMoved || Math.abs(screen - this._lastScreen) > 3 ||
        time - this._shadowTick > (this.highQuality ? 65 : 170)) {
      if (this.sunLight.intensity > 0.015 || !this.sunLight.shadow.map) {
        this.sunLight.shadow.needsUpdate = true;
        this._shadowSun.copy(this.sunLight.position);
        this._shadowTick = time;
        this._lastScreen = screen;
      }
    }

    tint.setHex(0x91c3e4).lerp(mix.setHex(0x9faeba), overcast)
      .lerp(mix.setHex(0x778892), rain).lerp(mix.setHex(0xd7e1ee), snow);
    this.scene.background.lerp(mix.setHex(0x0c172c).lerp(tint, day)
      .lerp(tint.setHex(0xebaf8a), warm * 0.72), ease);
    this.scene.fog.color.copy(this.scene.background);
    const density = weather.fogDensity || 0.0038 + rain * 0.009 + snow * 0.011;
    this.scene.fog.density += (density - this.scene.fog.density) * ease;
    this.starMat.opacity = (1 - smooth(elev, -0.18, -0.025)) * 0.62 * (1 - cloud);
    this.starPoints.visible = this.starMat.opacity > 0.02;

    // Exposure varies smoothly. Keep LEDs and highlights in linear HDR through
    // the opaque + glazing passes, followed by a single ACES output transform.
    const ev = 0.96 + 0.33 * (1 - day) + overcast * 0.06;
    this.renderer.toneMappingExposure += (ev - this.renderer.toneMappingExposure) * ease;
    const ibl = 0.097 + day * (0.78 - rain * 0.25 - overcast * 0.10 + snow * 0.08);
    if (Math.abs(this._ibl - ibl) > 0.0005) {
      this._ibl += (ibl - this._ibl) * ease;
      for (const [material, base] of this._iblScales) material.envMapIntensity = base * this._ibl;
    }
    const desiredEnv = snow > (this.activeEnvKey === "snow" ? 0.14 : 0.3) ? "snow" : this.activeRegionKey;
    if (desiredEnv !== this.activeEnvKey) this._applyEnvironmentKey(desiredEnv);
    tint.setHex(0xffffff).lerp(mix.setHex(0xa9bfd2), overcast)
      .lerp(mix.setHex(0x82909f), rain).lerp(mix.setHex(0xd9e6f3), snow);
    this.groundedSkyboxMat.color.lerp(mix.setHex(0x263a58).lerp(tint, day)
      .lerp(tint.setHex(0xffbc8d), warm * 0.68), ease);
    this.yardMat.color.lerp(tint.setHex(REGION_GROUND[this.activeRegionKey] || 0x849868)
      .lerp(mix.setHex(0xf3f7fd), smooth(snow, 0.08, 0.7)), ease);
    this._snowCover.value += (smooth(snow, 0.04, 0.6) - this._snowCover.value) * ease;
    this.yardMat.roughness = 0.95 - rain * 0.45;
    this.cloudTex.offset.x = (this.cloudTex.offset.x + (0.002 + (weather.wind || 0) * 0.0007) * dt) % 1;
    this.cloudDomeMat.opacity += (overcast * (0.16 + 0.72 * day) - this.cloudDomeMat.opacity) * ease;
    this.cloudDomeMesh.visible = this.cloudDomeMat.opacity > 0.015;
    this.cloudDomeMat.color.lerp(tint.setHex(0x19273d).lerp(mix.setHex(0xe0e8ee), day)
      .lerp(mix.setHex(0x637789), rain * day), ease);

    // Keep precipitation out of glass, open vents, and occupied bays.
    const { widthM, lengthM, gutterHeightM } = this.geomConfig;
    const wx = widthM / 2 + 0.9, wz = lengthM / 2 + 0.9;
    const top = gutterHeightM + Math.min(1.15, 0.21 * widthM / this.geomConfig.spans) + 1.8;
    // Falling 3D Rain Streaks (hidden completely when dry so zero sky artifacts appear!)
    this.rainMat.opacity = rain * 0.72;
    if (this.rainPoints) this.rainPoints.visible = rain > 0.05;
    if (rain > 0.05) {
      const rArr = this.rainGeo.attributes.position.array;
      const fall = 18.0 * dtFrame;
      const drift = (weather.wind || 0) * 0.45 * dtFrame;
      for (let i = 0; i < rArr.length; i += 3) {
        rArr[i] += drift;
        rArr[i + 1] -= fall;
        if (rArr[i + 1] < 0.2 || (rArr[i + 1] < top && Math.abs(rArr[i]) < wx && Math.abs(rArr[i + 2]) < wz)) {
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
        const drift = (0.8 + (weather.wind || 0) * 0.25) * dtFrame;
        for (let i = 0; i < sArr.length; i += 3) {
          sArr[i] += drift + Math.sin(nowMs * 0.0015 + i) * 0.025;
          sArr[i + 1] -= fall;
          if (sArr[i + 1] < 0.1 || Math.abs(sArr[i]) > 24 ||
              (sArr[i + 1] < top && Math.abs(sArr[i]) < wx && Math.abs(sArr[i + 2]) < wz)) {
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
      // Three.js skips tone mapping for intermediate non-XR targets.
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

      this.renderer.render(this.scene, this.camera);
    }
  }

  setPipeDiameter(mm) {
    const scale = Math.max(28, Math.min(80, Number(mm) || 51)) / 51;
    for (const p of this.refs.pipes) p.scale.set(scale, scale, 1);
    if (this.refs.hardwareSync) this.refs.hardwareSync();
  }

}
