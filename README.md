<div align="center">
  <img src="https://raw.githubusercontent.com/vipulx/maptocanvas/main/web/assets/banner.png" alt="MapToCanvas Banner" width="100%" />

  # 🗺️ MapToCanvas

  **Generate beautiful, high-resolution, minimalist map posters for any city in the world.**

  [![Python](https://img.shields.io/badge/Python-3.11+-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
  [![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
  [![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)
  [![License](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](#license)

  [Web Interface](#-web-interface) •
  [Interactive CLI](#-interactive-cli) •
  [Themes](#-aesthetic-themes) •
  [Installation](#-installation)

</div>

---

## ✨ Features

MapToCanvas transforms raw OpenStreetMap data into stunning cartographic artwork. Whether you want an abstract representation of your hometown, or a high-contrast map of a metropolis, MapToCanvas delivers.

- **🌍 Universal Coverage:** Generate a poster for *any* city in the world.
- **🎨 17+ Curated Themes:** From `neon_cyberpunk` and `japanese_ink` to `warm_beige` and `blueprint`.
- **🖥️ Dual Interfaces:** Use the stunning iOS-styled Web App, or our Hacker-styled Interactive CLI.
- **🖨️ High-Resolution Output:** Perfect 300 DPI exports suitable for Instagram, 4K wallpapers, and A4 canvas printing.
- **🌐 i18n Typography:** Automatic support for non-Latin scripts (Japanese, Korean, Arabic) via Google Fonts integration.

---

## 📸 Web Interface

Our next-generation Web Application features an iOS-inspired Light/Dark mode, glassmorphism, and live previews.

> Simply start the server, open your browser, enter a location, and click **Create Artwork**.

<div align="center">
  *Dark Mode & Light Mode Interfaces*
</div>

---

## 💻 Interactive CLI

Prefer the terminal? The CLI features an interactive `questionary` wizard with an immersive hacker aesthetic.

```bash
uv run python cli.py interactive
```

```text
> Initialize targeting sequence...
? Enter Target City: Tokyo
? Enter Target Country [Tokyo]: Japan
? Select Render Theme: neon_cyberpunk
? Enter scan radius in meters [Default 18000]: 15000
```

---

## 🚀 Installation

MapToCanvas uses [uv](https://github.com/astral-sh/uv) for lightning-fast dependency management.

1. **Clone the repository**
   ```bash
   git clone https://github.com/vipulx/maptocanvas.git
   cd maptocanvas
   ```

2. **Run the Web App (Server)**
   ```bash
   uv run uvicorn api.main:app --port 3500
   ```
   *Navigate to `http://localhost:3500` in your browser.*

3. **Or, Run the CLI**
   ```bash
   uv run python cli.py interactive
   ```

---

## 🎨 Aesthetic Themes

Here are just a few of the 17 built-in themes you can choose from:

| Theme Name | Description | Vibe |
|------------|-------------|------|
| `neon_cyberpunk` | Electric pink and cyan on pure black | Futuristic, Night City |
| `terracotta` | Burnt orange and clay tones on cream | Mediterranean, Warm |
| `japanese_ink` | Monochromatic ink wash styling | Minimalist, Zen |
| `blueprint` | Classic white lines on deep architect blue | Technical, Clean |
| `ocean` | Deep blues and teals for coastal cities | Fresh, Nautical |
| `noir` | High contrast white roads on black | Dramatic, Sleek |

---

## 🛠️ Tech Stack

- **Core Engine:** Python, Matplotlib, OSMnx (OpenStreetMap)
- **API Backend:** FastAPI, Uvicorn, Pydantic
- **CLI Wrapper:** Typer, Rich, Questionary
- **Frontend UI:** Vanilla JS, Tailwind CSS v3

---

<div align="center">

  **Created with 💙 by [vipulx](https://github.com/vipulx)**

</div>
