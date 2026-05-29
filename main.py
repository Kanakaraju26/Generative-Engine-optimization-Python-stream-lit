import streamlit as st

# ====================================================
# PAGE CONFIG
# ====================================================

st.set_page_config(
  page_title="GEO Readiness Matrix & llms.txt Auditor",
  page_icon=" ",
  layout="wide"
)

# ====================================================
# HEADER
# ====================================================

st.title(" Generative Engine Optimization (GEO) Auditor")

st.caption(
  "A comparative matrix visualizing how Large Language Models (LLMs) "
  "and RAG engines parse web data based on factual density, "
  "structural formatting, and modern AI-ready web standards."
)

st.markdown("---")

# ====================================================
# CASE DATA
# ====================================================

CASES = {
  "Case 1: Fluff Text vs. Structured Markdown": {
    "left_title": " Unoptimized (Corporate Jargon Flop)",
    "left_type": "text",
    "left_text": """
Welcome to the digital home of LogiTech Enterprise Solutions.
We are an industry-leading, forward-thinking organization dedicated
to pioneering paradigm-shifting supply chain optimization infrastructures.

By leveraging synergistic, cutting-edge ecosystem dynamics and
next-generation architecture, we empower modern enterprises to navigate
complex global operational landscapes seamlessly.

Our unyielding commitment to excellence drives us to continually redefine
the boundaries of logistics management, providing bespoke, highly tailored
frameworks that maximize efficiency, unlock hidden value streams, and
catalyze transformative organizational growth across multiple geographical
sectors and highly competitive vertical markets.
""",

    "right_title": " Optimized (Structured Markdown)",
    "right_type": "markdown",

    "right_text": """
# LogiTech Enterprise Solutions

## About Us
LogiTech provides enterprise-grade supply chain optimization
infrastructure for global logistics operations.

## Core Services
- **Automated Freight Auditing:** Real-time billing discrepancy checks
- **Predictive Routing:** AI-driven path correction
- **Carbon Tracking:** Scope 3 emissions calculation

## Target Markets
- Global e-commerce hubs
- 3PL providers
- Automotive supply chains
""",

    "analysis": """
### Why the Right Side Wins

The left-side example contains dense marketing language with
minimal factual structure.

The optimized version improves AI readability through:

- Clear heading hierarchy
- Bullet-point segmentation
- Semantic clarity
- Faster chunking for RAG systems
- Lower parsing complexity
"""
  },

  "Case 2: Basic Markdown vs. Entity & Table Density": {

    "left_title": " Good Layout (Basic Markdown)",
    "left_type": "markdown",

    "left_text": """
# LogiTech Enterprise Solutions

## Core Services
- Freight Auditing
- Predictive Routing
- Carbon Tracking
""",

    "right_title": " Best Layout (High Factual Density)",
    "right_type": "markdown",

    "right_text": """
# LogiTech Enterprise Solutions

## Context & Entity Mapping

- **Primary Field:** Supply Chain Logistics
- **Core Entities:** Predictive Routing, Freight Auditing,
 Scope 3 Emissions
- **Compliance Standards:** ISO 27001

## Operational Metrics

| Service | Mechanism | Benchmark |
|----------|------------|------------|
| Freight Auditing | REST API Matching | 99.4% detection rate |
| Predictive Routing | RAG Modeling | 14.2% delay reduction |

## Integration Endpoint

`https://api.logitech-enterprise.io/v2/telemetry`
""",

    "analysis": """
### Why the Right Side Wins

The enhanced version introduces:

- Entity density
- Tables for relational parsing
- Explicit benchmarks
- Compliance metadata
- Machine-readable structure

Structured tables significantly improve retrieval quality
for AI search systems and vector databases.
"""
  },
    "Case 3: llms.txt Summary vs. llms-full.txt Deep Docs": {

    "left_title": " llms.txt (Semantic Summary)",
    "left_type": "markdown",

    "left_text": """
# LogiTech Enterprise Solutions

> High-level semantic directory optimized for LLMs.

## Core API Endpoints
- `POST /v2/telemetry`
- `GET /v2/audit`

## System Compliance
- ISO 27001
- Localized RAG support
""",

    "right_title": " llms-full.txt (Granular Technical Docs)",
    "right_type": "markdown",

    "right_text": """
# Full System Specification

## API Schema

{
 "request_type": "POST",
 "authentication": "Bearer JWT_TOKEN",
 "payload_parameters": {
  "carrier_id": "UUIDv4",
  "fuel_type": "Diesel | EV | Hydrogen"
 }
}

## Security Compliance

- AES-256 Encryption
- Localized edge-node processing
- SSR architecture optimization
""",

    "analysis": """
### Why the Dual-File Strategy Wins

The llms.txt file acts as a lightweight semantic index.

The llms-full.txt file contains:

- Deep technical references
- API schemas
- Compliance documentation
- Integration details

This separation improves:

- Crawl efficiency
- Homepage performance
- AI retrieval accuracy
- Semantic layering
"""
  }
}

# ====================================================
# SIDEBAR
# ====================================================

st.sidebar.header(" Evaluation Setup")

selected_case = st.sidebar.selectbox(
  "Choose Evaluation Matrix:",
  list(CASES.keys())
)

case = CASES[selected_case]

# ====================================================
# HELPER FUNCTION
# ====================================================

def render_content(title, content, content_type):

  st.subheader(title)

  if content_type == "text":

    st.text_area(
      "Raw Scraper Input View",
      content,
      height=420,
      disabled=True
    )

  else:

    st.code(
      content,
      language="markdown",
      line_numbers=True
    )
    # ====================================================
# MAIN COMPARISON LAYOUT
# ====================================================

col1, col2 = st.columns(2)

with col1:

  render_content(
    case["left_title"],
    case["left_text"],
    case["left_type"]
  )

with col2:

  render_content(
    case["right_title"],
    case["right_text"],
    case["right_type"]
  )

# ====================================================
# ANALYSIS SECTION
# ====================================================

st.markdown("---")

st.subheader(" Strategic Auditor Breakdown")

st.markdown(case["analysis"])

# ====================================================
# GEO SIGNAL PANEL
# ====================================================

with st.expander(" GEO Optimization Signals"):

  st.markdown("""

### Signals LLM Crawlers Prefer

 Clear heading hierarchy
 Bullet-point segmentation
 Structured markdown tables
 API endpoint visibility
 Technical benchmarks
 Compliance references
 Semantic entity density
 Crawlable SSR content
 Lightweight documentation
 AI-friendly formatting

---

### Weak GEO Signals

 Dense corporate jargon
 Giant text walls
 No semantic structure
 Hidden JS-rendered data
 Ambiguous terminology
 Missing entity references
 Overloaded homepage content

""")

# ====================================================
# FOOTER
# ====================================================

st.markdown("---")

st.caption(
  "Built for evaluating Generative Engine Optimization (GEO), "
  "AI crawler readability, and RAG ingestion quality."
)