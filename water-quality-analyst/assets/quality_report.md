# 水質分析報告：{{SITE_NAME}}

**數據來源**：台灣環境部 Open Data (即時串接)
**分析時間**：{{CURRENT_DATE}}
**水體類型**：{{WATER_TYPE}}
**測站名稱**：{{STATION_NAME}}

---

## 1. 關鍵數據比對表

| 檢測項目 | 數值 | 單位 | 法規標準 | 判定 |
| :--- | :--- | :--- | :--- | :--- |
| 濁度 (Turbidity) | **{{TURBIDITY}}** | NTU | - | {{STATUS_TURBIDITY}} |
| 氨氮 (NH₃-N) | **{{AMMONIA}}** | mg/L | ≤ 1.0 | {{STATUS_AMMONIA}} |
| 溶氧 (DO) | **{{DO}}** | mg/L | ≥ 6.5 | {{STATUS_DO}} |
| 酸鹼值 (pH) | **{{PH}}** | - | 6.0~9.0 | {{STATUS_PH}} |
| 總有機碳 (TOC) | **{{TOC}}** | mg/L | ≤ 4.0 | {{STATUS_TOC}} |
| 懸浮固體 (SS) | **{{SS}}** | mg/L | - | {{STATUS_SS}} |
| 生化需氧量 (BOD) | **{{BOD}}** | mg/L | - | {{STATUS_BOD}} |

## 2. 趨勢視覺化

![Water Quality Trend](water_quality_trend.png)
*(上圖顯示近期 DO、NH₃-N、濁度等關鍵指標之變化趨勢)*

## 3. 統計摘要

| 參數 | 平均值 | 最小值 | 最大值 | 標準差 | 樣本數 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| {{PARAM_NAME}} | {{MEAN}} | {{MIN}} | {{MAX}} | {{STD}} | {{COUNT}} |

## 4. 給工程團隊的建議

基於數據分析：

1. **前處理建議**：{{SUGGESTION_PRETREATMENT}}
2. **核心製程建議**：{{SUGGESTION_CORE_PROCESS}}
3. **消毒策略**：{{SUGGESTION_DISINFECTION}}
4. **特別注意事項**：{{SUGGESTION_SPECIAL}}

---

*本報告數據來自環境部公開資料，僅供工程規劃參考。*
