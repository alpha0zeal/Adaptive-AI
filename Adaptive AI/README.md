# 🌟 Adaptive AI — Advanced Glassmorphic Full-Stack Platform

A production-grade, state-of-the-art **Adaptive AI Orchestration Platform** featuring **Thompson-Sampling Multi-Armed Bandits**, real-time **Heuristic A-Score Engine**, and an ultra-futuristic **Living Glassmorphic Interface**.

---

## ⚡ Instant One-Click Start (Runs Instantly Out-of-the-Box)

The entire full-stack application (FastAPI backend + Advanced Glassmorphic Frontend) is unified into a single command:

```bash
# From the root directory:
python run.py
```
> Or on Windows, simply double-click **`start.bat`**!

Your browser will automatically open **`http://localhost:8000`**, displaying the complete finished application.

---

## ✨ Advanced Features & Glassmorphic Innovations

### 💎 Next-Gen Glassmorphic Design System
- **Living Aurora Canvas:** Multi-colored fluid celestial gradient orbs with dynamic physics-driven floating animations.
- **Interactive Mouse Spotlight:** Pointer-tracking specular refraction that illuminates frosted cards as you move your cursor.
- **Multi-Depth Frosted Glass:** Tier 1 Surface Glass, Tier 2 Elevated Cards, Tier 3 Modal Overlays with blur depths up to 32px and specular white top bevels.
- **Dynamic Optics Sliders:** Live controls for Glass Blur (4px–36px), Glass Opacity, and Specular Glow strength.
- **Dual Glass Modes:** Cosmic Dark Glass and Prismatic Crystal Light Glass.

### 🧠 Adaptive Intelligence & Bayesian Bandits
- **Multi-Armed Bandit Visualizer:** Real-time Beta distribution ($\alpha, \beta$) meters for every reasoning strategy across 7 task domains.
- **Live 1–5★ Model Training:** Star ratings update Bayesian posteriors in real-time and teach the AI which strategy to prefer.
- **Heuristic A-Score Radial Speedometer:** Live SVG gauge calculating $A = 0.30I + 0.25C + 0.25P + 0.20H$.
- **5-Dimension Evaluation Matrix:** Real-time scoring for Relevance, Completeness, Clarity, Consistency, and Format.

### 🎙️ Multimodal Voice & Audio Feedback
- **Speech-to-Text Voice Dictation:** Click the microphone icon to dictate prompts with real-time browser speech recognition.
- **Neural Text-to-Speech:** Click the speaker icon on any assistant response to listen to clean speech synthesis.
- **Procedural Sound FX:** Built-in Web Audio API synthesizer for acoustic glass clicks and notifications (zero audio assets required).

### 🛠️ Developer & Enterprise Tooling
- **Interactive Prompt Playground:** Decompose and analyze intent, complexity, and strategies side-by-side across multiple personas.
- **Multi-Session Vault:** Search, rename, manage, and export threads as Markdown or JSON.
- **Dual-Engine Auto-Failover:** Communicates directly with FastAPI on port 8000 when active; seamlessly fails over to the autonomous edge engine if offline.
- **Code Highlighting & Copy:** Instant syntax formatting and one-click code copy with checkmark animations.

---

## 📂 Architecture

```
adaptive-ai-fullstack/
├── run.py                          # 🚀 One-command full-stack launcher
├── start.bat                       # 🪟 Windows 1-click launcher
├── README.md
├── adaptive-ai-backend/            # ⚡ Production FastAPI Backend
│   ├── app/
│   │   ├── main.py                 # FastAPI app + static file mount
│   │   ├── api/routes.py           # /api/v1 endpoints
│   │   ├── core/engine.py          # Thompson sampling & personas
│   │   └── database/               # SQLite + SQLAlchemy models
│   ├── static/
│   │   └── index.html              # 💎 Advanced Glassmorphic Frontend (served at /)
│   ├── requirements.txt
│   └── tests/                      # 69 passing integration tests
└── adaptive-ai-web/                # 🌐 Web Assets & React/Vite Source
    ├── index.html                  # Glassmorphic app entrypoint
    ├── public/demo-preview.html    # Standalone portable zero-build preview
    └── src/                        # React 18 + TS + Tailwind components
```

---

## 🔑 Switching to Live Groq LLM (Optional)

The backend comes pre-configured with `PROVIDER=mock` so it runs immediately with zero external dependencies.
To switch to real Groq generation:
1. Open `adaptive-ai-backend/.env`
2. Set:
   ```env
   PROVIDER=groq
   GROQ_API_KEY=your_key_here
   ```
3. Restart `python run.py`.
