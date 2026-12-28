# Pickaboo Analytics — Tech & Electronics Price Tracker

Gadget & electronics price tracker, discount analyzer, and SQLite trend store for Pickaboo.

---

<!-- launch -->
## 🎬 Launch film

<p align="center">
  <a href="https://ranehal.github.io/PICAboo-analytics/launch.mp4"><img src=".github/media/launch.gif" width="100%" alt="Pickaboo Analytics launch film, silent preview. Select it to open the full film with sound."></a>
</p>

<p align="center">
  <b><a href="https://ranehal.github.io/PICAboo-analytics/">Open the live dashboard</a></b> ·
  <a href="https://ranehal.github.io/PICAboo-analytics/launch.mp4">Watch the full film with sound</a> (1080p, 20 s) ·
  <a href=".github/media/SPEC.md">Read the film spec</a>
</p>

One technical drawing sheet, 5900 × 3300 px. Dimension lines measure taka instead of millimetres.

## 🌐 The dashboard

<table>
  <tr>
    <td width="76%"><a href="https://ranehal.github.io/PICAboo-analytics/"><img src=".github/media/launch-desktop.jpg" alt="Pickaboo Analytics on a desktop screen"></a></td>
    <td width="24%"><a href="https://ranehal.github.io/PICAboo-analytics/"><img src=".github/media/launch-phone.jpg" alt="Pickaboo Analytics on a phone"></a></td>
  </tr>
</table>

A technical drawing sheet: thin lines, one violet accent. It adapts to desktop, tablet and phone.

In the data behind the film (2 August 2026 to 26 December 2026): **14,514** products, **2,786** with a price that moved, **707** at a real low. A price counts as a low only if it has been at least 3% and ৳1 higher before.

---

## 🛠️ Features & Architecture

- **Automated Price Tracking**: Scrapes live catalog prices and logs historical deltas.
- **Fast Interactive UI**: Clean, responsive frontend with search, filters, and movers panels.
- **Automated GitHub Pipeline**: Continuous scraping and daily snapshot deployments via GitHub Actions & Kaggle orchestrator.

## ⚡ Local Run Instructions

```bash
# Run the scraper entry point
python scraper.py

# Serve dashboard locally
python -m http.server 8000
```
