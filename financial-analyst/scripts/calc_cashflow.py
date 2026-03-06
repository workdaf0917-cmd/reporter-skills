#!/usr/bin/env python3
"""
Financial cash flow calculator for water infrastructure projects.

Calculates NPV, IRR, SLR (Self-Liquidating Ratio), and payback period
using a 20-year DCF (Discounted Cash Flow) model.

Usage:
  python3 calc_cashflow.py <CAPEX> <annual_OPEX> <annual_Revenue> [discount_rate]

Examples:
  python3 calc_cashflow.py 500000000 25000000 30000000
  python3 calc_cashflow.py 500000000 25000000 30000000 0.04

Output: JSON with NPV, IRR, SLR, payback period, and yearly cash flow table.

Dependencies:
  pip install numpy-financial
"""

import sys
import json
import math


def _npv_manual(rate, cashflows):
    """Manual NPV calculation (fallback if numpy-financial unavailable)."""
    total = 0.0
    for t, cf in enumerate(cashflows):
        total += cf / ((1 + rate) ** t)
    return total


def _irr_manual(cashflows, tol=1e-6, max_iter=1000):
    """Manual IRR calculation using bisection method."""
    low, high = -0.5, 2.0

    if _npv_manual(low, cashflows) * _npv_manual(high, cashflows) > 0:
        return None

    for _ in range(max_iter):
        mid = (low + high) / 2.0
        npv_mid = _npv_manual(mid, cashflows)
        if abs(npv_mid) < tol:
            return mid
        if _npv_manual(low, cashflows) * npv_mid < 0:
            high = mid
        else:
            low = mid

    return (low + high) / 2.0


def calculate_financials(capex, annual_opex, annual_revenue,
                         discount_rate=0.05, years=20):
    """
    Calculate financial indicators for a water infrastructure project.

    Args:
        capex: Total project cost (CAPEX) in NT$
        annual_opex: Annual operating cost in NT$
        annual_revenue: Annual revenue in NT$
        discount_rate: Discount rate (default 5%)
        years: Analysis period (default 20 years)

    Returns dict with all financial indicators and cash flow table.
    """
    net_cashflow = annual_revenue - annual_opex
    cashflows = [-capex] + [net_cashflow] * years

    # Try numpy-financial first, fall back to manual
    use_npf = False
    try:
        import numpy_financial as npf
        use_npf = True
    except ImportError:
        pass

    # NPV
    if use_npf:
        npv = npf.npv(discount_rate, cashflows)
    else:
        npv = _npv_manual(discount_rate, cashflows)

    # IRR
    if use_npf:
        try:
            irr = npf.irr(cashflows)
            if irr is None or (hasattr(npf, 'isnan') and npf.isnan(irr)):
                irr_display = "N/A (無解)"
            elif isinstance(irr, complex):
                irr_display = "N/A (無解)"
            else:
                irr_display = round(irr * 100, 2)
        except Exception:
            irr_display = "N/A (計算異常)"
    else:
        irr = _irr_manual(cashflows)
        irr_display = round(irr * 100, 2) if irr is not None else "N/A (無解)"

    # SLR (Self-Liquidating Ratio)
    operating_cashflows = [0] + [net_cashflow] * years
    if use_npf:
        pv_operating_cf = npf.npv(discount_rate, operating_cashflows)
    else:
        pv_operating_cf = _npv_manual(discount_rate, operating_cashflows)
    slr = (pv_operating_cf / capex) * 100 if capex > 0 else 0

    # Payback Period
    if net_cashflow > 0:
        payback = round(capex / net_cashflow, 1)
    else:
        payback = ">20 (無法回收)"

    # Cash Flow Table (yearly)
    cf_table = []
    cumulative_dcf = -capex
    cf_table.append({
        "year": 0,
        "capex": -capex,
        "opex": 0,
        "revenue": 0,
        "net_cf": -capex,
        "dcf": -capex,
        "cumulative_dcf": cumulative_dcf
    })

    for t in range(1, years + 1):
        dcf_t = net_cashflow / ((1 + discount_rate) ** t)
        cumulative_dcf += dcf_t
        cf_table.append({
            "year": t,
            "capex": 0,
            "opex": -annual_opex,
            "revenue": annual_revenue,
            "net_cf": net_cashflow,
            "dcf": round(dcf_t, 0),
            "cumulative_dcf": round(cumulative_dcf, 0)
        })

    # Unit cost (assuming 20-year straight-line depreciation)
    annual_depreciation = capex / years
    unit_cost_info = {
        "annual_depreciation": round(annual_depreciation, 0),
        "annual_total_cost": round(annual_depreciation + annual_opex, 0),
        "note": "Unit cost = (annual_depreciation + annual_OPEX) / annual_sales_volume"
    }

    return {
        "status": "success",
        "calculation_engine": "numpy-financial" if use_npf else "manual (bisection)",
        "inputs": {
            "CAPEX": capex,
            "annual_OPEX": annual_opex,
            "annual_revenue": annual_revenue,
            "discount_rate": discount_rate,
            "analysis_years": years
        },
        "indicators": {
            "NPV": round(npv, 0),
            "IRR_percent": irr_display,
            "SLR_percent": round(slr, 2),
            "payback_years": payback,
            "annual_net_cashflow": net_cashflow
        },
        "unit_cost_info": unit_cost_info,
        "cashflow_table_yearly": cf_table
    }


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print(json.dumps({
            "error": "用法: python3 calc_cashflow.py <CAPEX> <annual_OPEX> <annual_Revenue> [discount_rate]",
            "example": "python3 calc_cashflow.py 500000000 25000000 30000000 0.05"
        }, ensure_ascii=False, indent=2))
        sys.exit(1)

    try:
        capex = float(sys.argv[1])
        opex = float(sys.argv[2])
        revenue = float(sys.argv[3])
        rate = float(sys.argv[4]) if len(sys.argv) > 4 else 0.05

        result = calculate_financials(capex, opex, revenue, rate)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except ValueError as e:
        print(json.dumps({"error": f"參數格式錯誤: {str(e)}"}, ensure_ascii=False))
        sys.exit(1)
    except Exception as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False))
        sys.exit(1)
