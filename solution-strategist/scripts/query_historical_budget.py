#!/usr/bin/env python3
"""
Historical bid price query tool for water infrastructure projects.

Searches a CSV database of historical construction bid prices
and returns statistical summaries for cost estimation.

Usage:
  python3 query_historical_budget.py "快濾池"
  python3 query_historical_budget.py "沉澱池" --db path/to/custom.csv

CSV format expected:
  年度,項目名稱,單位,單價,工程名稱,備註

Falls back gracefully if CSV is missing (triggers Mode B estimation).
"""

import csv
import argparse
import json
import os
import sys

try:
    import statistics
    HAS_STATISTICS = True
except ImportError:
    HAS_STATISTICS = False

DEFAULT_DB_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "references", "historical_budgets.csv"
)


def query_budget_db(keyword: str, db_path: str = DEFAULT_DB_PATH) -> dict:
    """
    Search historical budget database for matching items.

    Args:
        keyword: Search term (e.g. "快濾池", "沉澱池", "管線")
        db_path: Path to CSV database

    Returns dict with:
        - status: "success", "not_found", or "error"
        - keyword: search term used
        - match_count: number of matching records
        - matches: list of matching records (up to 20)
        - price_stats: {average, min, max, median, std_dev}
    """
    if not os.path.exists(db_path):
        return {
            "status": "error",
            "mode": "fallback_to_mode_b",
            "message": f"找不到歷史標案資料庫: {db_path}。請切換至模式 B (專家經驗概估 ±30%)。",
            "note": "Place historical_budgets.csv in references/ directory."
        }

    results = []
    prices = []

    try:
        with open(db_path, mode='r', encoding='utf-8-sig') as file:
            reader = csv.DictReader(file)
            for row in reader:
                item_name = row.get('項目名稱', row.get('item', ''))
                if keyword in item_name:
                    try:
                        price = float(row.get('單價', row.get('price', 0)))
                    except (ValueError, TypeError):
                        continue

                    prices.append(price)
                    results.append({
                        "year": row.get('年度', row.get('year', '')),
                        "item": item_name,
                        "unit": row.get('單位', row.get('unit', '')),
                        "price": price,
                        "project": row.get('工程名稱', row.get('project', '')),
                        "note": row.get('備註', row.get('note', ''))
                    })

    except Exception as e:
        return {
            "status": "error",
            "message": f"讀取 CSV 錯誤: {str(e)}"
        }

    if not results:
        return {
            "status": "not_found",
            "keyword": keyword,
            "message": f"找不到「{keyword}」相關歷史標案資料。請嘗試同義詞或切換至模式 B (經驗概估)。",
            "suggestions": [
                "嘗試更廣泛的關鍵字 (例: '濾池' 而非 '快濾池')",
                "嘗試工程類別 (例: '土建', '機電', '管線')",
                "切換至模式 B: 專家經驗概估 (±30% 誤差)"
            ]
        }

    # Calculate statistics
    price_stats = {
        "average": round(sum(prices) / len(prices), 2),
        "min": min(prices),
        "max": max(prices),
        "count": len(prices)
    }

    if HAS_STATISTICS and len(prices) > 1:
        price_stats["median"] = round(statistics.median(prices), 2)
        price_stats["std_dev"] = round(statistics.stdev(prices), 2)

    return {
        "status": "success",
        "keyword": keyword,
        "match_count": len(results),
        "price_stats": price_stats,
        "matches": results[:20],
        "estimation_mode": "Mode A (Data-Driven)"
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="歷史標案單價檢索工具")
    parser.add_argument("keyword", help="搜尋關鍵字 (例: 快濾池、沉澱池、管線)")
    parser.add_argument("--db", default=DEFAULT_DB_PATH,
                        help="CSV 資料庫路徑 (預設: references/historical_budgets.csv)")
    args = parser.parse_args()
    print(json.dumps(query_budget_db(args.keyword, args.db), ensure_ascii=False, indent=2))
