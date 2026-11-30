import base64
import os

# Find the uploaded image file
img_path = None
for fname in os.listdir('.'):
    if fname.endswith(('.jpg', '.jpeg', '.png')):
        img_path = fname
        break

img_b64 = ""
if img_path:
    with open(img_path, "rb") as f:
        img_b64 = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode('utf-8')
else:
    img_b64 = "https://via.placeholder.com/300"

html_content = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>Rifky Jonathan Tambuwun | Personal Profile</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@0,600;0,700;1,600&display=swap" rel="stylesheet">
  <style>
    :root {{
      --forest-deep: #041d15;
      --forest-mid: #083326;
      --emerald-primary: #10b981;
      --emerald-light: #34d399;
      --emerald-glow: rgba(16, 185, 129, 0.35);
      --glass-white: rgba(255, 255, 255, 0.12);
      --glass-white-strong: rgba(255, 255, 255, 0.18);
      --glass-border: rgba(255, 255, 255, 0.28);
      --text-white: #ffffff;
      --text-soft: #e6f4ef;
      --text-muted: #b7ded0;
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      -webkit-tap-highlight-color: transparent;
    }}

    body {{
      font-family: 'Plus Jakarta Sans', sans-serif;
      background: radial-gradient(circle at top left, #0d4a36 0%, var(--forest-mid) 45%, var(--forest-deep) 100%);
      color: var(--text-white);
      min-height: 100vh;
      overflow: hidden;
      position: relative;
      user-select: none;
    }}

    /* Animated Ambient Background Orbs */
    .bg-orb {{
      position: fixed;
      border-radius: 50%;
      filter: blur(80px);
      z-index: 0;
      pointer-events: none;
      animation: floatOrb 14s ease-in-out infinite alternate;
    }}
    .orb-1 {{
      width: 340px;
      height: 340px;
      background: rgba(16, 185, 129, 0.25);
      top: -80px;
      left: -60px;
    }}
    .orb-2 {{
      width: 420px;
      height: 420px;
      background: rgba(5, 150, 105, 0.22);
      bottom: -100px;
      right: -80px;
      animation-delay: -5s;
    }}
    .orb-3 {{
      width: 240px;
      height: 240px;
      background: rgba(255, 255, 255, 0.08);
      top: 40%;
      left: 55%;
      animation-duration: 18s;
    }}

    @keyframes floatOrb {{
      0% {{ transform: translate(0, 0) scale(1); }}
      100% {{ transform: translate(35px, -35px) scale(1.12); }}
    }}

    /* Top Navigation Bar */
    .top-nav {{
      position: fixed;
      top: 16px;
      left: 50%;
      transform: translateX(-50%);
      z-index: 100;
      display: flex;
      gap: 6px;
      background: rgba(4, 29, 21, 0.72);
      backdrop-filter: blur(18px);
      -webkit-backdrop-filter: blur(18px);
      padding: 6px;
      border-radius: 999px;
      border: 1px solid var(--glass-border);
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
      max-width: 95vw;
      overflow-x: auto;
    }}

    .nav-btn {{
      background: transparent;
      border: none;
      color: var(--text-muted);
      font-family: inherit;
      font-size: 0.82rem;
      font-weight: 600;
      padding: 9px 16px;
      border-radius: 999px;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.35s cubic-bezier(0.22, 1, 0.36, 1);
    }}

    .nav-btn.active {{
      background: linear-gradient(135deg, var(--emerald-primary), #059669);
      color: #ffffff;
      box-shadow: 0 4px 15px var(--emerald-glow);
    }}

    .nav-btn:hover:not(.active) {{
      color: #ffffff;
      background: rgba(255, 255, 255, 0.1);
    }}

    /* Touch / Swipe Container */
    .pages-wrapper {{
      position: relative;
      width: 100vw;
      height: 100vh;
      z-index: 1;
      touch-action: pan-y;
    }}

    .page {{
      position: absolute;
      inset: 0;
      padding: 84px 20px 88px;
      overflow-y: auto;
      display: none;
      opacity: 0;
      transform: translateY(18px) scale(0.98);
      transition: opacity 0.45s ease, transform 0.45s cubic-bezier(0.22, 1, 0.36, 1);
    }}

    .page.active {{
      display: block;
      opacity: 1;
      transform: translateY(0) scale(1);
    }}

    .container {{
      max-width: 860px;
      margin: 0 auto;
      display: flex;
      flex-direction: column;
      gap: 20px;
    }}

    /* Glassmorphism Cards with High Contrast Readability */
    .glass-card {{
      background: linear-gradient(145deg, rgba(255, 255, 255, 0.15), rgba(255, 255, 255, 0.07));
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      border: 1px solid var(--glass-border);
      border-radius: 24px;
      padding: 26px;
      box-shadow: 0 16px 40px rgba(0, 0, 0, 0.28);
      transition: transform 0.3s ease, border-color 0.3s ease, background 0.3s ease;
    }}

    .glass-card:hover, .glass-card:active {{
      border-color: rgba(52, 211, 153, 0.65);
      background: linear-gradient(145deg, rgba(255, 255, 255, 0.19), rgba(255, 255, 255, 0.09));
    }}

    /* Staggered Point Animations */
    .anim-item {{
      opacity: 0;
      transform: translateY(22px);
    }}

    .page.active .anim-item {{
      animation: slideUpFade 0.65s cubic-bezier(0.22, 1, 0.36, 1) forwards;
    }}

    .delay-1 {{ animation-delay: 0.08s !important; }}
    .delay-2 {{ animation-delay: 0.18s !important; }}
    .delay-3 {{ animation-delay: 0.28s !important; }}
    .delay-4 {{ animation-delay: 0.38s !important; }}
    .delay-5 {{ animation-delay: 0.48s !important; }}
    .delay-6 {{ animation-delay: 0.58s !important; }}
    .delay-7 {{ animation-delay: 0.68s !important; }}

    @keyframes slideUpFade {{
      to {{
        opacity: 1;
        transform: translateY(0);
      }}
    }}

    /* Hero Profile Header */
    .hero-card {{
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      gap: 18px;
      padding: 32px 24px;
    }}

    @media (min-width: 680px) {{
      .hero-card {{
        flex-direction: row;
        text-align: left;
        padding: 32px 36px;
        gap: 28px;
      }}
    }}

    .avatar-ring {{
      position: relative;
      width: 145px;
      height: 145px;
      border-radius: 50%;
      padding: 5px;
      background: linear-gradient(135deg, #6ee7b7, var(--emerald-primary), #047857);
      box-shadow: 0 0 32px var(--emerald-glow);
      flex-shrink: 0;
      animation: pulseGlow 3.5s infinite ease-in-out;
    }}

    @keyframes pulseGlow {{
      0%, 100% {{ box-shadow: 0 0 24px rgba(16, 185, 129, 0.35); }}
      50% {{ box-shadow: 0 0 42px rgba(52, 211, 153, 0.65); }}
    }}

    .avatar-ring img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: top center;
      border-radius: 50%;
      border: 3px solid var(--forest-deep);
    }}

    .badge-pill {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: rgba(16, 185, 129, 0.22);
      border: 1px solid rgba(110, 231, 183, 0.45);
      color: #a7f3d0;
      padding: 5px 14px;
      border-radius: 999px;
      font-size: 0.78rem;
      font-weight: 700;
      letter-spacing: 0.4px;
      margin-bottom: 8px;
    }}

    h1 {{
      font-size: clamp(1.6rem, 4vw, 2.25rem);
      font-weight: 800;
      line-height: 1.2;
      color: #ffffff;
      text-shadow: 0 2px 10px rgba(0, 0, 0, 0.3);
      margin-bottom: 10px;
    }}

    .meta-grid {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      justify-content: center;
    }}

    @media (min-width: 680px) {{
      .meta-grid {{ justify-content: flex-start; }}
    }}

    .meta-chip {{
      background: rgba(4, 29, 21, 0.55);
      border: 1px solid rgba(255, 255, 255, 0.2);
      padding: 7px 14px;
      border-radius: 12px;
      font-size: 0.85rem;
      color: #f0fdf4;
      font-weight: 500;
    }}

    /* Section Titles */
    .section-header {{
      display: flex;
      align-items: center;
      gap: 12px;
      margin-bottom: 16px;
    }}

    .section-icon {{
      width: 40px;
      height: 40px;
      border-radius: 12px;
      background: linear-gradient(135deg, var(--emerald-primary), #047857);
      display: grid;
      place-items: center;
      font-size: 1.2rem;
      box-shadow: 0 6px 16px rgba(16, 185, 129, 0.35);
      flex-shrink: 0;
    }}

    h2 {{
      font-size: 1.35rem;
      font-weight: 800;
      color: #ffffff;
      letter-spacing: -0.2px;
    }}

    /* Readable Prose Box */
    .prose-box {{
      background: rgba(4, 29, 21, 0.48);
      border-radius: 18px;
      padding: 20px 22px;
      border: 1px solid rgba(255, 255, 255, 0.14);
      display: flex;
      flex-direction: column;
      gap: 14px;
    }}

    .prose-box p {{
      font-size: 0.97rem;
      line-height: 1.78;
      color: #f4fbf8;
      font-weight: 400;
    }}

    /* Timeline & List Items */
    .timeline {{
      display: flex;
      flex-direction: column;
      gap: 14px;
      position: relative;
      padding-left: 18px;
      border-left: 2px solid rgba(52, 211, 153, 0.4);
    }}

    .timeline-item {{
      position: relative;
      background: rgba(4, 29, 21, 0.52);
      border: 1px solid rgba(255, 255, 255, 0.18);
      border-radius: 16px;
      padding: 15px 18px;
      transition: transform 0.25s ease, border-color 0.25s ease;
    }}

    .timeline-item:hover, .timeline-item:active {{
      transform: translateX(6px);
      border-color: var(--emerald-light);
    }}

    .timeline-item::before {{
      content: '';
      position: absolute;
      left: -25px;
      top: 20px;
      width: 12px;
      height: 12px;
      border-radius: 50%;
      background: var(--emerald-light);
      box-shadow: 0 0 12px var(--emerald-light);
    }}

    .item-year {{
      display: inline-block;
      font-size: 0.76rem;
      font-weight: 700;
      color: #6ee7b7;
      background: rgba(16, 185, 129, 0.18);
      padding: 3px 10px;
      border-radius: 999px;
      margin-bottom: 6px;
    }}

    .item-title {{
      font-size: 1.02rem;
      font-weight: 700;
      color: #ffffff;
      line-height: 1.4;
    }}

    .item-sub {{
      font-size: 0.88rem;
      color: var(--text-soft);
      margin-top: 4px;
      line-height: 1.5;
    }}

    /* Achievement Cards */
    .award-grid {{
      display: grid;
      grid-template-columns: 1fr;
      gap: 14px;
    }}

    @media (min-width: 640px) {{
      .award-grid {{ grid-template-columns: 1fr 1fr; }}
    }}

    .award-card {{
      background: linear-gradient(135deg, rgba(16, 185, 129, 0.22), rgba(4, 29, 21, 0.6));
      border: 1px solid rgba(110, 231, 183, 0.4);
      border-radius: 18px;
      padding: 18px;
      transition: transform 0.3s ease;
    }}

    .award-card:hover {{
      transform: translateY(-4px);
    }}

    /* Interactive Skill & Talent Chips */
    .chips-wrap {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
    }}

    .skill-chip {{
      background: rgba(255, 255, 255, 0.14);
      border: 1px solid rgba(255, 255, 255, 0.28);
      color: #ffffff;
      padding: 10px 16px;
      border-radius: 14px;
      font-size: 0.9rem;
      font-weight: 600;
      display: inline-flex;
      align-items: center;
      gap: 8px;
      cursor: pointer;
      transition: all 0.25s cubic-bezier(0.22, 1, 0.36, 1);
    }}

    .skill-chip:hover, .skill-chip:active {{
      background: var(--emerald-primary);
      border-color: #a7f3d0;
      transform: translateY(-3px) scale(1.03);
      box-shadow: 0 8px 20px rgba(16, 185, 129, 0.35);
    }}

    /* Bible Verses */
    .verse-card {{
      background: rgba(4, 29, 21, 0.58);
      border-left: 4px solid var(--emerald-light);
      border-radius: 16px;
      padding: 18px 20px;
      margin-bottom: 14px;
    }}

    .verse-card:last-child {{
      margin-bottom: 0;
    }}

    .verse-ref {{
      font-weight: 800;
      font-size: 0.92rem;
      color: #6ee7b7;
      letter-spacing: 0.5px;
      margin-bottom: 6px;
      text-transform: uppercase;
    }}

    .verse-text {{
      font-family: 'Playfair Display', serif;
      font-style: italic;
      font-size: 1.05rem;
      line-height: 1.7;
      color: #ffffff;
    }}

    /* Contact Buttons */
    .contact-grid {{
      display: grid;
      grid-template-columns: 1fr;
      gap: 14px;
    }}

    @media (min-width: 600px) {{
      .contact-grid {{ grid-template-columns: 1fr 1fr; }}
    }}

    .contact-btn {{
      display: flex;
      align-items: center;
      gap: 14px;
      text-decoration: none;
      background: rgba(255, 255, 255, 0.16);
      border: 1px solid rgba(255, 255, 255, 0.32);
      padding: 18px 20px;
      border-radius: 18px;
      color: #ffffff;
      transition: all 0.3s ease;
    }}

    .contact-btn:hover, .contact-btn:active {{
      background: linear-gradient(135deg, var(--emerald-primary), #059669);
      transform: translateY(-3px);
      box-shadow: 0 12px 26px rgba(16, 185, 129, 0.38);
    }}

    .contact-icon {{
      width: 44px;
      height: 44px;
      border-radius: 12px;
      background: rgba(4, 29, 21, 0.55);
      display: grid;
      place-items: center;
      font-size: 1.3rem;
      flex-shrink: 0;
    }}

    /* Bottom Touch Controls & Page Indicator */
    .bottom-bar {{
      position: fixed;
      bottom: 16px;
      left: 50%;
      transform: translateX(-50%);
      z-index: 100;
      display: flex;
      align-items: center;
      gap: 14px;
      background: rgba(4, 29, 21, 0.78);
      backdrop-filter: blur(18px);
      -webkit-backdrop-filter: blur(18px);
      padding: 8px 18px;
      border-radius: 999px;
      border: 1px solid var(--glass-border);
      box-shadow: 0 10px 28px rgba(0, 0, 0, 0.4);
    }}

    .touch-arrow {{
      background: rgba(255, 255, 255, 0.14);
      border: 1px solid rgba(255, 255, 255, 0.25);
      color: #ffffff;
      width: 34px;
      height: 34px;
      border-radius: 50%;
      display: grid;
      place-items: center;
      cursor: pointer;
      font-weight: 700;
      transition: all 0.25s ease;
    }}

    .touch-arrow:hover, .touch-arrow:active {{
      background: var(--emerald-primary);
      transform: scale(1.08);
    }}

    .dots {{
      display: flex;
      gap: 8px;
      align-items: center;
    }}

    .dot {{
      width: 9px;
      height: 9px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.32);
      cursor: pointer;
      transition: all 0.3s ease;
    }}

    .dot.active {{
      width: 26px;
      background: var(--emerald-light);
      box-shadow: 0 0 10px var(--emerald-light);
    }}

    /* Custom Scrollbar */
    .page::-webkit-scrollbar {{
      width: 6px;
    }}
    .page::-webkit-scrollbar-thumb {{
      background: rgba(110, 231, 183, 0.35);
      border-radius: 999px;
    }}
  </style>
</head>
<body>
  <div class="bg-orb orb-1"></div>
  <div class="bg-orb orb-2"></div>
  <div class="bg-orb orb-3"></div>

  <!-- Top Navigation -->
  <nav class="top-nav" aria-label="Navigasi Halaman">
    <button class="nav-btn active" onclick="goToPage(0)">1. All About Me</button>
    <button class="nav-btn" onclick="goToPage(1)">2. Pendidikan & Prestasi</button>
    <button class="nav-btn" onclick="goToPage(2)">3. Organisasi & Bakat</button>
    <button class="nav-btn" onclick="goToPage(3)">4. Ayat & Kontak</button>
  </nav>

  <!-- Touch-Enabled Pages Wrapper -->
  <main class="pages-wrapper" id="pagesWrapper">
    
    <!-- PAGE 1: PROFILE & ALL ABOUT ME -->
    <section class="page active" id="page-0">
      <div class="container">
        <div class="glass-card hero-card anim-item delay-1">
          <div class="avatar-ring">
            <img src="{img_b64}" alt="Foto Profil Rifky Jonathan Tambuwun" />
          </div>
          <div>
            <span class="badge-pill">✨ Personal Profile</span>
            <h1>Rifky Jonathan Tambuwun</h1>
            <div class="meta-grid">
              <div class="meta-chip">📍 Tomohon, 04 September 2007</div>
              <div class="meta-chip">🏡 Sonder, Kab. Minahasa, Sulawesi Utara</div>
            </div>
          </div>
        </div>

        <div class="glass-card anim-item delay-2">
          <div class="section-header">
            <div class="section-icon">🌿</div>
            <h2>All about me</h2>
          </div>
          <div class="prose-box">
            <p class="anim-item delay-3">
              Halo! Perkenalkan, saya <strong>Rifky Jonathan Tambuwun</strong>, lahir di Tomohon pada 04 September 2007. Sebagai anak muda yang tumbuh di Tanah Minahasa, saya selalu percaya bahwa masa muda adalah waktu terbaik untuk terus belajar, aktif bertumbuh, dan memberikan kontribusi positif bagi lingkungan sekitar. Perjalanan saya dalam dunia organisasi mulai terasah secara nyata saat dipercaya mengemban tugas sebagai <strong>Koordinator Bidang Pelayanan SMA Negeri 1 Tomohon masa bakti 2024–2025</strong>. Dari pengalaman di lingkungan sekolah tersebut, saya belajar banyak tentang kerja sama tim, kedisiplinan, serta bagaimana merancang kegiatan yang bermanfaat bagi sesama pelajar.
            </p>
            <p class="anim-item delay-4">
              Langkah tersebut kemudian membawa saya bertumbuh ke ruang lingkup yang lebih luas di tingkat kota. Pada masa bakti 2025–2026, saya dipercaya menjabat sebagai <strong>Koordinator Bidang Pelayanan Umum dan Media Center Pelayanan Siswa Kristen Kota Tomohon</strong>, di mana saya banyak terlibat dalam koordinasi program pelayanan sekaligus pengelolaan informasi dan media komunikasi. Kepercayaan serta proses belajar yang terus berjalan akhirnya mengantarkan saya pada tanggung jawab yang lebih besar, yaitu mengemban amanah sebagai <strong>Wakil Ketua Pelayanan Siswa Kristen Kota Tomohon dari tahun 2026 hingga saat ini</strong>. Peran ini melatih saya untuk semakin sigap dalam memimpin, membangun komunikasi yang baik dengan banyak orang, dan memastikan setiap rencana berjalan dengan tertata.
            </p>
            <p class="anim-item delay-5">
              Di samping kesibukan berorganisasi dan melayani, saya juga memiliki ketertarikan yang besar di bidang ilmu pengetahuan dan eksplorasi akademik. Rasa ingin tahu serta ketekunan dalam belajar membawa saya meraih <strong>Honorable Mention 1 (Juara 4) Olimpiade Sains Nasional Tingkat Kabupaten/Kota Bidang Biologi pada tahun 2023</strong>, dan kembali berprestasi dengan meraih <strong>Honorable Mention 2 (Juara 5) Olimpiade Sains Nasional Tingkat Kabupaten/Kota Bidang Astronomi pada tahun 2024</strong>. Bagi saya, perpaduan antara pengalaman organisasi, pengelolaan media center, dan ketertarikan pada dunia sains membentuk cara berpikir yang seimbang—menjadikan saya pribadi yang teliti terhadap detail, komunikatif, terbuka pada hal-hal baru, dan selalu antusias menghadapi setiap tantangan ke depan.
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- PAGE 2: RIWAYAT PENDIDIKAN & PRESTASI AKADEMIK -->
    <section class="page" id="page-1">
      <div class="container">
        <div class="glass-card anim-item delay-1">
          <div class="section-header">
            <div class="section-icon">🏆</div>
            <h2>Prestasi Akademik</h2>
          </div>
          <div class="award-grid">
            <div class="award-card anim-item delay-2">
              <span class="item-year">Tahun 2023 • Bidang Biologi</span>
              <div class="item-title">Honorable Mention 1 (Juara 4)</div>
              <div class="item-sub">Olimpiade Sains Nasional Tingkat Kabupaten/Kota (OSN-K) Bidang Biologi</div>
            </div>
            <div class="award-card anim-item delay-3">
              <span class="item-year">Tahun 2024 • Bidang Astronomi</span>
              <div class="item-title">Honorable Mention 2 (Juara 5)</div>
              <div class="item-sub">Olimpiade Sains Nasional Tingkat Kabupaten/Kota (OSN-K) Bidang Astronomi</div>
            </div>
          </div>
        </div>

        <div class="glass-card anim-item delay-2">
          <div class="section-header">
            <div class="section-icon">🎓</div>
            <h2>Riwayat Pendidikan</h2>
          </div>
          <div class="timeline">
            <div class="timeline-item anim-item delay-3">
              <span class="item-year">Sekarang • Perguruan Tinggi</span>
              <div class="item-title">Universitas Sam Ratulangi Manado</div>
              <div class="item-sub">Fakultas Ekonomi dan Bisnis • Program Studi S1 Manajemen (Mahasiswa Manajemen)</div>
            </div>
            <div class="timeline-item anim-item delay-4">
              <span class="item-year">Sekolah Menengah Atas</span>
              <div class="item-title">SMA Negeri 1 Tomohon</div>
            </div>
            <div class="timeline-item anim-item delay-5">
              <span class="item-year">Sekolah Menengah Pertama</span>
              <div class="item-title">SMP Negeri 1 Sonder</div>
            </div>
            <div class="timeline-item anim-item delay-6">
              <span class="item-year">Sekolah Dasar</span>
              <div class="item-title">SD GMIM Sendangan Sonder</div>
            </div>
            <div class="timeline-item anim-item delay-7">
              <span class="item-year">Pendidikan Anak Usia Dini</span>
              <div class="item-title">TK/PAUD GMIM Imanuel Sendangan Sonder</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- PAGE 3: PENGALAMAN ORGANISASI, KEAHLIAN & BAKAT -->
    <section class="page" id="page-2">
      <div class="container">
        <div class="glass-card anim-item delay-1">
          <div class="section-header">
            <div class="section-icon">🤝</div>
            <h2>Pengalaman Organisasi</h2>
          </div>
          <div class="timeline">
            <div class="timeline-item anim-item delay-2">
              <span class="item-year">2026 – Sekarang</span>
              <div class="item-title">Wakil Ketua Pelayanan Siswa Kristen Kota Tomohon</div>
              <div class="item-sub">Memimpin koordinasi program pelayanan siswa tingkat kota dan tata kelola organisasi.</div>
            </div>
            <div class="timeline-item anim-item delay-3">
              <span class="item-year">2025 – 2026</span>
              <div class="item-title">Koordinator Bidang Pelayanan Umum & Media Center</div>
              <div class="item-sub">Pelayanan Siswa Kristen Kota Tomohon</div>
            </div>
            <div class="timeline-item anim-item delay-4">
              <span class="item-year">2024 – 2025</span>
              <div class="item-title">Koordinator Bidang Pelayanan</div>
              <div class="item-sub">SMA Negeri 1 Tomohon</div>
            </div>
            <div class="timeline-item anim-item delay-5">
              <span class="item-year">2023 – 2024</span>
              <div class="item-title">Anggota OSIS</div>
              <div class="item-sub">SMA Negeri 1 Tomohon</div>
            </div>
            <div class="timeline-item anim-item delay-6">
              <span class="item-year">2019 – 2020</span>
              <div class="item-title">Anggota OSIS</div>
              <div class="item-sub">SMP Negeri 1 Sonder</div>
            </div>
          </div>
        </div>

        <div class="glass-card anim-item delay-3">
          <div class="section-header">
            <div class="section-icon">💡</div>
            <h2>Minat & Keahlian</h2>
          </div>
          <div class="chips-wrap">
            <span class="skill-chip anim-item delay-4">🌱 Pengembangan Diri</span>
            <span class="skill-chip anim-item delay-4">🎨 Kreativitas</span>
            <span class="skill-chip anim-item delay-5">💻 Teknologi Digital</span>
            <span class="skill-chip anim-item delay-5">🤝 Komunikasi & Kolaborasi</span>
            <span class="skill-chip anim-item delay-6">🎙️ Public Speaking</span>
          </div>
        </div>

        <div class="glass-card anim-item delay-4">
          <div class="section-header">
            <div class="section-icon">🎶</div>
            <h2>Minat & Bakat</h2>
          </div>
          <div class="chips-wrap">
            <span class="skill-chip anim-item delay-5">🥁 Rebana</span>
            <span class="skill-chip anim-item delay-5">🚩 Banners</span>
            <span class="skill-chip anim-item delay-6">🎤 Menyanyi</span>
            <span class="skill-chip anim-item delay-6">⚡ Bidang Teknologi</span>
          </div>
        </div>
      </div>
    </section>

    <!-- PAGE 4: AYAT ALKITAB & HUBUNGI SAYA -->
    <section class="page" id="page-3">
      <div class="container">
        <div class="glass-card anim-item delay-1">
          <div class="section-header">
            <div class="section-icon">📖</div>
            <h2>Ayat Pegangan</h2>
          </div>
          <div class="verse-card anim-item delay-2">
            <div class="verse-ref">Kolose 3:23</div>
            <div class="verse-text">
              “Apapun juga yang kamu perbuat, perbuatlah dengan segenap hatimu seperti untuk Tuhan dan bukan untuk manusia.”
            </div>
          </div>
          <div class="verse-card anim-item delay-3">
            <div class="verse-ref">Amsal 3:5–6</div>
            <div class="verse-text">
              “Percayalah kepada TUHAN dengan segenap hatimu, dan janganlah bersandar kepada pengertianmu sendiri. Akuilah Dia dalam segala lakumu, maka Ia akan meluruskan jalanmu.”
            </div>
          </div>
        </div>

        <div class="glass-card anim-item delay-3">
          <div class="section-header">
            <div class="section-icon">📬</div>
            <h2>Hubungi Saya</h2>
          </div>
          <p style="color: var(--text-soft); margin-bottom: 16px; font-size: 0.95rem; line-height: 1.6;" class="anim-item delay-4">
            Terbuka untuk diskusi, kolaborasi pelayanan, kegiatan organisasi, maupun proyek kreatif dan teknologi. Sentuh salah satu kontak di bawah ini:
          </p>
          <div class="contact-grid">
            <a href="https://instagram.com/joonazxt." target="_blank" rel="noopener noreferrer" class="contact-btn anim-item delay-5">
              <div class="contact-icon">📸</div>
              <div>
                <div style="font-size: 0.78rem; color: #a7f3d0; font-weight: 700;">Instagram</div>
                <div style="font-size: 1rem; font-weight: 700;">@joonazxt.</div>
              </div>
            </a>
            <a href="mailto:rifkytambuwun@gmail.com" class="contact-btn anim-item delay-6">
              <div class="contact-icon">✉️</div>
              <div>
                <div style="font-size: 0.78rem; color: #a7f3d0; font-weight: 700;">Email</div>
                <div style="font-size: 0.95rem; font-weight: 700; word-break: break-all;">rifkytambuwun@gmail.com</div>
              </div>
            </a>
          </div>
        </div>
      </div>
    </section>

  </main>

  <!-- Bottom Touch & Swipe Navigation Bar -->
  <div class="bottom-bar">
    <button class="touch-arrow" onclick="prevPage()" aria-label="Halaman Sebelumnya">‹</button>
    <div class="dots" id="dotsContainer">
      <span class="dot active" onclick="goToPage(0)"></span>
      <span class="dot" onclick="goToPage(1)"></span>
      <span class="dot" onclick="goToPage(2)"></span>
      <span class="dot" onclick="goToPage(3)"></span>
    </div>
    <button class="touch-arrow" onclick="nextPage()" aria-label="Halaman Berikutnya">›</button>
  </div>

  <script>
    let currentPage = 0;
    const totalPages = 4;
    const pages = document.querySelectorAll('.page');
    const navBtns = document.querySelectorAll('.nav-btn');
    const dots = document.querySelectorAll('.dot');

    function goToPage(index) {{
      if (index < 0) index = totalPages - 1;
      if (index >= totalPages) index = 0;
      currentPage = index;

      pages.forEach((page, i) => {{
        page.classList.remove('active');
        if (i === currentPage) {{
          page.scrollTop = 0;
          // Trigger reflow to restart point animations cleanly
          void page.offsetWidth;
          page.classList.add('active');
        }}
      }});

      navBtns.forEach((btn, i) => {{
        btn.classList.toggle('active', i === currentPage);
        if (i === currentPage) {{
          btn.scrollIntoView({{ behavior: 'smooth', inline: 'center', block: 'nearest' }});
        }}
      }});

      dots.forEach((dot, i) => {{
        dot.classList.toggle('active', i === currentPage);
      }});
    }}

    function nextPage() {{
      goToPage(currentPage + 1);
    }}

    function prevPage() {{
      goToPage(currentPage - 1);
    }}

    // Touch Swipe Gesture Support
    let touchStartX = 0;
    let touchStartY = 0;
    const wrapper = document.getElementById('pagesWrapper');

    wrapper.addEventListener('touchstart', (e) => {{
      touchStartX = e.changedTouches[0].screenX;
      touchStartY = e.changedTouches[0].screenY;
    }}, {{ passive: true }});

    wrapper.addEventListener('touchend', (e) => {{
      const touchEndX = e.changedTouches[0].screenX;
      const touchEndY = e.changedTouches[0].screenY;
      const diffX = touchStartX - touchEndX;
      const diffY = touchStartY - touchEndY;

      // Horizontal swipe threshold (greater than vertical scroll)
      if (Math.abs(diffX) > 55 && Math.abs(diffX) > Math.abs(diffY) * 1.2) {{
        if (diffX > 0) {{
          nextPage();
        }} else {{
          prevPage();
        }}
      }}
    }}, {{ passive: true }});

    // Keyboard Arrow Support
    document.addEventListener('keydown', (e) => {{
      if (e.key === 'ArrowRight') nextPage();
      if (e.key === 'ArrowLeft') prevPage();
    }});
  </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("index.html created successfully, size:", len(html_content))