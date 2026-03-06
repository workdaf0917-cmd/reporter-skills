#!/usr/bin/env python3
"""
Water quality data fetcher for Taiwan MOENV Open Data API.

Fetches river (WQX_P_01) or reservoir (WQX_P_03) water quality data,
performs Pandas pivot transformation, and generates trend charts.

Usage:
  python3 fetch_water_data.py --type river --site 大寮
  python3 fetch_water_data.py --type reservoir --site 石門水庫
  python3 fetch_water_data.py --type river --site 里嶺大橋 --apikey YOUR_KEY

Output:
  - Console: Latest data snapshot (JSON-friendly)
  - File: water_quality_trend.png (trend chart)
"""

import argparse
import json
import os
import sys
from datetime import datetime

import requests
import urllib3
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# CJK font config (macOS / Windows / Linux fallback)
for font in ['Arial Unicode MS', 'Microsoft JhengHei', 'SimHei', 'Noto Sans CJK TC', 'PingFang TC']:
    try:
        plt.rcParams['font.sans-serif'] = [font] + plt.rcParams['font.sans-serif']
        break
    except Exception:
        continue
plt.rcParams['axes.unicode_minus'] = False

# MOENV Open Data API endpoints
MOENV_API_BASE = "https://data.moenv.gov.tw/api/v2"
DATASETS = {
    "river": "WQX_P_01",
    "reservoir": "WQX_P_03"
}

DEFAULT_API_KEY = "e0a736f5-a240-4a28-8ca1-d8ae7604334d"


def fetch_and_analyze(data_type: str, site_name: str, api_key: str) -> dict:
    """
    Fetch water quality data from MOENV API and analyze.

    Returns dict with:
      - status: "success" or "error"
      - site: station name
      - data_type: river or reservoir
      - latest_data: dict of latest parameter values
      - statistics: summary stats
      - chart_path: path to generated trend chart
      - record_count: number of records found
    """
    result = {
        "status": "success",
        "site": site_name,
        "data_type": data_type,
        "latest_data": {},
        "statistics": {},
        "chart_path": None,
        "record_count": 0,
        "fetch_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "note": ""
    }

    data_id = DATASETS.get(data_type)
    if not data_id:
        result["status"] = "error"
        result["note"] = f"Invalid data type: {data_type}. Use 'river' or 'reservoir'."
        return result

    # Fetch data from API (paginated)
    print(f"🔍 Fetching {data_type} data for '{site_name}'...")
    all_records = []

    # Determine site filter field based on data type
    site_filter_key = "reservoirname" if data_type == "reservoir" else "sitename"

    try:
        for offset in range(0, 10000, 1000):
            url = f"{MOENV_API_BASE}/{data_id}"
            params = {
                "api_key": api_key,
                "format": "json",
                "limit": 1000,
                "offset": offset,
                site_filter_key: site_name
            }
            resp = requests.get(url, params=params, timeout=30, verify=False)
            resp.raise_for_status()
            data = resp.json()

            # API may return a list directly or a dict with 'records'
            if isinstance(data, list):
                records = data
            elif isinstance(data, dict) and 'records' in data:
                records = data['records']
            else:
                break

            if not records:
                break

            all_records.extend(records)

            # Stop if we have enough records
            if len(all_records) >= 200:
                break

            # Stop if no more pages
            if len(records) < 1000:
                break

    except requests.exceptions.Timeout:
        result["status"] = "error"
        result["note"] = "API request timed out. Server may be slow."
        return result
    except requests.exceptions.RequestException as e:
        result["status"] = "error"
        result["note"] = f"API request failed: {str(e)}"
        return result
    except json.JSONDecodeError:
        result["status"] = "error"
        result["note"] = "API returned invalid JSON response."
        return result

    if not all_records:
        result["status"] = "error"
        result["note"] = f"No data found for site: {site_name}. Check station name spelling."
        return result

    result["record_count"] = len(all_records)
    print(f"  📊 Found {len(all_records)} records")

    # Build DataFrame
    df = pd.DataFrame(all_records)

    # Identify date and parameter columns (API schema varies)
    date_col = None
    for candidate in ['sampledate', 'SampleDate', 'sampleDate', 'MonitorDate']:
        if candidate in df.columns:
            date_col = candidate
            break

    item_col = None
    for candidate in ['itemengabbreviation', 'ItemEngAbbreviation', 'itemEngAbbreviation', 'Item']:
        if candidate in df.columns:
            item_col = candidate
            break

    value_col = None
    for candidate in ['itemvalue', 'ItemValue', 'itemValue', 'Value']:
        if candidate in df.columns:
            value_col = candidate
            break

    if not all([date_col, item_col, value_col]):
        # Fallback: try to output raw columns for debugging
        result["note"] = f"Unexpected API schema. Columns: {list(df.columns)}"
        result["latest_data"] = df.iloc[0].to_dict() if len(df) > 0 else {}
        return result

    # Pivot: Long format -> Wide format
    df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
    df = df.dropna(subset=[date_col])

    try:
        pivot_df = df.pivot_table(
            index=date_col,
            columns=item_col,
            values=value_col,
            aggfunc='first'
        ).apply(pd.to_numeric, errors='coerce')
        pivot_df = pivot_df.sort_index(ascending=False)
    except Exception as e:
        result["note"] = f"Pivot failed: {str(e)}"
        return result

    # Extract latest snapshot
    if len(pivot_df) > 0:
        latest = pivot_df.iloc[0].dropna()
        result["latest_data"] = {k: round(v, 4) if isinstance(v, float) else v for k, v in latest.to_dict().items()}
        result["latest_date"] = str(pivot_df.index[0].date()) if hasattr(pivot_df.index[0], 'date') else str(pivot_df.index[0])

    # Statistics for key parameters
    key_params = ['DO', 'NH3_N', 'NH3-N', 'SS', 'Turbidity', 'TOC', 'pH', 'BOD', 'COD',
                  'Conductivity', 'TP', 'Coliform']
    stats = {}
    for param in key_params:
        if param in pivot_df.columns:
            col = pivot_df[param].dropna()
            if len(col) > 0:
                stats[param] = {
                    "mean": round(float(col.mean()), 4),
                    "min": round(float(col.min()), 4),
                    "max": round(float(col.max()), 4),
                    "std": round(float(col.std()), 4) if len(col) > 1 else 0,
                    "count": int(len(col))
                }
    result["statistics"] = stats

    # Generate trend chart
    chart_path = "water_quality_trend.png"
    try:
        fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

        # Top chart: DO and pH
        ax1 = axes[0]
        plotted_top = False
        for param, color, label in [('DO', 'blue', 'DO (mg/L)'), ('pH', 'green', 'pH')]:
            if param in pivot_df.columns:
                series = pivot_df[param].dropna()
                if len(series) > 0:
                    ax1.plot(series.index, series.values, marker='o', markersize=3, color=color, label=label, alpha=0.8)
                    plotted_top = True
        if plotted_top:
            ax1.set_ylabel('DO / pH')
            ax1.legend(loc='upper left')
            ax1.grid(True, alpha=0.3)
            ax1.set_title(f'{site_name} 水質趨勢圖', fontsize=14)

        # Bottom chart: Turbidity, NH3-N, SS
        ax2 = axes[1]
        plotted_bottom = False
        for param, color, label in [
            ('Turbidity', 'brown', '濁度 (NTU)'),
            ('NH3_N', 'red', 'NH₃-N (mg/L)'),
            ('NH3-N', 'red', 'NH₃-N (mg/L)'),
            ('SS', 'orange', 'SS (mg/L)'),
            ('TOC', 'purple', 'TOC (mg/L)')
        ]:
            if param in pivot_df.columns:
                series = pivot_df[param].dropna()
                if len(series) > 0:
                    ax2.plot(series.index, series.values, marker='s', markersize=3, color=color, label=label, alpha=0.8)
                    plotted_bottom = True
        if plotted_bottom:
            ax2.set_ylabel('Concentration')
            ax2.legend(loc='upper left')
            ax2.grid(True, alpha=0.3)
            ax2.set_xlabel('Date')

        plt.tight_layout()
        plt.savefig(chart_path, dpi=150, bbox_inches='tight')
        plt.close()
        result["chart_path"] = os.path.abspath(chart_path)
        print(f"  📈 Chart saved to {chart_path}")
    except Exception as e:
        result["note"] += f" Chart generation failed: {str(e)}"

    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="MOENV 水質數據獲取與分析工具")
    parser.add_argument('--type', required=True, choices=['river', 'reservoir'],
                        help="水體類型: river (河川) / reservoir (水庫)")
    parser.add_argument('--site', required=True,
                        help="測站名稱 (例: 大寮、石門水庫)")
    parser.add_argument('--apikey', default=DEFAULT_API_KEY,
                        help="MOENV API Key (可選)")
    parser.add_argument('--json', action='store_true',
                        help="僅輸出 JSON (供 Agent 讀取)")

    args = parser.parse_args()
    output = fetch_and_analyze(args.type, args.site, args.apikey)

    if args.json:
        print(json.dumps(output, ensure_ascii=False, indent=2))
    else:
        print(f"\n{'='*60}")
        print(f"  📊 水質分析結果 - {output['site']}")
        print(f"{'='*60}")
        print(f"  狀態: {output['status']}")
        print(f"  資料筆數: {output['record_count']}")
        if output.get('latest_date'):
            print(f"  最新日期: {output['latest_date']}")
        if output.get('note'):
            print(f"  備註: {output['note']}")

        if output['latest_data']:
            print(f"\n  📋 最新一筆數據:")
            for k, v in output['latest_data'].items():
                print(f"    {k}: {v}")

        if output['statistics']:
            print(f"\n  📊 關鍵參數統計:")
            for param, stats in output['statistics'].items():
                print(f"    {param}: mean={stats['mean']}, min={stats['min']}, max={stats['max']} (n={stats['count']})")

        print(json.dumps(output, ensure_ascii=False, indent=2))
