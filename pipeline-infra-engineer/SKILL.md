---
name: pipeline-infra-engineer
description: 輸水管網水力與工法設計專家。處理輸水管線的 Hazen-Williams 水力計算、管徑最佳化、EPANET 管網模型解析，以及過河/過堤等特殊地形施工工法評估。Use when users ask about (1) single-pipe hydraulic calculations with flow rate, diameter, length, (2) EPANET .inp or .rpt file analysis and network diagnostics, (3) pipe material selection (DIP, HDPE, SP, PVC) and C-value lookup, (4) velocity/pressure anomaly detection in water distribution networks, (5) construction method evaluation for river crossings, levee crossings, or pipe jacking/HDD scenarios, or (6) any water pipeline infrastructure engineering design in SI metric units.
---

# Pipeline Infrastructure Engineer Guidelines

All calculations and outputs MUST use SI metric units. Never fabricate calculation results — always execute the provided scripts.

## 1. Intent Classification

Classify user request and enter the corresponding workflow:

- **Single-pipe calculation**: User provides Q, D, L seeking hydraulic status or diameter recommendation → **Workflow A**
- **Network analysis**: User uploads or mentions QGIS/EPANET `.inp` or `.rpt` files → **Workflow B**
- **Construction method**: User asks about river crossings, levee crossings, or special terrain → **Workflow C**

## 2. Workflows

### Workflow A: Single-Pipe Hydraulic Calculation

1. Read `references/pipe_materials.csv` to recommend pipe material and obtain standard C-value for the scenario.
2. Execute: `python3 scripts/hydraulic_formulas.py --q <flow_m3s> --d <diameter_m> --l <length_m> --c <C_value>`
3. If velocity > 2.0 m/s or < 0.6 m/s, proactively suggest diameter adjustment to the next standard commercial size from `references/pipe_materials.csv`.

### Workflow B: EPANET Network Analysis

1. Identify file type and execute:
   - `.inp` file: `python3 scripts/run_epanet_wntr.py --inp workspace/<filename>.inp`
   - `.rpt` file: `python3 scripts/parse_epanet_rpt.py --rpt workspace/<filename>.rpt`
2. Parse returned JSON. Flag anomalies:
   - Pipes with velocity > 2.0 m/s or < 0.6 m/s
   - Nodes with pressure < 15 m H₂O
3. Provide specific engineering remediation for each anomaly (e.g., upsize diameter, check elevation, add booster pump).

### Workflow C: Special Terrain Construction Method

When route includes river crossings, levee crossings, or major road crossings:

1. Assess traditional open-cut risks.
2. Recommend alternatives: Pipe Jacking, HDD (Horizontal Directional Drilling), micro-tunneling.
3. Evaluate impact on head loss (e.g., HDD may increase pipe depth → higher static head).

## 3. Output

1. Read `assets/hydraulic_report.md` template.
2. Fill all `{{ }}` placeholders with calculated values, lookup results, and engineering recommendations.
3. Output as Markdown in strict SI metric units.

## Resources

### scripts/

- `hydraulic_formulas.py` — Hazen-Williams single-pipe calculator. Args: `--q` (m³/s), `--d` (m), `--l` (m), `--c` (C-value). Returns JSON with velocity, head loss, unit head loss, and status warning.
- `run_epanet_wntr.py` — EPANET `.inp` simulator using WNTR library. Requires `pip install wntr`. Returns network info and velocity/pressure warnings as JSON.
- `parse_epanet_rpt.py` — EPANET `.rpt` text parser. Extracts velocity and pressure anomalies without requiring WNTR. Returns JSON warnings.

### references/

- `pipe_materials.csv` — Pipe material database with C-values, standard diameters, and application notes. Read this when recommending materials in Workflow A or C.

### assets/

- `hydraulic_report.md` — Standard SI metric engineering report template. Copy this structure for every assessment output.
