#!/usr/bin/env python3
"""
EPANET .rpt report text parser.
Extracts velocity and pressure anomalies without requiring WNTR.

Usage:
  python3 parse_epanet_rpt.py --rpt workspace/network.rpt

Output: JSON with extracted warnings.
"""

import argparse
import json
import re


def parse_rpt_file(rpt_file_path: str) -> dict:
    """
    Parse EPANET .rpt file and extract anomalous links/nodes.

    Thresholds:
      - Velocity: 0.6 ~ 2.0 m/s
      - Pressure: >= 15.0 m H₂O
    """
    results = {
        "status": "Success",
        "source_file": rpt_file_path,
        "warnings": {
            "high_velocity_links": [],
            "low_velocity_links": [],
            "low_pressure_nodes": [],
            "negative_pressure_nodes": []
        },
        "summary": {
            "total_links_parsed": 0,
            "total_nodes_parsed": 0
        }
    }

    try:
        with open(rpt_file_path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()

        current_section = None
        link_count = 0
        node_count = 0

        for line in lines:
            stripped = line.strip()

            # Section detection
            if "Node Results" in line or "Node Table" in line:
                current_section = "nodes"
                continue
            elif "Link Results" in line or "Link Table" in line:
                current_section = "links"
                continue
            elif stripped.startswith("---") or stripped == "":
                continue

            # Parse link rows (ID, Flow, Velocity, Headloss, ...)
            if current_section == "links" and re.match(r'^\s*[\w\-\.]+\s+', line):
                parts = line.split()
                if len(parts) >= 4:
                    try:
                        link_id = parts[0]
                        velocity = float(parts[2])
                        link_count += 1

                        headloss = float(parts[3]) if len(parts) > 3 else None

                        if velocity > 2.0:
                            entry = {"id": link_id, "velocity_m_s": velocity}
                            if headloss is not None:
                                entry["headloss_m_km"] = headloss
                            results["warnings"]["high_velocity_links"].append(entry)
                        elif velocity < 0.6 and velocity > 0:
                            entry = {"id": link_id, "velocity_m_s": velocity}
                            results["warnings"]["low_velocity_links"].append(entry)
                    except (ValueError, IndexError):
                        pass

            # Parse node rows (ID, Demand, Head, Pressure, ...)
            elif current_section == "nodes" and re.match(r'^\s*[\w\-\.]+\s+', line):
                parts = line.split()
                if len(parts) >= 4:
                    try:
                        node_id = parts[0]
                        pressure = float(parts[3]) if len(parts) > 3 else float(parts[2])
                        node_count += 1

                        if pressure < 0:
                            results["warnings"]["negative_pressure_nodes"].append(
                                {"id": node_id, "pressure_m": pressure}
                            )
                        elif pressure < 15.0:
                            results["warnings"]["low_pressure_nodes"].append(
                                {"id": node_id, "pressure_m": pressure}
                            )
                    except (ValueError, IndexError):
                        pass

        results["summary"]["total_links_parsed"] = link_count
        results["summary"]["total_nodes_parsed"] = node_count

        # Overall assessment
        total_warnings = sum(len(v) for v in results["warnings"].values())
        if total_warnings == 0:
            results["assessment"] = "✅ No anomalies detected."
        else:
            results["assessment"] = f"⚠️ {total_warnings} anomalies detected. Review warnings."

        return results

    except FileNotFoundError:
        return {"status": "Error", "message": f"File not found: {rpt_file_path}"}
    except Exception as e:
        return {"status": "Error", "message": str(e)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="EPANET .rpt 報表解析工具")
    parser.add_argument("--rpt", type=str, required=True, help="EPANET .rpt 檔案路徑")
    args = parser.parse_args()
    print(json.dumps(parse_rpt_file(args.rpt), indent=2, ensure_ascii=False))
