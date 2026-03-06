#!/usr/bin/env python3
"""
EPANET .inp simulator using WNTR (Water Network Tool for Resilience).

Usage:
  python3 run_epanet_wntr.py --inp workspace/network.inp

Requires: pip install wntr

Output: JSON with network info, velocity/pressure warnings.
"""

import argparse
import json
import sys

try:
    import wntr
    HAS_WNTR = True
except ImportError:
    HAS_WNTR = False


def run_epanet_analysis(inp_file_path: str) -> dict:
    """
    Run EPANET simulation on .inp file and extract anomalies.

    Thresholds:
      - Velocity: 0.6 ~ 2.0 m/s (normal range)
      - Pressure: >= 15.0 m H₂O (minimum service pressure)

    Returns JSON with network_info and warnings.
    """
    if not HAS_WNTR:
        return {
            "status": "Error",
            "message": "WNTR library not installed. Run: pip install wntr"
        }

    try:
        wn = wntr.network.WaterNetworkModel(inp_file_path)
        sim = wntr.sim.EpanetSimulator(wn)
        results = sim.run_sim()

        last_time_step = results.link['velocity'].index[-1]

        # Link analysis (velocity)
        velocities = results.link['velocity'].loc[last_time_step]
        high_vel = {k: round(v, 4) for k, v in velocities[velocities > 2.0].to_dict().items()}
        low_vel = {k: round(v, 4) for k, v in velocities[velocities < 0.6].to_dict().items()}

        # Node analysis (pressure)
        pressures = results.node['pressure'].loc[last_time_step]
        low_press = {k: round(v, 4) for k, v in pressures[pressures < 15.0].to_dict().items()}

        # Summary stats
        vel_stats = {
            "min_m_s": round(float(velocities.min()), 4),
            "max_m_s": round(float(velocities.max()), 4),
            "mean_m_s": round(float(velocities.mean()), 4)
        }
        press_stats = {
            "min_m": round(float(pressures.min()), 4),
            "max_m": round(float(pressures.max()), 4),
            "mean_m": round(float(pressures.mean()), 4)
        }

        # System health
        has_issues = bool(high_vel or low_vel or low_press)
        health = "⚠️ Issues Detected" if has_issues else "✅ All Normal"

        return {
            "status": "Success",
            "network_info": {
                "total_nodes": wn.num_nodes,
                "total_links": wn.num_links,
                "total_junctions": wn.num_junctions,
                "total_pipes": wn.num_pipes,
                "total_pumps": wn.num_pumps,
                "total_valves": wn.num_valves,
                "total_tanks": wn.num_tanks,
                "total_reservoirs": wn.num_reservoirs
            },
            "velocity_stats": vel_stats,
            "pressure_stats": press_stats,
            "system_health": health,
            "warnings": {
                "high_velocity_pipes": high_vel,
                "low_velocity_pipes": low_vel,
                "low_pressure_nodes": low_press
            }
        }
    except Exception as e:
        return {"status": "Error", "message": str(e)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="EPANET .inp 管網模擬引擎")
    parser.add_argument("--inp", type=str, required=True, help="EPANET .inp 檔案路徑")
    args = parser.parse_args()
    print(json.dumps(run_epanet_analysis(args.inp), indent=2, ensure_ascii=False))
