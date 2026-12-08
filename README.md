
<svg
  xmlns="http://www.w3.org/2000/svg"
  width="1200"
  height="280"
  viewBox="0 0 1200 280"
  role="img"
  aria-labelledby="title description"
>
  <title id="title">Omkar Powar - Profile Banner</title>
  <desc id="description">
    Animated blue and cyan gradient banner with the name Omkar Powar.
  </desc>

  <defs>
    <linearGradient id="background" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#07111f"/>
      <stop offset="55%" stop-color="#102c46"/>
      <stop offset="100%" stop-color="#123d62"/>
    </linearGradient>

    <linearGradient id="wave" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#06b6d4"/>
      <stop offset="50%" stop-color="#3b82f6"/>
      <stop offset="100%" stop-color="#8b5cf6"/>
    </linearGradient>

    <filter id="glow">
      <feGaussianBlur stdDeviation="5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <!-- Background -->
  <rect width="1200" height="280" fill="url(#background)"/>

  <!-- Decorative circles -->
  <circle cx="1050" cy="45" r="100"
          fill="#2563eb" opacity="0.10"/>
  <circle cx="150" cy="250" r="130"
          fill="#06b6d4" opacity="0.08"/>

  <!-- Animated waves -->
  <path fill="url(#wave)" opacity="0.22">
    <animate
      attributeName="d"
      dur="12s"
      repeatCount="indefinite"
      values="
        M0 175 Q300 110 600 175 T1200 155 V280 H0 Z;
        M0 150 Q300 210 600 145 T1200 180 V280 H0 Z;
        M0 175 Q300 110 600 175 T1200 155 V280 H0 Z
      "
    />
  </path>

  <path fill="url(#wave)" opacity="0.16">
    <animate
      attributeName="d"
      dur="16s"
      repeatCount="indefinite"
      values="
        M0 205 Q300 145 600 205 T1200 190 V280 H0 Z;
        M0 185 Q300 235 600 185 T1200 215 V280 H0 Z;
        M0 205 Q300 145 600 205 T1200 190 V280 H0 Z
      "
    />
  </path>

  <!-- Decorative line -->
  <rect x="440" y="76" width="320" height="3"
        rx="2" fill="#22d3ee" opacity="0.8"
        filter="url(#glow)"/>

  <!-- Main heading -->
  <text
    x="600"
    y="135"
    text-anchor="middle"
    font-family="Arial, Helvetica, sans-serif"
    font-size="58"
    font-weight="800"
    letter-spacing="5"
    fill="#ffffff"
  >
    OMKAR POWAR
  </text>

  <!-- Subtitle -->
  <text
    x="600"
    y="177"
    text-anchor="middle"
    font-family="Arial, Helvetica, sans-serif"
    font-size="19"
    font-weight="500"
    letter-spacing="3"
    fill="#a5f3fc"
  >
    BUILDING • LEARNING • EXPLORING
  </text>

  <!-- Bottom accent -->
  <text
    x="600"
    y="235"
    text-anchor="middle"
    font-family="Arial, Helvetica, sans-serif"
    font-size="13"
    letter-spacing="2"
    fill="#94a3b8"
  >
    AI  /  SOFTWARE ENGINEERING  /  INNOVATION
  </text>
</svg>


## ✦ A little about me

> **Building, breaking, learning, repeating.**

I'm a Computer Science & Business Systems student at **TKIET (2025–2029)**, based in Kolhapur, India. I like turning ambitious ideas into useful products and exploring the space where **AI, software, data and real-world systems** meet.

- ⚡ Building full-stack products and applied AI/ML projects.
- 🧠 Interested in intelligent systems, optimization and cybersecurity.
- 🌱 Currently leveling up in C++, computer networks, IoT and embedded systems.
- 🤝 Open to collaborating with people who enjoy building meaningful things.

## 🚀 Things I've been building

<table>
<tr>
<td width="50%" valign="top">

### ⚡ [EnergyOpt](https://github.com/powaromkar691-del/EnergyOpt)

**Make energy usage smarter.**

Forecasts electricity demand and uses mathematical optimization to recommend cost-aware load shifting.

<code>Python</code> <code>FastAPI</code> <code>LightGBM</code> <code>PuLP</code>

</td>
<td width="50%" valign="top">

### 🎯 [Interview Coach](https://github.com/powaromkar691-del/interview-coach)

**Practice with a little more confidence.**

An AI-assisted interview preparation platform with mock interviews, resume analysis and actionable feedback.

<code>React</code> <code>TypeScript</code> <code>FastAPI</code> <code>MongoDB</code>

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🌐 [NetworkOS](https://github.com/powaromkar691-del/network_os)

**Your professional network, made insightful.**

A privacy-first dashboard that analyses LinkedIn data exports in the browser and surfaces useful relationship insights.

<code>React</code> <code>Vite</code> <code>Tailwind CSS</code>

</td>
<td width="50%" valign="top">

### 🏡 More experiments

- [CivicEase](https://github.com/powaromkar691-del/civicease-public-service-portal) — public-service portal.
- [Admin Panel Layout](https://github.com/powaromkar691-del/Admin-Panel-Layout) — dashboard UI layout.

</td>
</tr>
</table>

## 🧰 My toolkit

<div align="center">

<img src="https://skillicons.dev/icons?i=python,cpp,js,ts,react,vite,html,css,tailwind,fastapi,mongodb,git,github,vscode&perline=7" alt="Technologies and tools" />

</div>

<div align="center">

<code>Python</code> · <code>JavaScript</code> · <code>TypeScript</code> · <code>C++</code>  
<code>React</code> · <code>FastAPI</code> · <code>Vite</code> · <code>Tailwind CSS</code>  
<code>MongoDB</code> · <code>pandas</code> · <code>NumPy</code> · <code>LightGBM</code> · <code>PuLP</code>

</div>

## 📊 The GitHub corner

<div align="center">

<a href="https://github.com/anuraghazra/github-readme-stats">
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=powaromkar691-del&show_icons=true&hide_border=true&bg_color=0D1117&title_color=67E8F9&icon_color=38BDF8&text_color=C9D1D9&rank_icon=github" alt="GitHub stats" />
</a>
<a href="https://github.com/anuraghazra/github-readme-stats">
  <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=powaromkar691-del&layout=compact&hide_border=true&bg_color=0D1117&title_color=67E8F9&text_color=C9D1D9" alt="Top languages" />
</a>

<br/>

<img src="https://streak-stats.demolab.com?user=powaromkar691-del&hide_border=true&background=0D1117&ring=67E8F9&fire=38BDF8&currStreakLabel=67E8F9&sideLabels=C9D1D9&dates=94A3B8" alt="GitHub contribution streak" />

<br/>

<img src="https://github-profile-3d-contrib.vercel.app/api?username=powaromkar691-del" width="100%" alt="3D contribution profile" />

</div>

## 🐍 Contribution activity

<div align="center">

<img src="https://raw.githubusercontent.com/powaromkar691-del/powaromkar691-del/output/github-contribution-grid-snake-dark.svg" width="100%" alt="Animated contribution snake" />

</div>

## 🎓 The IRL part

**B.Tech — Computer Science & Business Systems**  
TKIET · 2025–2029 · Kolhapur, Maharashtra, India

## 🤝 Let's build something

Got an interesting idea, a cool project or a problem worth solving? I'm always up for a good conversation.

<div align="center">

<a href="https://www.linkedin.com/in/omkarpowar1/">
  <img src="https://img.shields.io/badge/LinkedIn-Let's_talk-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
</a>
<a href="https://github.com/powaromkar691-del">
  <img src="https://img.shields.io/badge/GitHub-Find_my_work-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
</a>

<br/><br/>

<sub>Made with curiosity, caffeine and way too many open tabs. ☕</sub>

</div>
