---
name: react-bits
description: Curated collection of 60+ animated, interactive, and customizable React components by David Haz (DavidHDev/react-bits). Includes text animations (SplitText, BlurText, ShinyText, DecryptedText), interactive cards (TiltedCard, SpotlightCard), dynamic backgrounds (Hyperspeed, Waves, Ballpit, Squares), and creative UI widgets.
---

# React Bits Component & Animation Specialist

Spesialis integrasi komponen antarmuka animasi, efek teks interaktif, dan latar belakang visual dinamis berbasis pustaka open-source **React Bits** karya David Haz ([`DavidHDev/react-bits`](https://github.com/DavidHDev/react-bits) | [reactbits.dev](https://reactbits.dev)).

---

## 1. Filosofi & Pola Integrasi

React Bits mengusung pendekatan modular berbasis *copy-paste*, mirip dengan shadcn/ui:
- **Zero Heavy Bundles**: Hanya salin kode komponen yang benar-benar digunakan ke dalam direktori proyek (misal `components/react-bits/`).
- **Prinsip Ponytail & Karpathy**: Tidak ada runtime wrapper monolitik. Setiap komponen berdiri sendiri dengan dependensi minimal.
- **Fondasi Stack**: React 18+, Tailwind CSS, dan Framer Motion (dengan Three.js / WebGL opsional untuk background 3D tertentu).

---

## 2. Kategori Komponen Utama

### A. Text Animations
- **SplitText**: Memecah kata atau huruf dengan stagger animasi masuk yang halus (`animationFrom`, `animationTo`).
- **BlurText**: Efek fade-in berbasis filter blur bertahap per kata/karakter.
- **ShinyText**: Efek kilau teks metalik dinamis menggunakan CSS linear gradient mask.
- **DecryptedText**: Efek matrix / cyber hacker decryption yang mengungkap teks secara acak sebelum mencapai karakter target.
- **True Focus**: Efek lensa fokus interaktif yang mengikuti hover atau bergerak otomatis antar-kata.
- **CountUp**: Counter angka dinamis dengan easing presisi untuk statistik dan metrik.

### B. Interactive Components
- **SpotlightCard**: Kartu interaktif dengan efek glow/spotlight gradien yang mengikuti kursor mouse secara presisi.
- **TiltedCard**: Kartu 3D tilt yang merespons posisi mouse pengguna dengan kedalaman z-axis.
- **Dock**: Mac-style floating dock menu dengan pembesaran skala dinamis berbasis jarak kursor.
- **ElasticSlider**: Slider interaktif dengan fisika pegas elastis.
- **DecayCard**: Kartu swipe interaktif yang terlempar dengan inersia alami.

### C. Animated Backgrounds
- **Hyperspeed**: Efek terowongan cahaya berkecepatan tinggi dengan Three.js / Canvas.
- **Waves**: Gelombang kanvas interaktif yang merespons gerak kursor.
- **Squares**: Grid ubin retro interaktif yang menyala saat dilewati mouse.
- **Ballpit**: Fisika bola 3D interaktif yang memantul dan bereaksi terhadap sentuhan kursor.
- **Iridescence**: Shader kanvas fluida dengan warna prisma holografik.

---

## 3. Resep Penggunaan & Instalasi

### Dependensi Standar
```bash
npm install framer-motion clsx tailwind-merge
```

### Harmonisasikan dengan shadcn/ui & MCP
Gunakan MCP server `shadcn` (`npx shadcn@latest mcp`) untuk menyusun kerangka layout inti, kemudian sematkan komponen animasi `react-bits` untuk memperkuat daya tarik visual dan estetika antarmuka.
