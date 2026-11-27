---
name: threeui
description: Open-source ThreeUI Community collection (MengTo/threeui, @designcodeio/threeui) of 100+ interactive Three.js, WebGL/GLSL shaders, animated backgrounds, hero sections, buttons, kinetic typography, and landing page templates with verified local source code. Use when building or integrating Three.js/WebGL visual effects, shader backgrounds, interactive 3D hero scenes, animated CTA buttons, or ThreeUI components into React, Next.js, or vanilla web projects.
---

# ThreeUI Community Component & Shader Skill

Panduan integrasi dan katalog lengkap komponen **ThreeUI Community** oleh Meng To ([`MengTo/threeui`](https://github.com/MengTo/threeui) | [threeui.com](https://threeui.com) | npm `@designcodeio/threeui`).

Skill ini dilengkapi salinan kode sumber resmi (MIT License) di direktori lokal `sources/` sehingga agen dapat membaca implementasi GLSL, Three.js, dan React yang asli tanpa mengarang shader atau API.

---

## 1. Struktur Referensi Lokal

- **Katalog Lengkap (100+ Komponen & Varian):** Baca [references/catalog.md](./references/catalog.md) untuk mencari nama komponen, `importName`, runtime, varian, props/controls, dan lokasi file sumber.
- **Kode Sumber Resmi (Read-Only):**
  - `sources/src/index.ts` — daftar lengkap export paket `@designcodeio/threeui`.
  - `sources/src/package-components/*.ts` — pemetaan nama export ke file implementasi.
  - `sources/src/shaders/` — implementasi asli React, Three.js, WebGL/GLSL, Canvas2D, dan CSS (`community.css`).

---

## 2. Dua Pola Integrasi

Pilih pola yang paling sesuai dengan proyek pengguna:

### A. Install via npm (`@designcodeio/threeui`) — Cepat untuk React 18/19
```bash
npm install @designcodeio/threeui three
```
Import subpath per komponen agar bundle tetap ringan:
```tsx
import { NebulaBackground } from "@designcodeio/threeui/components/NebulaBackground";
import "@designcodeio/threeui/style.css";

export function Hero() {
  return (
    <section className="relative min-h-screen overflow-hidden">
      <NebulaBackground />
      <div className="relative z-10">{/* Konten halaman */}</div>
    </section>
  );
}
```
> **Catatan Aset Full-HTML:** Komponen berbasis dokumen HTML penuh (misalnya `KageLandingPage`, `CompleteShelfLandingPage`, `JapaneseTowerLandscape`, `LandscapeScene`) membutuhkan file runtime di direktori `public/` proyek dari `node_modules/@designcodeio/threeui/lib-dist/assets/`, atau override prop `sourceUrl` / `assetBaseUrl` jika tersedia.

### B. Copy & Adapt dari Sumber Lokal (Zero Extra Package / Custom Stack)
Jika pengguna memakai vanilla JS, Laravel Blade, Vue, atau ingin memodifikasi warna, shader, dan interaksi secara bebas:
1. Cari komponen yang cocok di [references/catalog.md](./references/catalog.md).
2. Baca file implementasi aslinya di `sources/src/shaders/...` (jangan pernah mengarang kode GLSL atau props).
3. Salin dan sesuaikan hanya bagian yang dibutuhkan ke dalam proyek pengguna (sesuaikan palet warna brand, ukuran container, dan dependensi).

---

## 3. Kategori Utama

1. **Backgrounds**: `NebulaBackground`, `FluidFieldBackground`, `OrbitalSphereBackground`, `DotMatrixBackground`, `WarpFieldBackground`, `EmeraldHorizonBackground`, `RibbonFieldBackground`, `LiquidFormBackground`, `StreamConvergenceBackground`, `BellFieldBackground`, `CondensationBackground`, `CrtBackground`, `ConstellationField`, `FlowField`, `ParticleDrift`, `ParticleNetwork`, `FluxVortex`, `TopoField`, `VoidField`, `CloudField`, `EmberStorm`.
2. **Buttons & CTAs**: `LiquidMetalButton`, `LumenCta`, `ShaderButtons`, `RectangleButtons`, `CircleButtons`, `IgnitionButton`, `InductionButton`, `PlasmaButton`, `TactileButton`, `ThinkingButton`, `LaunchButton`, `DotBorderButton`, `SpinningBorderButton`, `GenerateButton`, `GradientPillButton`, `GradientCta`, `GradientBeamCta`, `GlassmorphismCta`, `SlidingTextCta`, `FloatingDotsCta`.
3. **Three.js Scenes & Worlds**: `GlobeCollection`, `ElementsCollection`, `PortalFieldCollection`, `StructureFlowCollection`, `LaserCollection`, `BookshelfScene`, `SylvaLivingWorldScene`, `TempleNightScene`, `LandscapeScene`, `JapaneseTowerLandscape`, `WovenCloth`, `KoiStudies`, `GenerativeTree`, `BrandOrbs`.
4. **Text Animation & Typography**: `TextAnimationCollection`, `TypographyVortexCanvas`, `TextPathStudies`, `OutlineTypeflow`, `MorphingGlyphCloud`, `NeonTypography`, `ParticleWordmark`, `AudioWordmark`, `ThreeUIIntro`, `GalleryHeading`.
5. **UI Elements & Sections**: `AnimatedTopDock`, `SkeuomorphicToggle`, `SparkBadge`, `UplinkLoader`, `PerformanceGauges`, `DiagnosticsPanel`, `EngravedCertificate`, `CharacterCarousel`, `CharacterFilmstrip`, `CharacterWave`, `Gallery`, `Sketchbook`, `EditorialIntroSection`, `NewsletterFooterSection`.
6. **Landing Pages & Hero**: `SylvaHero`, `KageLandingPage`, `CompleteShelfLandingPage`, `BestsellersBookShowcase`, `MengToSketchbookLandingPage`.

---

## 4. Aturan Kualitas, Performa & Aksesibilitas

1. **Verifikasi Sumber Lokal**: Selalu cek props, varian, dan kode shader di `references/catalog.md` dan `sources/src/shaders/` sebelum menulis integrasi. Jangan mengarang nama komponen atau prop.
2. **Cleanup WebGL & Animation Loop**: Pastikan `requestAnimationFrame` dibatalkan, event listener dilepas, dan `renderer.dispose()` / `geometry.dispose()` / `material.dispose()` dipanggil saat unmount.
3. **Performa & Responsivitas**: Batasi `devicePixelRatio` (misal `Math.min(window.devicePixelRatio, 2)`), hormati `prefers-reduced-motion`, dan pastikan canvas latar belakang tidak memblokir klik/scroll (`pointer-events-none` jika dekoratif) serta menjaga kontras teks HTML di atasnya.
4. **Sumber Read-Only**: Jangan mengubah file di dalam `sources/`. Untuk komponen ThreeUI Pro (tidak termasuk dalam edisi Community MIT), gunakan CLI resmi `npx @designcodeio/threeui-cli add <slug>` hanya jika pengguna memiliki akun Pro.
