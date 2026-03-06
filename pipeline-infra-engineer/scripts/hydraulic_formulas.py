#!/usr/bin/env python3
"""
Hazen-Williams single-pipe hydraulic calculator.

Usage:
  python3 hydraulic_formulas.py --q 0.5 --d 0.8 --l 3000 --c 130

All inputs in SI metric units:
  --q  Flow rate Q (m³/s)
  --d  Pipe inner diameter D (m)
  --l  Pipe length L (m)
  --c  Hazen-Williams C coefficient

Output: JSON with velocity, head loss, unit head loss, and status.
"""

import argparse
import math
import json
import sys


def calculate_hazen_williams(flow_rate: float, diameter: float, length: float, c_coef: float) -> dict:
    """
    Calculate pipe hydraulics using the Hazen-Williams formula.

    Returns dict with:
      - velocity_m_s: flow velocity (m/s)
      - head_loss_m: total friction head loss (m)
      - unit_head_loss_m_km: head loss per km (m/km)
      - reynolds_estimate: estimated Reynolds number
      - status: "Normal" or warning message
    """
    if diameter <= 0 or length <= 0 or c_coef <= 0:
        return {"error": "All parameters must be positive values."}
    if flow_rate < 0:
        return {"error": "Flow rate must be non-negative."}

    area = math.pi * (diameter / 2) ** 2
    velocity = flow_rate / area

    # Hazen-Williams: hf = 10.67 * L * Q^1.852 / (C^1.852 * D^4.87)
    hf = (10.67 * length * (flow_rate ** 1.852)) / ((c_coef ** 1.852) * (diameter ** 4.87))
    unit_hf = (hf / length) * 1000  # m/km

    # Rough Reynolds estimate (water at 20°C, ν ≈ 1.004e-6 m²/s)
    re = velocity * diameter / 1.004e-6

    # Status check
    warnings = []
    if velocity > 2.0:
        warnings.append(f"High velocity ({velocity:.2f} m/s > 2.0 m/s). Consider upsizing pipe diameter.")
    if velocity < 0.6 and flow_rate > 0:
        warnings.append(f"Low velocity ({velocity:.2f} m/s < 0.6 m/s). Risk of sedimentation. Consider downsizing pipe diameter.")

    status = "; ".join(warnings) if warnings else "Normal"

    return {
        "input": {
            "flow_rate_m3s": flow_rate,
            "diameter_m": diameter,
            "diameter_mm": round(diameter * 1000),
            "length_m": length,
            "c_coefficient": c_coef
        },
        "results": {
            "velocity_m_s": round(velocity, 4),
            "head_loss_m": round(hf, 4),
            "unit_head_loss_m_km": round(unit_hf, 4),
            "reynolds_estimate": round(re, 0)
        },
        "status": status
    }


def suggest_diameter(flow_rate: float, c_coef: float, target_velocity: float = 1.2) -> dict:
    """
    Suggest optimal pipe diameter for target velocity.

    Standard commercial diameters (mm):
    100, 150, 200, 250, 300, 400, 500, 600, 800, 1000, 1200, 1500, 2000
    """
    standard_diameters_mm = [100, 150, 200, 250, 300, 400, 500, 600, 800, 1000, 1200, 1500, 2000]

    # Target area from Q = V * A -> A = Q / V
    target_area = flow_rate / target_velocity
    # A = π * (D/2)² -> D = 2 * sqrt(A/π)
    ideal_d_m = 2 * math.sqrt(target_area / math.pi)
    ideal_d_mm = ideal_d_m * 1000

    # Find nearest standard diameter (round up)
    recommended_mm = None
    for d in standard_diameters_mm:
        if d >= ideal_d_mm:
            recommended_mm = d
            break
    if recommended_mm is None:
        recommended_mm = standard_diameters_mm[-1]

    return {
        "ideal_diameter_mm": round(ideal_d_mm, 1),
        "recommended_standard_mm": recommended_mm,
        "target_velocity_m_s": target_velocity
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Hazen-Williams 水力計算引擎 (SI Metric)")
    parser.add_argument("--q", type=float, required=True, help="流量 Q (m³/s)")
    parser.add_argument("--d", type=float, required=True, help="管內徑 D (m)")
    parser.add_argument("--l", type=float, required=True, help="管長 L (m)")
    parser.add_argument("--c", type=float, required=True, help="Hazen-Williams C 值")
    parser.add_argument("--suggest", action="store_true", help="同時建議最佳管徑")

    args = parser.parse_args()
    result = calculate_hazen_williams(args.q, args.d, args.l, args.c)

    if args.suggest:
        result["diameter_suggestion"] = suggest_diameter(args.q, args.c)

    print(json.dumps(result, indent=2, ensure_ascii=False))
