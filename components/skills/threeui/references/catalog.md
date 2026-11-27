# ThreeUI Community Component Catalog

Generated from [MengTo/threeui](https://github.com/MengTo/threeui) (`@designcodeio/threeui`). Total entries: **104**.

## Quick Category Index

- [Landing Pages](#landing-pages) (2)
- [Hero](#hero) (3)
- [Three.js](#three-js) (20)
- [Backgrounds](#backgrounds) (29)
- [Buttons](#buttons) (20)
- [Text Animation](#text-animation) (14)
- [UI Elements](#ui-elements) (9)
- [Sections](#sections) (2)
- [CSS](#css) (5)

## Landing Pages

### Kage (`KageLandingPage`)
- **ID**: `kage-landing-page`
- **Import**: `import { KageLandingPage } from "@designcodeio/threeui/components/KageLandingPage"`
- **Runtime**: Full HTML + DOM/CSS + Three.js
- **Description**: The complete authored Kage temple experience, preserved as an interactive full-page document with its original navigation, scroll scenes, and local Three.js world.
- **Props / Controls**: `headingFont`, `bodyFont`, `headingWeight`, `bodyWeight`, `primaryColor`, `headingSize`, `bodySize`, `headingLetterSpacing`
- **Source**: `sources/src/shaders/landing-pages/LandingPages.tsx`, `sources/public/landing-pages/kage.html`, `sources/public/landing-pages/secret-pathways-assets/fonts.css`, `sources/public/landing-pages/secret-pathways-assets/three.min.js`

### Sketchbook (`MengToSketchbookLandingPage`)
- **ID**: `meng-to-sketchbook-landing-page`
- **Import**: `import { MengToSketchbookLandingPage } from "@designcodeio/threeui/components/MengToSketchbookLandingPage"`
- **Runtime**: Full HTML + DOM/CSS + JavaScript
- **Description**: A tactile personal portfolio built as a Singapore sketchbook, with nine illustrated plates, curled page turns, a draggable magnifying glass, zoom controls, a botanical paper atmosphere, and an editorial index.
- **Props / Controls**: `headingFont`, `bodyFont`, `headingWeight`, `bodyWeight`, `primaryColor`, `headingSize`, `bodySize`, `headingLetterSpacing`
- **Source**: `sources/src/shaders/landing-pages/LandingPages.tsx`, `sources/src/shaders/landing-pages/pageTypography.ts`, `sources/src/shaders/landing-pages/pageRecipes.ts`, `sources/public/landing-pages/meng-to-sketchbook.html`, `sources/public/landing-pages/meng-to-sketchbook/`

## Hero

### Complete Shelf (`CompleteShelfLandingPage`)
- **ID**: `complete-shelf-landing-page`
- **Import**: `import { CompleteShelfLandingPage } from "@designcodeio/threeui/components/CompleteShelfLandingPage"`
- **Runtime**: Full HTML + DOM/CSS + Three.js r165
- **Description**: The complete Working Volumes bookshelf page with all seven tools, its responsive editorial interface, and authored Three.js presentation.
- **Props / Controls**: `headingFont`, `bodyFont`, `headingWeight`, `bodyWeight`, `primaryColor`, `headingSize`, `bodySize`, `headingLetterSpacing`
- **Source**: `sources/src/shaders/landing-pages/LandingPages.tsx`, `sources/public/landing-pages/complete-shelf-v2.html`

### Bestsellers Book Showcase (`BestsellersBookShowcase`)
- **ID**: `bestsellers-book-showcase`
- **Import**: `import { BestsellersBookShowcase } from "@designcodeio/threeui/components/BestsellersBookShowcase"`
- **Runtime**: Full HTML + DOM/CSS + embedded media
- **Description**: The complete Field Manuals book showcase, preserved unchanged with its editorial layout, authored motion, interactions, and embedded media.
- **Props / Controls**: `headingFont`, `bodyFont`, `headingWeight`, `bodyWeight`, `primaryColor`, `headingSize`, `bodySize`, `headingLetterSpacing`
- **Source**: `sources/src/shaders/landing-pages/LandingPages.tsx`, `sources/public/landing-pages/bestsellers-book-showcase.html`

### Sylva (`SylvaHero`)
- **ID**: `sylva-hero`
- **Import**: `import { SylvaHero } from "@designcodeio/threeui/components/SylvaHero"`
- **Runtime**: Full HTML + DOM/CSS + local Three.js
- **Description**: The complete Sylva Living Green page, preserved with its Three.js scene, local typography, card imagery, and embedded liquid-metal buttons. The moss-root world with pale flowers, ferns, drifting pollen, the landing butterfly, and native liquid-metal controls behind the full hero layout.
- **Variants (1)**: `living-green`
- **Props / Controls**: `headingFont`, `bodyFont`, `headingWeight`, `bodyWeight`, `primaryColor`, `headingSize`, `bodySize`, `headingLetterSpacing`
- **Source**: `sources/src/shaders/landing-pages/LandingPages.tsx`, `sources/public/landing-pages/inner-green-3d.html`

## Three.js

### Sylva Living World (`SylvaLivingWorldScene`)
- **ID**: `sylva-living-world`
- **Import**: `import { SylvaLivingWorldScene } from "@designcodeio/threeui/components/SylvaLivingWorldScene"`
- **Runtime**: Three.js r149
- **Description**: The original procedural moss-root world with pale flowers, ferns, drifting pollen, scan light, and a landing butterfly.
- **Variants (1)**: `living-green`
- **Source**: `sources/src/shaders/sylva-living-world/SylvaLivingWorldScene.tsx`, `sources/src/shaders/sylva-living-world/sources/inner-green-3d.html`, `sources/src/shaders/sylva-living-world/sources/inner-green-assets/three.min.js`

### Temple Night (`TempleNightScene`)
- **ID**: `temple-night`
- **Import**: `import { TempleNightScene } from "@designcodeio/threeui/components/TempleNightScene"`
- **Runtime**: Three.js r149
- **Description**: Kage’s procedural Kyoto mountain temple after dark, with the exact authored architecture, rain, mist, leaves, pointer wisps, camera composition, and bloom pipeline.
- **Variants (1)**: `temple-night`
- **Source**: `sources/kage-github/index.html`, `sources/src/shaders/temple-night/templeNightRenderer.js`, `sources/src/shaders/temple-night/TempleNightScene.tsx`

### Landscape (`LandscapeScene`)
- **ID**: `landscape`
- **Import**: `import { LandscapeScene } from "@designcodeio/threeui/components/LandscapeScene"`
- **Runtime**: Three.js r149
- **Description**: A tower-free procedural terrain whose light, sky, fog, stars, rain, lightning, snow, grass, and stones move through seven authored environment states.
- **Variants (7)**: `sunrise`, `noon`, `sunset`, `night`, `rain`, `storm`, `snow`
- **Source**: `sources/src/shaders/japanese-tower/Towers.html`, `sources/scripts/generate-landscape.mjs`, `sources/src/shaders/landscape/LandscapeScene.tsx`, `sources/public/landscape.html`

### Country Towers (`JapaneseTowerLandscape`)
- **ID**: `japanese-tower`
- **Import**: `import { JapaneseTowerLandscape } from "@designcodeio/threeui/components/JapaneseTowerLandscape"`
- **Runtime**: Three.js r149 + Canvas 2D
- **Description**: Six country-specific towers assembling above a procedural landscape: Japanese, Chinese, Vietnamese, Thai, Khmer, and Ottoman.
- **Variants (6)**: `japan`, `china`, `vietnam`, `thailand`, `cambodia`, `turkey`
- **Source**: `sources/Towers.html`, `sources/src/shaders/japanese-tower/Towers.html`, `sources/src/shaders/japanese-tower/JapaneseTowerLandscape.tsx`, `sources/public/japanese-tower.html`

### Bookshelf (`BookshelfScene`)
- **ID**: `bookshelf`
- **Import**: `import { BookshelfScene } from "@designcodeio/threeui/components/BookshelfScene"`
- **Runtime**: Three.js r165
- **Description**: The exact seven-volume Bookshelf collection with its authored room, carousel shelf, individual cover artwork, foil, pages, inspection, opening, and page-turn system.
- **Source**: `sources/complete-shelf/index.html`, `sources/src/shaders/bookshelf/bookshelfRenderer.js`, `sources/src/shaders/bookshelf/BookshelfScene.tsx`

### Structure Flow (`StructureFlowCollection`)
- **ID**: `structure-flow`
- **Import**: `import { StructureFlowCollection } from "@designcodeio/threeui/components/StructureFlowCollection"`
- **Runtime**: Three.js r128–r160
- **Description**: Thirteen authored Three.js field studies collected as one family, spanning particle domes, horizons, orbital systems, matrices, topology, fluid fields, embers, and vortexes.
- **Variants (13)**: `structure-flow`, `emerald-horizon`, `orbital-sphere`, `dot-matrix`, `expanse-field`, `logic-core`, `dimensional-field`, `data-field`, `topology-field`, `nebula`, `fluid-field`, `ember-storm`, `flux-vortex`
- **Props / Controls**: `speed`, `pointSize`, `opacity`, `maskStart`, `maskSolid`
- **Source**: `sources/src/shaders/structure-flow/StructureFlowCollection.tsx`, `sources/Axiom-Structure-Flow (2).html`, `sources/src/shaders/structure-flow/structureFlowRenderer.ts`, `sources/src/shaders/structure-flow/StructureFlowBackground.tsx`, `sources/src/shaders/emerald-horizon/EmeraldHorizonBackground.tsx`, `sources/src/shaders/orbital-sphere/OrbitalSphereBackground.tsx`, `sources/src/shaders/dot-matrix/DotMatrixBackground.tsx`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`, `sources/src/shaders/neuform-isolated/NeuformCraftEffects.tsx`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`

### Emerald Horizon (`EmeraldHorizonBackground`)
- **ID**: `emerald-horizon` (variant of `structure-flow`)
- **Import**: `import { EmeraldHorizonBackground } from "@designcodeio/threeui/components/EmeraldHorizonBackground"`
- **Runtime**: Three.js r128
- **Description**: A deep emerald shader glow rising from an organic moving horizon.
- **Props / Controls**: `speed`, `waveScale`, `variation`, `hue`, `glow`, `vignette`
- **Source**: `sources/Lumina---Platform-Intelligence.html`, `sources/src/shaders/emerald-horizon/emeraldHorizonShaders.ts`, `sources/src/shaders/emerald-horizon/EmeraldHorizonBackground.tsx`

### Orbital Sphere (`OrbitalSphereBackground`)
- **ID**: `orbital-sphere` (variant of `structure-flow`)
- **Import**: `import { OrbitalSphereBackground } from "@designcodeio/threeui/components/OrbitalSphereBackground"`
- **Runtime**: Three.js r128
- **Description**: A violet particle synthesis sphere with six encrypted orbital rings and luminous data nodes.
- **Props / Controls**: `speed`, `particleSize`, `particleOpacity`, `orbitOpacity`, `hue`, `scale`, `haloOpacity`
- **Source**: `sources/Nexis-Dynamics-Global-Synthesis (1).html`, `sources/src/shaders/orbital-sphere/orbitalSphereRenderer.ts`, `sources/src/shaders/orbital-sphere/OrbitalSphereBackground.tsx`

### Dot Matrix (`DotMatrixBackground`)
- **ID**: `dot-matrix` (variant of `structure-flow`)
- **Import**: `import { DotMatrixBackground } from "@designcodeio/threeui/components/DotMatrixBackground"`
- **Runtime**: Three.js r128
- **Description**: A cyan breathing dot matrix with radial depth fade and smoothed pointer drift, extracted from the exact Neuform uplink background.
- **Props / Controls**: `speed`, `gridScale`, `mouseAmount`, `pulseSpeed`, `hue`, `radius`, `opacity`
- **Source**: `sources/Nexus-Core-Uplink (1).html`, `sources/src/shaders/dot-matrix/dotMatrixShaders.ts`, `sources/src/shaders/dot-matrix/DotMatrixBackground.tsx`

### Warp Field (`WarpFieldBackground`)
- **ID**: `warp-field`
- **Import**: `import { WarpFieldBackground } from "@designcodeio/threeui/components/WarpFieldBackground"`
- **Runtime**: Three.js r128
- **Description**: Nexus’s focused hero warp: 400 emerald additive streaks and 40 luminous tiles streaming through an authored deep-space fog field.
- **Variants (4)**: `streaks`, `letters`, `keycaps`, `hyperspace`
- **Props / Controls**: `speed`, `streakOpacity`, `tileOpacity`, `fov`, `hue`, `saturation`, `brightness`
- **Source**: `sources/Nexus-Edge-Compute.html`, `sources/src/shaders/warp-field/warpFieldRenderer.ts`, `sources/src/shaders/warp-field/WarpFieldBackground.tsx`

### Expanse Field (`ExpanseField`)
- **ID**: `expanse-field` (variant of `structure-flow`)
- **Import**: `import { ExpanseField } from "@designcodeio/threeui/components/ExpanseField"`
- **Runtime**: Three.js r128
- **Description**: The exact full-screen Three.js ShaderMaterial expanse isolated without editorial text or navigation.
- **Props / Controls**: `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/digital-expanse.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Logic Core (`LogicCoreField`)
- **ID**: `logic-core` (variant of `structure-flow`)
- **Import**: `import { LogicCoreField } from "@designcodeio/threeui/components/LogicCoreField"`
- **Runtime**: Three.js r136
- **Description**: The exact isometric platform, logic core, orbiting nodes, and source lighting without its card copy.
- **Props / Controls**: `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/platform-core.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Dimensional Field (`DimensionalField`)
- **ID**: `dimensional-field` (variant of `structure-flow`)
- **Import**: `import { DimensionalField } from "@designcodeio/threeui/components/DimensionalField"`
- **Runtime**: Three.js r128
- **Description**: The exact dimensional architecture background with both authored ShaderMaterials and complete Three.js scene.
- **Props / Controls**: `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/vanguard-dimensional.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Data Field (`DataField`)
- **ID**: `data-field` (variant of `structure-flow`)
- **Import**: `import { DataField } from "@designcodeio/threeui/components/DataField"`
- **Runtime**: Three.js r128
- **Description**: The exact global-data Three.js visual isolated from its dashboard frame and text content.
- **Props / Controls**: `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/vertex-9.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Topology Field (`TopologyField`)
- **ID**: `topology-field` (variant of `structure-flow`)
- **Import**: `import { TopologyField } from "@designcodeio/threeui/components/TopologyField"`
- **Runtime**: Three.js r128
- **Description**: The exact rotating topology graph, connections, and point pulse system from the selected source.
- **Props / Controls**: `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/nexus-topology.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Woven Cloth (`WovenCloth`)
- **ID**: `woven-cloth`
- **Import**: `import { WovenCloth } from "@designcodeio/threeui/components/WovenCloth"`
- **Runtime**: Three.js r160
- **Description**: A Three.js woven-cloth simulation with Woven Cloth typography printed into its procedural textile so every letter deforms with the fabric, and three companion cloths woven around the same Verlet sheet.
- **Variants (4)**: `woven-cloth`, `iridescent`, `atelier`, `washi`
- **Props / Controls**: `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/woven-cloth/WovenCloth.tsx`, `sources/src/shaders/neuform-isolated/NeuformCraftEffects.tsx`, `sources/src/shaders/neuform-isolated/sources/lumina-weavers-cloth.html`, `sources/src/shaders/woven-cloth/woven-cloth-iridescent.html`, `sources/src/shaders/woven-cloth/woven-cloth-atelier.html`, `sources/src/shaders/woven-cloth/woven-cloth-washi.html`

### Nebula (`NebulaBackground`)
- **ID**: `nebula` (variant of `structure-flow`)
- **Import**: `import { NebulaBackground } from "@designcodeio/threeui/components/NebulaBackground"`
- **Runtime**: Three.js r128
- **Description**: The exact indigo Three.js ShaderMaterial nebula with four-octave FBM, pointer drift, breathing light, and vignette.
- **Props / Controls**: `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/julian-vance-nebula.html`, `sources/src/shaders/neuform-isolated/NeuformCraftEffects.tsx`

### Fluid Field (`FluidFieldBackground`)
- **ID**: `fluid-field` (variant of `structure-flow`)
- **Import**: `import { FluidFieldBackground } from "@designcodeio/threeui/components/FluidFieldBackground"`
- **Runtime**: Three.js r128
- **Description**: A blue-violet fluid ShaderMaterial, isolated from the surrounding editor interface.
- **Props / Controls**: `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/aura-ui-fluid.html`, `sources/src/shaders/neuform-isolated/NeuformCraftEffects.tsx`

### Ember Storm (`EmberStorm`)
- **ID**: `ember-storm` (variant of `structure-flow`)
- **Import**: `import { EmberStorm } from "@designcodeio/threeui/components/EmberStorm"`
- **Runtime**: Three.js r160
- **Description**: The exact 12,000-particle Three.js ember vortex with additive heat grading, flicker, and visibility-aware lifecycle.
- **Props / Controls**: `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/aeonix-ember-storm.html`, `sources/src/shaders/neuform-isolated/NeuformCraftEffects.tsx`

### Flux Vortex (`FluxVortex`)
- **ID**: `flux-vortex` (variant of `structure-flow`)
- **Import**: `import { FluxVortex } from "@designcodeio/threeui/components/FluxVortex"`
- **Runtime**: Three.js r160
- **Description**: A blooming Three.js particle vortex with spiral filaments and post-process glow.
- **Props / Controls**: `speed`, `size`, `length`, `density`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/flux-vortex.html`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`

## Backgrounds

### Predictive Arc (`PredictiveArcCanvas`)
- **ID**: `predictive-arc`
- **Import**: `import { PredictiveArcCanvas } from "@designcodeio/threeui/components/PredictiveArcCanvas"`
- **Runtime**: Canvas 2D + Raw WebGL + Three.js r128
- **Description**: Eight animated arc, signal, ribbon, void, and halftone scenes collected in one Canvas 2D, raw-WebGL, and Three.js family.
- **Variants (8)**: `predictive`, `data-pixel`, `signal-particles`, `override-grid`, `ribbon-field`, `void-field`, `halftone-flow`, `amber-halftone`
- **Props / Controls**: `mode`, `speed`, `hue`, `saturation`, `brightness`
- **Source**: `sources/Axiom---Predictive-Search-Engine (3).html`, `sources/Axiom-Dynamic-Data-Orchestration.html`, `sources/src/shaders/predictive-arc/predictiveArcRenderer.ts`, `sources/src/shaders/data-pixel-arc/dataPixelArcRenderer.ts`, `sources/src/shaders/neuform-isolated/sources/signal-particles.html`, `sources/src/shaders/neuform-isolated/sources/override-grid.html`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`, `sources/src/shaders/ribbon-field/RibbonFieldBackground.tsx`, `sources/src/shaders/ribbon-field/ribbonFieldShaders.ts`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`, `sources/src/shaders/neuform-isolated/sources/void-protocol.html`, `sources/src/shaders/neuform-isolated/NeuformCraftEffects.tsx`, `sources/src/shaders/neuform-isolated/sources/nexus-unified-flow.html`, `sources/src/shaders/neuform-isolated/sources/amber-halftone.html`, `sources/src/shaders/predictive-arc/PredictiveArcCollection.tsx`, `sources/src/shaders/predictive-arc/PredictiveArcCanvas.tsx`

### Liquid Form (`LiquidFormBackground`)
- **ID**: `liquid-form`
- **Import**: `import { LiquidFormBackground } from "@designcodeio/threeui/components/LiquidFormBackground"`
- **Runtime**: Raw WebGL
- **Description**: A centered silver ray-marched liquid form with authored studio reflections and pointer-responsive camera drift.
- **Props / Controls**: `speed`, `morph`, `noiseScale`, `mouseAmount`, `metal`, `camera`, `tintHue`, `tintAmount`
- **Source**: `sources/V-E-L-O-X-Quantum-Engineered.html`, `sources/src/shaders/liquid-form/liquidFormShaders.ts`, `sources/src/shaders/liquid-form/LiquidFormBackground.tsx`

### CRT (`CrtBackground`)
- **ID**: `crt`
- **Import**: `import { CrtBackground } from "@designcodeio/threeui/components/CrtBackground"`
- **Runtime**: Raw WebGL + Canvas 2D
- **Description**: One sharpened curved-glass CRT tube driving four screens: the Matrix-era boot terminal, a monochrome film leader, a noise-torn blue signal fault, and an 8-bit console title.
- **Variants (4)**: `terminal`, `cinematic`, `blue-screen`, `nintendo`
- **Props / Controls**: `speed`, `typeSpeed`, `motion`, `hue`, `saturation`, `brightness`, `opacity`
- **Source**: `sources/ZION-Construct-Initialization (1).html`, `sources/src/shaders/crt/crtRenderer.ts`, `sources/src/shaders/crt/crtShaders.ts`, `sources/src/shaders/crt/crtScreens.ts`, `sources/src/shaders/crt/CrtBackground.tsx`

### Globe (`GlobeCollection`)
- **ID**: `energy-orb`
- **Import**: `import { GlobeCollection } from "@designcodeio/threeui/components/GlobeCollection"`
- **Runtime**: Raw WebGL + Canvas 2D
- **Description**: The original layered FBM energy sphere with translucent rim glow and depth-aware star field.
- **Variants (1)**: `energy-orb`
- **Props / Controls**: `speed`, `scale`, `smokeScale`, `smokeStrength`, `smokeSpeed`, `hue`, `saturation`, `glow`, `starDensity`, `starSpeed`, `starSize`, `brightness`, `opacity`
- **Source**: `sources/NXA-Decentralized-AI-Compute-Protocol (2).html`, `sources/src/shaders/globe/GlobeCollection.tsx`

### Spark Badge (`SparkBadge`)
- **ID**: `spark-badge`
- **Import**: `import { SparkBadge } from "@designcodeio/threeui/components/SparkBadge"`
- **Runtime**: Canvas 2D
- **Description**: A luminous credential badge held together by curl-noise embers, carved typography, rain occlusion, waterline sparks, and an adaptive particle field.
- **Variants (1)**: `badge`
- **Props / Controls**: `speed`, `particleAmount`, `rainAmount`, `turbulence`, `spread`
- **Source**: `sources/spark-badge.html`, `sources/src/shaders/spark-badge/spark-badge.html`, `sources/src/shaders/spark-badge/SparkBadge.tsx`

### Stream Convergence (`StreamConvergenceBackground`)
- **ID**: `stream-convergence` (variant of `portal-field`)
- **Import**: `import { StreamConvergenceBackground } from "@designcodeio/threeui/components/StreamConvergenceBackground"`
- **Runtime**: Raw WebGL
- **Description**: Three chromatically separated violet wavefronts crossing a rotated fluid field with the exact authored vignette.
- **Props / Controls**: `speed`, `fidelity`, `scale`, `hue`, `saturation`, `brightness`, `opacity`
- **Source**: `sources/Asynchronous-Stream-Convergence (1).html`, `sources/src/shaders/stream-convergence/streamConvergenceShaders.ts`, `sources/src/shaders/stream-convergence/StreamConvergenceBackground.tsx`

### Bell Field (`BellFieldBackground`)
- **ID**: `bell-field` (variant of `portal-field`)
- **Import**: `import { BellFieldBackground } from "@designcodeio/threeui/components/BellFieldBackground"`
- **Runtime**: Raw WebGL + Canvas 2D
- **Description**: A Chladni-inspired bell-mode field with authored nodal metal patterns, automatic strike rings, pointer drift, and rising foundry embers.
- **Props / Controls**: `speed`, `pointerAmount`, `strikeDuration`, `emberAmount`, `hue`, `saturation`, `brightness`, `opacity`
- **Source**: `sources/AURA-The-Frequency-of-Light.html`, `sources/src/shaders/bell-field/bellFieldShaders.ts`, `sources/src/shaders/bell-field/BellFieldBackground.tsx`

### Flow Field (`FlowField`)
- **ID**: `flow-field` (variant of `portal-field`)
- **Import**: `import { FlowField } from "@designcodeio/threeui/components/FlowField"`
- **Runtime**: Canvas 2D
- **Description**: A warm Canvas 2D flow field with 2,500 simplex-driven amber, gold, and coral particle trails plus pointer repulsion.
- **Props / Controls**: `speed`, `size`, `length`, `density`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/flow-field.html`, `sources/src/shaders/neuform-isolated/sources/flow-field.html`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`

### Elements (`ElementsCollection`)
- **ID**: `elements`
- **Import**: `import { ElementsCollection } from "@designcodeio/threeui/components/ElementsCollection"`
- **Runtime**: Raw WebGL2 + Canvas 2D
- **Description**: Water, lightning, fire, condensation, and a painterly generative tree collected as one elemental family across WebGL2 and Canvas 2D.
- **Variants (5)**: `elemental-water`, `elemental-lightning`, `elemental-flame`, `condensation`, `generative-tree`
- **Props / Controls**: `speed`, `size`, `particleAmount`, `hue`, `saturation`, `brightness`, `opacity`
- **Source**: `sources/elemental-marks.html`, `sources/src/shaders/elements/sources/elemental-marks.html`, `sources/src/shaders/elements/ElementsBackground.tsx`, `sources/src/shaders/elements/ElementsCollection.tsx`, `sources/generative-tree.html`, `sources/src/shaders/elements/sources/generative-tree.html`, `sources/src/shaders/elements/GenerativeTree.tsx`, `sources/src/shaders/condensation/condensationRenderer.ts`, `sources/src/shaders/condensation/CondensationBackground.tsx`

### Water Element (`ElementsBackground`)
- **ID**: `elemental-water` (variant of `elements`)
- **Import**: `import { ElementsBackground } from "@designcodeio/threeui/components/ElementsBackground"`
- **Runtime**: Raw WebGL2
- **Description**: A refracted OpenAI mark beneath pointer-driven circular ripples, cyan depth, and soft suspended particles.
- **Props / Controls**: `speed`, `size`, `particleAmount`, `hue`, `saturation`, `brightness`, `opacity`
- **Source**: `sources/elemental-marks.html`, `sources/src/shaders/elements/sources/elemental-marks.html`, `sources/src/shaders/elements/ElementsBackground.tsx`

### Lightning Element (`ElementsBackground`)
- **ID**: `elemental-lightning` (variant of `elements`)
- **Import**: `import { ElementsBackground } from "@designcodeio/threeui/components/ElementsBackground"`
- **Runtime**: Raw WebGL2
- **Description**: Violet fBm arcs crawl around the Anthropic contour while pointer proximity pulls the storm closer.
- **Props / Controls**: `speed`, `size`, `particleAmount`, `hue`, `saturation`, `brightness`, `opacity`
- **Source**: `sources/elemental-marks.html`, `sources/src/shaders/elements/sources/elemental-marks.html`, `sources/src/shaders/elements/ElementsBackground.tsx`

### Fire Element (`ElementsBackground`)
- **ID**: `elemental-flame` (variant of `elements`)
- **Import**: `import { ElementsBackground } from "@designcodeio/threeui/components/ElementsBackground"`
- **Runtime**: Raw WebGL2
- **Description**: Noise-driven flame ribbons and rising embers lick upward from the Claude mark edge.
- **Props / Controls**: `speed`, `size`, `particleAmount`, `hue`, `saturation`, `brightness`, `opacity`
- **Source**: `sources/elemental-marks.html`, `sources/src/shaders/elements/sources/elemental-marks.html`, `sources/src/shaders/elements/ElementsBackground.tsx`

### Condensation (`CondensationBackground`)
- **ID**: `condensation` (variant of `elements`)
- **Import**: `import { CondensationBackground } from "@designcodeio/threeui/components/CondensationBackground"`
- **Runtime**: Canvas 2D
- **Description**: A transparent field of growing condensation bubbles that merge, fall, and resolve into soft water splash rings.
- **Props / Controls**: `speed`, `dropAmount`, `opacity`
- **Source**: `sources/AetherGrid-Atmospheric-Vapor-Harvest-Array.html`, `sources/src/shaders/condensation/condensationRenderer.ts`, `sources/src/shaders/condensation/CondensationBackground.tsx`

### Generative Tree (`GenerativeTree`)
- **ID**: `generative-tree` (variant of `elements`)
- **Import**: `import { GenerativeTree } from "@designcodeio/threeui/components/GenerativeTree"`
- **Runtime**: Canvas 2D
- **Description**: A painterly branching tree grows from warm sienna to golden tips, sways with pointer wind, and sheds soft ambient motes.
- **Props / Controls**: `speed`, `size`, `particleAmount`, `hue`, `saturation`, `brightness`, `opacity`
- **Source**: `sources/generative-tree.html`, `sources/src/shaders/elements/sources/generative-tree.html`, `sources/src/shaders/elements/GenerativeTree.tsx`

### Ribbon Field (`RibbonFieldBackground`)
- **ID**: `ribbon-field` (variant of `predictive-arc`)
- **Import**: `import { RibbonFieldBackground } from "@designcodeio/threeui/components/RibbonFieldBackground"`
- **Runtime**: Raw WebGL
- **Description**: An exact cyan, indigo, and purple WebGL ribbon field resolved through an animated seven-pixel dot matrix.
- **Props / Controls**: `speed`, `pointerAmount`, `smoothing`, `hue`, `saturation`, `brightness`, `opacity`
- **Source**: `sources/Axiom-Technology-That-Powers.html`, `sources/src/shaders/ribbon-field/ribbonFieldShaders.ts`, `sources/src/shaders/ribbon-field/RibbonFieldBackground.tsx`

### Cloud Field (`CloudField`)
- **ID**: `cloud-field` (variant of `portal-field`)
- **Import**: `import { CloudField } from "@designcodeio/threeui/components/CloudField"`
- **Runtime**: Raw WebGL
- **Description**: The complete raw-WebGL cloud migration background isolated at its exact source renderer boundary.
- **Props / Controls**: `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/strata-cloud.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Void Field (`VoidField`)
- **ID**: `void-field` (variant of `predictive-arc`)
- **Import**: `import { VoidField } from "@designcodeio/threeui/components/VoidField"`
- **Runtime**: Raw WebGL
- **Description**: The exact transparent raw-WebGL void field, detached from the article and typography around it.
- **Props / Controls**: `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/void-protocol.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Halftone Flow (`HalftoneFlow`)
- **ID**: `halftone-flow` (variant of `predictive-arc`)
- **Import**: `import { HalftoneFlow } from "@designcodeio/threeui/components/HalftoneFlow"`
- **Runtime**: Raw WebGL
- **Description**: The exact red-orange raw-WebGL flow field resolved through its authored six-pixel halftone matrix.
- **Props / Controls**: `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/nexus-unified-flow.html`, `sources/src/shaders/neuform-isolated/NeuformCraftEffects.tsx`

### Constellation Field (`ConstellationField`)
- **ID**: `constellation-field`
- **Import**: `import { ConstellationField } from "@designcodeio/threeui/components/ConstellationField"`
- **Runtime**: Canvas 2D + Raw WebGL
- **Description**: A family of particle networks, gateways, interface lines, defense traces, and topographic fields gathered into one configurable collection.
- **Variants (8)**: `constellation-field`, `particle-drift`, `particle-network`, `gateway-flow`, `connectivity-graph`, `interface-lines`, `defense-lines`, `topo-field`
- **Props / Controls**: `mode`, `speed`, `size`, `strokeWidth`, `length`, `density`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/constellation-field/ConstellationField.tsx`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`, `sources/src/shaders/neuform-isolated/sources/constellation-field.html`, `sources/src/shaders/neuform-isolated/sources/particle-drift.html`, `sources/src/shaders/neuform-isolated/sources/particle-network.html`, `sources/src/shaders/neuform-isolated/sources/gateway-flow.html`, `sources/src/shaders/neuform-isolated/sources/connectivity-graph.html`, `sources/src/shaders/neuform-isolated/sources/interface-lines.html`, `sources/src/shaders/neuform-isolated/sources/defense-lines.html`, `sources/src/shaders/neuform-isolated/sources/topo-field.html`

### Particle Drift (`ParticleDrift`)
- **ID**: `particle-drift` (variant of `constellation-field`)
- **Import**: `import { ParticleDrift } from "@designcodeio/threeui/components/ParticleDrift"`
- **Runtime**: Canvas 2D
- **Description**: A soft particle drift field lifted from a compute-network hero stage.
- **Props / Controls**: `mode`, `speed`, `size`, `length`, `density`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/particle-drift.html`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`

### Particle Network (`ParticleNetwork`)
- **ID**: `particle-network` (variant of `constellation-field`)
- **Import**: `import { ParticleNetwork } from "@designcodeio/threeui/components/ParticleNetwork"`
- **Runtime**: Canvas 2D
- **Description**: A sharp, thin-stroke particle network field with crisp retina trails.
- **Props / Controls**: `mode`, `speed`, `size`, `length`, `density`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/particle-network.html`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`

### Portal Field (`PortalFieldCollection`)
- **ID**: `portal-field`
- **Import**: `import { PortalFieldCollection } from "@designcodeio/threeui/components/PortalFieldCollection"`
- **Runtime**: Three.js r134 + Raw WebGL + Canvas 2D
- **Description**: Five ambient field backgrounds collected across Three.js, raw WebGL, and Canvas 2D renderers.
- **Variants (5)**: `portal-field`, `cloud-field`, `flow-field`, `bell-field`, `stream-convergence`
- **Props / Controls**: `speed`, `size`, `length`, `density`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/portal-field/PortalFieldCollection.tsx`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`, `sources/src/shaders/neuform-isolated/sources/portal-field.html`, `sources/src/shaders/neuform-isolated/sources/flow-field.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`, `sources/src/shaders/neuform-isolated/sources/strata-cloud.html`, `sources/src/shaders/stream-convergence/StreamConvergenceBackground.tsx`, `sources/src/shaders/stream-convergence/streamConvergenceShaders.ts`, `sources/src/shaders/bell-field/BellFieldBackground.tsx`, `sources/src/shaders/bell-field/bellFieldShaders.ts`

### Amber Halftone (`AmberHalftone`)
- **ID**: `amber-halftone` (variant of `predictive-arc`)
- **Import**: `import { AmberHalftone } from "@designcodeio/threeui/components/AmberHalftone"`
- **Runtime**: Three.js r128
- **Description**: An animated amber-to-white halftone point field on a dark plane.
- **Props / Controls**: `mode`, `speed`, `size`, `length`, `density`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/amber-halftone.html`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`

### Laser (`LaserCollection`)
- **ID**: `matrix-field`
- **Import**: `import { LaserCollection } from "@designcodeio/threeui/components/LaserCollection"`
- **Runtime**: Raw WebGL
- **Description**: Four pointer-reactive laser scenes spanning a preserved matrix junction, atmospheric blade, vanishing array, and halftone relay.
- **Variants (4)**: `matrix-field`, `atmospheric-blade`, `vanishing-array`, `halftone-relay`
- **Props / Controls**: `speed`, `size`, `length`, `density`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/laser/LaserCollection.tsx`, `sources/src/shaders/laser/LaserVariants.tsx`, `sources/src/shaders/laser/laserShaders.ts`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`, `sources/src/shaders/neuform-isolated/sources/matrix-field.html`

### Gateway Flow (`GatewayFlow`)
- **ID**: `gateway-flow` (variant of `constellation-field`)
- **Import**: `import { GatewayFlow } from "@designcodeio/threeui/components/GatewayFlow"`
- **Runtime**: Canvas 2D
- **Description**: A black-stage flow canvas with streaming gateway trajectories.
- **Props / Controls**: `mode`, `speed`, `size`, `length`, `density`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/gateway-flow.html`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`

### Connectivity Graph (`ConnectivityGraph`)
- **ID**: `connectivity-graph` (variant of `constellation-field`)
- **Import**: `import { ConnectivityGraph } from "@designcodeio/threeui/components/ConnectivityGraph"`
- **Runtime**: Canvas 2D
- **Description**: A light-mode connectivity graph canvas with animated node links.
- **Props / Controls**: `mode`, `speed`, `size`, `length`, `density`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/connectivity-graph.html`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`

### Interface Lines (`InterfaceLines`)
- **ID**: `interface-lines` (variant of `constellation-field`)
- **Import**: `import { InterfaceLines } from "@designcodeio/threeui/components/InterfaceLines"`
- **Runtime**: Canvas 2D
- **Description**: A faint interface line-field background for dense system UI stages.
- **Props / Controls**: `mode`, `speed`, `size`, `length`, `density`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/interface-lines.html`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`

### Defense Lines (`DefenseLines`)
- **ID**: `defense-lines` (variant of `constellation-field`)
- **Import**: `import { DefenseLines } from "@designcodeio/threeui/components/DefenseLines"`
- **Runtime**: Canvas 2D
- **Description**: A crimson defense-line canvas field behind a high-contrast hero stage.
- **Props / Controls**: `mode`, `speed`, `size`, `length`, `density`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/defense-lines.html`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`

### Topo Field (`TopoField`)
- **ID**: `topo-field` (variant of `constellation-field`)
- **Import**: `import { TopoField } from "@designcodeio/threeui/components/TopoField"`
- **Runtime**: Raw WebGL
- **Description**: A raw-WebGL topography field with flowing elevation bands.
- **Props / Controls**: `mode`, `speed`, `size`, `length`, `density`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/topo-field.html`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`

## Buttons

### Shader Buttons (`ShaderButtons`)
- **ID**: `star-portal`
- **Import**: `import { ShaderButtons } from "@designcodeio/threeui/components/ShaderButtons"`
- **Runtime**: Raw WebGL + Canvas 2D + CSS
- **Description**: Six authored shader and canvas button treatments collected into one interactive family.
- **Variants (6)**: `star-portal`, `ignition-button`, `induction-button`, `plasma-button`, `tactile-button`, `thinking-button`
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/shader-buttons/ShaderButtons.tsx`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`, `sources/src/shaders/neuform-isolated/sources/imaginie-starfield.html`, `sources/src/shaders/neuform-isolated/sources/ignition-terminal.html`, `sources/src/shaders/neuform-isolated/sources/valence-core.html`, `sources/src/shaders/neuform-isolated/sources/aetheris-labs.html`, `sources/src/shaders/neuform-isolated/sources/nexus-tactile.html`, `sources/src/shaders/neuform-isolated/sources/thinking-button.html`

### Ignition Button (`IgnitionButton`)
- **ID**: `ignition-button` (variant of `star-portal`)
- **Import**: `import { IgnitionButton } from "@designcodeio/threeui/components/IgnitionButton"`
- **Runtime**: Raw WebGL + CSS
- **Description**: The exact raw-WebGL ambient field and tactile ignition button, without the surrounding terminal page.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/ignition-terminal.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Induction Button (`InductionButton`)
- **ID**: `induction-button` (variant of `star-portal`)
- **Import**: `import { InductionButton } from "@designcodeio/threeui/components/InductionButton"`
- **Runtime**: Raw WebGL + Canvas 2D
- **Description**: The exact kinetic induction background and raw-WebGL button isolated as one interactive effect.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/valence-core.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Plasma Button (`PlasmaButton`)
- **ID**: `plasma-button` (variant of `star-portal`)
- **Import**: `import { PlasmaButton } from "@designcodeio/threeui/components/PlasmaButton"`
- **Runtime**: Raw WebGL
- **Description**: The exact deep-blue laboratory field and luminous plasma button with its complete authored shader pair.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/aetheris-labs.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Tactile Button (`TactileButton`)
- **ID**: `tactile-button` (variant of `star-portal`)
- **Import**: `import { TactileButton } from "@designcodeio/threeui/components/TactileButton"`
- **Runtime**: Raw WebGL + Canvas 2D
- **Description**: The exact fluidic ambient background and tactile raw-WebGL button, isolated from page content.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/nexus-tactile.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Thinking Button (`ThinkingButton`)
- **ID**: `thinking-button` (variant of `star-portal`)
- **Import**: `import { ThinkingButton } from "@designcodeio/threeui/components/ThinkingButton"`
- **Runtime**: Canvas 2D
- **Description**: A Canvas 2D thinking state with a luminous blue trace orbiting a softly raised blue button.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/thinking-button.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Sliding Text CTA (`SlidingTextCta`)
- **ID**: `sliding-text-cta` (variant of `rectangle-buttons`)
- **Import**: `import { SlidingTextCta } from "@designcodeio/threeui/components/SlidingTextCta"`
- **Runtime**: DOM + CSS
- **Description**: A dark pill CTA whose label slides, blurs, and resolves into a crisp duplicate on hover.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/sliding-text-cta.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Floating Dots CTA (`FloatingDotsCta`)
- **ID**: `floating-dots-cta` (variant of `rectangle-buttons`)
- **Import**: `import { FloatingDotsCta } from "@designcodeio/threeui/components/FloatingDotsCta"`
- **Runtime**: DOM + CSS
- **Description**: A saturated blue CTA with a glass highlight and a continuous stream of floating light points.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/floating-dots-cta.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Launch Button (`LaunchButton`)
- **ID**: `launch-button` (variant of `rectangle-buttons`)
- **Import**: `import { LaunchButton } from "@designcodeio/threeui/components/LaunchButton"`
- **Runtime**: DOM + CSS
- **Description**: A warm amber launch control with tactile depth, a soft aura, and a compact lightning icon.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/launch-button.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Dot Border Button (`DotBorderButton`)
- **ID**: `dot-border-button` (variant of `rectangle-buttons`)
- **Import**: `import { DotBorderButton } from "@designcodeio/threeui/components/DotBorderButton"`
- **Runtime**: DOM + CSS
- **Description**: A bright creation CTA framed by four corner dots and sequentially drawn dashed border segments.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/dot-border-button.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Gradient CTA (`GradientCta`)
- **ID**: `gradient-cta` (variant of `rectangle-buttons`)
- **Import**: `import { GradientCta } from "@designcodeio/threeui/components/GradientCta"`
- **Runtime**: DOM + CSS
- **Description**: A sunlit amber pill CTA with inset highlights, deep elevation, and a rising hover sheen.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/gradient-cta.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Spinning Border Button (`SpinningBorderButton`)
- **ID**: `spinning-border-button` (variant of `rectangle-buttons`)
- **Import**: `import { SpinningBorderButton } from "@designcodeio/threeui/components/SpinningBorderButton"`
- **Runtime**: DOM + CSS
- **Description**: A compact graphite CTA that replaces its static edge with a rotating white border beam on hover.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/spinning-border-button.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Glassmorphism CTA (`GlassmorphismCta`)
- **ID**: `glassmorphism-cta` (variant of `rectangle-buttons`)
- **Import**: `import { GlassmorphismCta } from "@designcodeio/threeui/components/GlassmorphismCta"`
- **Runtime**: DOM + CSS
- **Description**: A glass pill CTA with a revolving highlight, advisor portrait, and a glowing generative-action icon.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/glassmorphism-cta.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Generate Button (`GenerateButton`)
- **ID**: `generate-button` (variant of `rectangle-buttons`)
- **Import**: `import { GenerateButton } from "@designcodeio/threeui/components/GenerateButton"`
- **Runtime**: DOM + CSS
- **Description**: A glossy generate control with prismatic borders, animated lettering, and an illuminated sparkle icon.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/generate-button.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Gradient Pill Button (`GradientPillButton`)
- **ID**: `gradient-pill-button` (variant of `rectangle-buttons`)
- **Import**: `import { GradientPillButton } from "@designcodeio/threeui/components/GradientPillButton"`
- **Runtime**: DOM + CSS
- **Description**: A restrained metallic lesson pill with a masked gradient edge, soft elevation, and arrow icon.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/gradient-pill-button.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Gradient Beam CTA (`GradientBeamCta`)
- **ID**: `gradient-beam-cta` (variant of `rectangle-buttons`)
- **Import**: `import { GradientBeamCta } from "@designcodeio/threeui/components/GradientBeamCta"`
- **Runtime**: DOM + CSS
- **Description**: A dark builder CTA with a rotating orange edge beam, drifting dot texture, and responsive glow.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/gradient-beam-cta.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Rectangle Buttons (`RectangleButtons`)
- **ID**: `rectangle-buttons`
- **Import**: `import { RectangleButtons } from "@designcodeio/threeui/components/RectangleButtons"`
- **Runtime**: DOM + CSS
- **Description**: Twenty-two authored rectangle-button and animated CTA treatments collected into one family.
- **Variants (22)**: `dark-pill`, `launch-button`, `dot-border-button`, `floating-dots-cta`, `sliding-text-cta`, `gradient-beam-cta`, `gradient-pill-button`, `generate-button`, `glassmorphism-cta`, `spinning-border-button`, `gradient-cta`, `lumen-cta`, `lumen-cta-ghost`, `trochil-signal`, `attune-thermal`, `tideform-outline`, `understory-arrow-pill`, `meridian-keycap-primary`, `meridian-keycap-secondary`, `halvorsen-arrow-pill`, `aster-glass-access`, `aster-glass-arrow`
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/rectangle-buttons/RectangleButtons.tsx`, `sources/remote-control.html`, `sources/src/shaders/section-elements/SectionElements.tsx`, `sources/src/shaders/section-elements/section-elements.css`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`, `sources/src/shaders/neuform-isolated/sources/launch-button.html`, `sources/src/shaders/neuform-isolated/sources/dot-border-button.html`, `sources/src/shaders/neuform-isolated/sources/floating-dots-cta.html`, `sources/src/shaders/neuform-isolated/sources/sliding-text-cta.html`, `sources/src/shaders/neuform-isolated/sources/gradient-beam-cta.html`, `sources/src/shaders/neuform-isolated/sources/gradient-pill-button.html`, `sources/src/shaders/neuform-isolated/sources/generate-button.html`, `sources/src/shaders/neuform-isolated/sources/glassmorphism-cta.html`, `sources/src/shaders/neuform-isolated/sources/spinning-border-button.html`, `sources/src/shaders/neuform-isolated/sources/gradient-cta.html`, `sources/src/shaders/lumen-cta/LumenCta.tsx`, `sources/src/shaders/lumen-cta/lumen-cta.css`, `sources/src/shaders/lumen-cta/sources/lumen.html`, `sources/halftone-bloom.html`

### Circle Buttons (`CircleButtons`)
- **ID**: `circle-buttons`
- **Import**: `import { CircleButtons } from "@designcodeio/threeui/components/CircleButtons"`
- **Runtime**: DOM + CSS
- **Description**: Three compact circular icon controls using the exact Dark Glass, Launch, and Dot Border material systems.
- **Variants (3)**: `play`, `plus`, `mail`
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/circle-buttons/CircleButtons.tsx`, `sources/src/shaders/circle-buttons/circle-buttons.css`

### Liquid Metal Button (`LiquidMetalButton`)
- **ID**: `liquid-metal-button`
- **Import**: `import { LiquidMetalButton } from "@designcodeio/threeui/components/LiquidMetalButton"`
- **Runtime**: Raw WebGL 2 + DOM/CSS
- **Description**: A prismatic liquid-metal control in Sign up pill, Liquid Orb, and configurable Play Circle variants, with pointer-following bloom and press ripples.
- **Variants (3)**: `play-circle`, `pill`, `circle`
- **Source**: `sources/src/shaders/liquid-metal-button/liquid-metal-button.html`, `sources/src/shaders/liquid-metal-button/LiquidMetalButton.tsx`

### Lumen CTA (`LumenCta`)
- **ID**: `lumen-cta` (variant of `rectangle-buttons`)
- **Import**: `import { LumenCta } from "@designcodeio/threeui/components/LumenCta"`
- **Runtime**: DOM + CSS
- **Description**: The Lumen call-to-action pill: a six-stop violet gradient running black to lilac, a hairline inner highlight, a soft cast glow, and the small open ring that trails the label.
- **Props / Controls**: `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/lumen-cta/LumenCta.tsx`, `sources/src/shaders/lumen-cta/lumen-cta.css`, `sources/src/shaders/lumen-cta/sources/lumen.html`

## Text Animation

### Typography Vortex (`TypographyVortexCanvas`)
- **ID**: `typography-vortex`
- **Import**: `import { TypographyVortexCanvas } from "@designcodeio/threeui/components/TypographyVortexCanvas"`
- **Runtime**: Canvas 2D
- **Description**: Sable’s complete rotating typography vortex with crisp prerendered rings, drifting glyphs, pointer dissolution, particle dust, and click suction — with dark and light surfaces.
- **Props / Controls**: `mode`, `speed`, `ringGrowth`, `opacity`, `dissolveRadius`, `particleAmount`, `suctionDuration`
- **Source**: `sources/ascii-page-transition-v1.html`, `sources/src/shaders/typography-vortex/typographyVortexRenderer.ts`, `sources/src/shaders/typography-vortex/TypographyVortexCanvas.tsx`, `sources/src/shaders/fonts/fragment-mono.woff2`

### Semantic Bloom (`SemanticBloom`)
- **ID**: `semantic-bloom`
- **Import**: `import { SemanticBloom } from "@designcodeio/threeui/components/SemanticBloom"`
- **Runtime**: Canvas 2D + DOM/CSS
- **Description**: A customizable Codex wordmark that draws a viscous particle organism toward its letters, illuminating the text as the network searches and reconnects.
- **Props / Controls**: `mode`, `text`, `size`, `opacity`
- **Source**: `sources/design-f0ebbe02-7d8a-41fd-9041-a1124185c27b.html`, `sources/src/shaders/semantic-bloom/sources/design-f0ebbe02-7d8a-41fd-9041-a1124185c27b.html`, `sources/src/shaders/semantic-bloom/SemanticBloom.tsx`

### Text Path Studies (`TextPathStudies`)
- **ID**: `globe-study`
- **Import**: `import { TextPathStudies } from "@designcodeio/threeui/components/TextPathStudies"`
- **Runtime**: Canvas 2D
- **Description**: Six interactive Canvas 2D typography studies spanning a globe, flowing outlines, morphing glyphs, cloth physics, ripples, and a particle sphere.
- **Variants (6)**: `globe-study`, `outline-typeflow`, `morphing-glyph-cloud`, `cloth-study`, `ripple-study`, `ball-study`
- **Props / Controls**: `mode`, `scale`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/text-on-a-path-ii.html`, `sources/text-on-a-path.html`, `sources/src/shaders/text-path-studies/TextPathStudies.tsx`

### Outline Typeflow (`OutlineTypeflow`)
- **ID**: `outline-typeflow` (variant of `globe-study`)
- **Import**: `import { OutlineTypeflow } from "@designcodeio/threeui/components/OutlineTypeflow"`
- **Runtime**: Canvas 2D
- **Description**: A continuous ring of letters traces a multi-loop symbol outline, accelerating under the pointer and bursting outward on click.
- **Props / Controls**: `mode`, `scale`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/text-on-a-path-ii.html`, `sources/src/shaders/text-path-studies/TextPathStudies.tsx`

### Morphing Glyph Cloud (`MorphingGlyphCloud`)
- **ID**: `morphing-glyph-cloud` (variant of `globe-study`)
- **Import**: `import { MorphingGlyphCloud } from "@designcodeio/threeui/components/MorphingGlyphCloud"`
- **Runtime**: Canvas 2D
- **Description**: A paired field of alphanumeric glyphs morphs between two radial symbol silhouettes with a lifted mid-turn scatter and pointer repulsion.
- **Props / Controls**: `mode`, `scale`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/text-on-a-path-ii.html`, `sources/src/shaders/text-path-studies/TextPathStudies.tsx`

### Cloth (`ClothStudy`)
- **ID**: `cloth-study` (variant of `globe-study`)
- **Import**: `import { ClothStudy } from "@designcodeio/threeui/components/ClothStudy"`
- **Runtime**: Canvas 2D
- **Description**: A Verlet sheet of letters hangs from six pegs, shearing every glyph with the live weave while pointer wind and direct grabbing deform the cloth.
- **Props / Controls**: `mode`, `scale`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/text-on-a-path-ii.html`, `sources/src/shaders/text-path-studies/TextPathStudies.tsx`

### Ripple (`RippleStudy`)
- **ID**: `ripple-study` (variant of `globe-study`)
- **Import**: `import { RippleStudy } from "@designcodeio/threeui/components/RippleStudy"`
- **Runtime**: Canvas 2D
- **Description**: A full-frame 24 × 24 glyph field where clicks send weighted typographic wavefronts through the seeded character grid on synchronized light and dark surfaces.
- **Props / Controls**: `mode`, `scale`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/text-on-a-path.html`, `sources/src/shaders/text-path-studies/TextPathStudies.tsx`

### Ball (`BallStudy`)
- **ID**: `ball-study` (variant of `globe-study`)
- **Import**: `import { BallStudy } from "@designcodeio/threeui/components/BallStudy"`
- **Runtime**: Canvas 2D
- **Description**: A full-frame sphere of 1,900 depth-sorted glyphs with hover acceleration and click-hit letters that break loose, fall, and regrow on synchronized light and dark surfaces.
- **Props / Controls**: `mode`, `scale`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/text-on-a-path.html`, `sources/src/shaders/text-path-studies/TextPathStudies.tsx`

### Intro Text (`ThreeUIIntro`)
- **ID**: `threeui-intro` (variant of `article-headings`)
- **Import**: `import { ThreeUIIntro } from "@designcodeio/threeui/components/ThreeUIIntro"`
- **Runtime**: DOM + CSS
- **Description**: The opening chromatic wordmark assembly, reduced to its first beat and rebranded with the ThreeUI wave mark and name.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/creator-studio-intro.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Particle Wordmark (`ParticleWordmark`)
- **ID**: `particle-wordmark` (variant of `article-headings`)
- **Import**: `import { ParticleWordmark } from "@designcodeio/threeui/components/ParticleWordmark"`
- **Runtime**: Canvas 2D
- **Description**: The Shaders wordmark materializes through a seeded field of drifting dots and squares, isolated from the source footer and synchronized across light and dark surfaces.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/epilude-footer.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Audio Wordmark (`AudioWordmark`)
- **ID**: `audio-wordmark` (variant of `article-headings`)
- **Import**: `import { AudioWordmark } from "@designcodeio/threeui/components/AudioWordmark"`
- **Runtime**: Canvas 2D + DOM/CSS
- **Description**: A portrait audio identity scene pairing two animated circular bar fields with a compact ThreeUI wordmark and icon lockup in synchronized light and dark modes.
- **Props / Controls**: `mode`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/audio-wordmark.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Gallery Heading (`GalleryHeading`)
- **ID**: `gallery-heading`
- **Import**: `import { GalleryHeading } from "@designcodeio/threeui/components/GalleryHeading"`
- **Runtime**: Canvas 2D
- **Description**: An oversized headline ringed by twelve 4:3 plates — one flat colour each, shaded by a procedural noise field rather than a gradient — that hold still until the pointer arrives, then orbit. Four galleries, each with its own field, typography, and direction.
- **Variants (4)**: `rising-diagonal`, `falling-diagonal`, `horizontal-sweep`, `vertical-loop`
- **Props / Controls**: `mode`, `font`, `weight`, `headlineSize`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/gallery-heading.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Neon Typography (`NeonTypography`)
- **ID**: `neon-sign` (variant of `article-headings`)
- **Import**: `import { NeonTypography } from "@designcodeio/threeui/components/NeonTypography"`
- **Runtime**: Canvas 2D
- **Description**: Hand-shaped neon lettering animated with a slow typographic breath and recurring electrical flicker — tubing geometry, electrodes, and bloom on a neutral field.
- **Props / Controls**: `mode`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/glassblown-neon.html`, `sources/src/shaders/neuform-isolated/NeuformCraftEffects.tsx`

### Article Headings (`TextAnimationCollection`)
- **ID**: `article-headings`
- **Import**: `import { TextAnimationCollection } from "@designcodeio/threeui/components/TextAnimationCollection"`
- **Runtime**: DOM/CSS + Canvas 2D
- **Description**: Three expressive text treatments collected in one family: a chromatic intro, a particle wordmark, and an audio-reactive identity lockup.
- **Variants (3)**: `threeui-intro`, `particle-wordmark`, `audio-wordmark`
- **Props / Controls**: `mode`, `duration`, `stagger`, `scrambleLength`, `preserveChance`, `tailChance`
- **Source**: `sources/ascii-page-transition-v1.html`, `sources/src/shaders/article-headings/TextAnimationCollection.tsx`, `sources/src/shaders/article-headings/articleHeadingDecode.ts`, `sources/src/shaders/article-headings/ArticleHeadings.tsx`, `sources/src/shaders/neuform-isolated/sources/glassblown-neon.html`, `sources/src/shaders/neuform-isolated/sources/creator-studio-intro.html`, `sources/src/shaders/neuform-isolated/sources/epilude-footer.html`, `sources/src/shaders/neuform-isolated/sources/audio-wordmark.html`, `sources/src/shaders/neuform-isolated/NeuformCraftEffects.tsx`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`, `sources/src/shaders/fonts/fragment-mono.woff2`

## UI Elements

### Character Carousel (`CharacterCarousel`)
- **ID**: `character-carousel`
- **Import**: `import { CharacterCarousel } from "@designcodeio/threeui/components/CharacterCarousel"`
- **Runtime**: DOM + CSS
- **Description**: Two authored editorial character-card carousels collected as a light filmstrip and a dark responsive wave.
- **Variants (2)**: `character-filmstrip`, `character-wave`
- **Props / Controls**: `speed`, `scale`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/character-filmstrip.html`, `sources/character-wave.html`, `sources/src/shaders/character-carousel/sources/character-filmstrip.html`, `sources/src/shaders/character-carousel/sources/character-wave.html`, `sources/src/shaders/character-carousel/CharacterCarousel.tsx`

### Character Filmstrip (`CharacterFilmstrip`)
- **ID**: `character-filmstrip` (variant of `character-carousel`)
- **Import**: `import { CharacterFilmstrip } from "@designcodeio/threeui/components/CharacterFilmstrip"`
- **Runtime**: DOM + CSS
- **Description**: A warm editorial character filmstrip with framed portraits, numbered identity footers, paper grain, and a looping perspective rail.
- **Props / Controls**: `speed`, `scale`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/character-filmstrip.html`, `sources/src/shaders/character-carousel/sources/character-filmstrip.html`, `sources/src/shaders/character-carousel/CharacterCarousel.tsx`

### Character Wave (`CharacterWave`)
- **ID**: `character-wave` (variant of `character-carousel`)
- **Import**: `import { CharacterWave } from "@designcodeio/threeui/components/CharacterWave"`
- **Runtime**: DOM + CSS
- **Description**: A dark dimensional character-card wave with colored tiles, responsive horizontal-to-vertical motion, and orientation toggling.
- **Props / Controls**: `speed`, `scale`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/character-wave.html`, `sources/src/shaders/character-carousel/sources/character-wave.html`, `sources/src/shaders/character-carousel/CharacterCarousel.tsx`

### Gallery (`Gallery`)
- **ID**: `gallery`
- **Import**: `import { Gallery } from "@designcodeio/threeui/components/Gallery"`
- **Runtime**: Three.js r149
- **Description**: The isolated Vantrix hero image ribbon: sixteen curved editorial panels orbiting a vertical cylindrical rail on a quiet paper grid.
- **Props / Controls**: `speed`, `scale`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/Vantrix Studio Landing Page Template.html`, `sources/src/shaders/gallery/Gallery.tsx`, `sources/src/shaders/gallery/gallery.css`, `sources/src/shaders/gallery/assets/gallery-1.webp`, `sources/src/shaders/gallery/assets/gallery-2.webp`, `sources/src/shaders/gallery/assets/gallery-3.webp`, `sources/src/shaders/gallery/assets/gallery-4.webp`, `sources/src/shaders/gallery/assets/gallery-5.webp`

### Engraved Certificate (`EngravedCertificate`)
- **ID**: `engraved-certificate`
- **Import**: `import { EngravedCertificate } from "@designcodeio/threeui/components/EngravedCertificate"`
- **Runtime**: Canvas 2D + DOM/CSS
- **Description**: A responsive engraved certificate: plate field, dual guilloche rosettes, and a drifting harmonic pass that auto-cycles through four cam states.
- **Props / Controls**: `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/kinetic-lathe-certificate.html`, `sources/src/shaders/neuform-isolated/NeuformCraftEffects.tsx`

### Diagnostics Panel (`DiagnosticsPanel`)
- **ID**: `diagnostics-panel`
- **Import**: `import { DiagnosticsPanel } from "@designcodeio/threeui/components/DiagnosticsPanel"`
- **Runtime**: Canvas 2D
- **Description**: Three diagnostic illustration variants — layered planes, node cubes, and a flowing mesh — each isolated without page chrome or copy.
- **Variants (3)**: `layers`, `nodes`, `flow`
- **Props / Controls**: `mode`, `speed`, `size`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/diagnostics-panel.html`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`

### Skeuomorphic Toggle (`SkeuomorphicToggleCollection`)
- **ID**: `skeuomorphic-toggle`
- **Import**: `import { SkeuomorphicToggleCollection } from "@designcodeio/threeui/components/SkeuomorphicToggleCollection"`
- **Runtime**: DOM/CSS + Three.js + Raw WebGL
- **Description**: Four takes on one switch: the preserved tactile skeuomorphic export plus flat modern, Three.js glass, and shader-lit treatments, each matching light and dark appearances automatically.
- **Variants (4)**: `skeuomorphic-toggle`, `modern`, `glass`, `shader`
- **Props / Controls**: `mode`, `speed`, `size`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/skeuomorphic-toggle.html`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`, `sources/src/shaders/skeuomorphic-toggle/SkeuomorphicToggleCollection.tsx`, `sources/src/shaders/skeuomorphic-toggle/ModernToggle.tsx`, `sources/src/shaders/skeuomorphic-toggle/GlassToggle.tsx`, `sources/src/shaders/skeuomorphic-toggle/glassToggleScene.ts`, `sources/src/shaders/skeuomorphic-toggle/ShaderToggle.tsx`, `sources/src/shaders/skeuomorphic-toggle/shaderToggleScene.ts`, `sources/src/shaders/skeuomorphic-toggle/shaderToggleGlsl.ts`, `sources/src/shaders/skeuomorphic-toggle/toggleMode.ts`

### Wireframe Forms (`WireframeForms`)
- **ID**: `wireframe-forms`
- **Import**: `import { WireframeForms } from "@designcodeio/threeui/components/WireframeForms"`
- **Runtime**: Canvas 2D
- **Description**: A family of rotating wireframe forms, with the cube, crossed cylinders, and nested sphere isolated as individual variants.
- **Variants (3)**: `cube`, `cylinders`, `sphere`
- **Props / Controls**: `mode`, `speed`, `size`, `length`, `density`, `opacity`, `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/wireframe-forms.html`, `sources/src/shaders/neuform-isolated/NeuformBatchEffects.tsx`

### Brand Orbs (`BrandOrbs`)
- **ID**: `brand-orbs`
- **Import**: `import { BrandOrbs } from "@designcodeio/threeui/components/BrandOrbs"`
- **Runtime**: Canvas 2D
- **Description**: Twenty-three animated brand marks rebuilt as small and medium dimensional dot orbs for AI status, product activity, and compact loading states.
- **Variants (23)**: `claude`, `openai`, `codex`, `cursor`, `gemini`, `figma`, `framer`, `react`, `swift`, `designcode`, `aura`, `dreamcut`, `ui`, `ux`, `css`, `ios`, `neuform`, `github`, `x`, `instagram`, `threads`, `linkedin`, `email`
- **Props / Controls**: `size`, `mode`, `speed`
- **Source**: `sources/brand-orbs-v2.html`, `sources/src/shaders/brand-orbs/sources/brand-orbs-v2.html`, `sources/src/shaders/brand-orbs/BrandOrbs.tsx`

## Sections

### Editorial Intro (`EditorialIntroSection`)
- **ID**: `editorial-intro` (variant of `saas-dark`)
- **Import**: `import { EditorialIntroSection } from "@designcodeio/threeui/components/EditorialIntroSection"`
- **Runtime**: DOM + CSS
- **Description**: A centered editorial intro built around a dimly lit device illustration, circuit traces, and oversized gradient typography.
- **Source**: `sources/Original HTML`, `sources/src/shaders/section-elements/SectionElements.tsx`, `sources/src/shaders/section-elements/section-elements.css`

### Newsletter Footer (`NewsletterFooterSection`)
- **ID**: `newsletter-footer` (variant of `saas-dark`)
- **Import**: `import { NewsletterFooterSection } from "@designcodeio/threeui/components/NewsletterFooterSection"`
- **Runtime**: DOM + CSS
- **Description**: A dark unbranded product footer with an inline newsletter form, oversized closing phrase, and compact legal navigation.
- **Source**: `sources/Original HTML`, `sources/src/shaders/section-elements/SectionElements.tsx`, `sources/src/shaders/section-elements/section-elements.css`

## CSS

### Performance Gauges (`PerformanceGauges`)
- **ID**: `performance-gauges`
- **Import**: `import { PerformanceGauges } from "@designcodeio/threeui/components/PerformanceGauges"`
- **Runtime**: DOM + CSS
- **Description**: Four layered CSS instruments — tachometer, speedometer, turbo boost, and EV power — each isolated to one full-bleed dial with polar tick geometry, scale bands, and a self-testing needle sweep.
- **Variants (4)**: `tachometer`, `speedometer`, `boost`, `power`
- **Props / Controls**: `hue`, `saturation`, `brightness`
- **Source**: `sources/src/shaders/neuform-isolated/sources/performance-gauges.html`, `sources/src/shaders/neuform-isolated/NeuformIsolatedEffects.tsx`

### Uplink Loader (`UplinkLoader`)
- **ID**: `uplink-loader`
- **Import**: `import { UplinkLoader } from "@designcodeio/threeui/components/UplinkLoader"`
- **Runtime**: DOM + CSS + JavaScript
- **Description**: A cinematic secure-uplink loader with stepped progress, illuminated telemetry ticks, neon readouts, technical corner markers, mirrored side rails, scanlines, and procedural grain.
- **Source**: `sources/src/shaders/uplink-loader/uplink-loader.html`, `sources/src/shaders/uplink-loader/UplinkLoader.tsx`

### Koi Studies (`KoiStudies`)
- **ID**: `koi-studies`
- **Import**: `import { KoiStudies } from "@designcodeio/threeui/components/KoiStudies"`
- **Runtime**: DOM + CSS 3D + Canvas 2D + WebGL
- **Description**: A tactile stack of three Japanese koi studies with CSS 3D depth, pointer tilt, drag and keyboard navigation, pixel-mask reveals, and animated halftone imagery.
- **Source**: `sources/public/synthralos-halftone.html`, `sources/src/shaders/koi-studies/KoiStudies.tsx`

### Animated Top Dock (`AnimatedTopDock`)
- **ID**: `animated-top-dock`
- **Import**: `import { AnimatedTopDock } from "@designcodeio/threeui/components/AnimatedTopDock"`
- **Runtime**: DOM + CSS + WebGL + Three.js r128
- **Description**: Sable’s proximity-spring menu in four fits: the authored centred dock, a modern command bar, a fitted pixel-terminal strip, and a vertical refracting Three.js glass rail.
- **Variants (4)**: `sable`, `modern`, `retro`, `glass`
- **Props / Controls**: `proximity`, `spring`, `damping`, `widthGrowth`, `heightGrowth`, `drop`
- **Source**: `sources/ascii-page-transition-v1.html`, `sources/src/shaders/animated-top-dock/topDockController.ts`, `sources/src/shaders/animated-top-dock/AnimatedTopDock.tsx`, `sources/src/shaders/animated-top-dock/retroPixelField.ts`, `sources/src/shaders/animated-top-dock/glassParticleField.ts`, `sources/src/shaders/fonts/fragment-mono.woff2`

### Sketchbook (`Sketchbook`)
- **ID**: `sketchbook`
- **Import**: `import { Sketchbook } from "@designcodeio/threeui/components/Sketchbook"`
- **Runtime**: DOM + CSS 3D
- **Description**: The exact Singapore paper sketchbook with nested-strip page curls, direct dragging, tilt, zoom, a movable magnifying glass, and its complete authored plate set.
- **Source**: `sources/sketchbook/index.html`, `sources/sketchbook/*`, `sources/src/shaders/sketchbook/sketchbookDocument.js`, `sources/src/shaders/sketchbook/Sketchbook.tsx`
