# Firecrawl Alibaba Supplier & Product Scraper 🏗️⚡

A lightweight, open-source Python starter kit powered by **[Firecrawl](https://firecrawl.link/ashraf-dsouky)** to turn complex B2B e-commerce product pages (such as Alibaba) into clean, LLM-ready Markdown and structured JSON for AI procurement agents and market intelligence workflows.

## 🚀 What This Repo Does
- **Scrapes B2B Product Listings:** Extracts product titles, manufacturer details, pricing tiers, stock availability, and high-res media assets in seconds.
- **Zero HTML Noise:** Removes ads, navigation menus, and clutter—saving up to 90%+ in LLM input tokens.
- **Ready for AI Agents:** Outputs clean `.json` and `.md` files ready to feed into Claude, ChatGPT, or automated sourcing pipelines.

## 📂 Repository Structure
- `scraper.py` — Clean Python script using the official `firecrawl-py` SDK.
- `sample_alibaba_product.json` — Real structured JSON output extracted from an Alibaba PVDF Aluminum Composite Panel listing.
- `requirements.txt` — Minimal Python dependencies.

## 🛠️ Quick Start

### 1. Get your free Firecrawl API Key
Sign up for a free account (includes free credits + 10% off your first upgrade):  
👉 **[Get Firecrawl API Key](https://firecrawl.link/ashraf-dsouky)**

### 2. Install Dependencies
```bash
pip install -r requirements.txt
