# 單位產水成本與政府補貼分析

**專案名稱**：{{PROJECT_NAME}}
**報告日期**：{{DATE}}

> **設計年售水量**：{{ANNUAL_VOLUME}} 立方公尺 (度) / 年 (已扣除 {{NRW_RATE}}% 漏水率)

---

## 壹、單位產水成本分解表

| 成本項目 | 年費用 (NT$/年) | 單位成本 (NT$/度) | 成本結構佔比 |
| :--- | :--- | :--- | :--- |
| **A. 建設成本攤提** | {{ANNUAL_AMORTIZATION}} | **{{UNIT_CAPEX}}** | {{PERCENT_CAPEX}}% |
| **B. 營運操作費 (OPEX)** | {{TOTAL_OPEX}} | **{{UNIT_OPEX}}** | {{PERCENT_OPEX}}% |
| - 動力費 | {{OPEX_POWER}} | | |
| - 人事費 | {{OPEX_LABOR}} | | |
| - 藥劑費 | {{OPEX_CHEMICAL}} | | |
| - 維護保養費 | {{OPEX_MAINTENANCE}} | | |
| **總產水成本 (A+B)** | **{{TOTAL_ANNUAL_COST}}** | **{{TOTAL_UNIT_COST}}** | **100%** |

---

## 貳、成本與水價比較

| 項目 | 金額 (NT$/度) |
| :--- | :--- |
| 本計畫單位產水成本 | {{TOTAL_UNIT_COST}} |
| 現行台水平均售水單價 | {{TARIFF}} |
| **每度水財務缺口** | **{{LOSS_PER_UNIT}}** |

---

## 參、政府補貼需求估算

| 項目 | 金額 |
| :--- | :--- |
| 20 年營運期年均缺口 | NT$ {{ANNUAL_GAP}} |
| 20 年累計缺口 (未折現) | NT$ {{TOTAL_GAP_NOMINAL}} |
| **20 年缺口現值 (政府補貼建議額)** | **NT$ {{SUBSIDY_PV}}** |

---

## 肆、財務專家綜合結論

{{FINANCIAL_VERDICT_TEXT}}

- **產水成本落差**：本計畫每度產水成本為 NT$ {{TOTAL_UNIT_COST}}，高於現行平均水價 NT$ {{TARIFF}}，每度水產生 NT$ {{LOSS_PER_UNIT}} 之財務缺口。
- **政策補貼建議**：計畫自償率 (SLR) 為 {{SLR_BASE}}%，未達 100%。考量水資源建設具備穩定民生與產業之「無形社會經濟效益」，建議 20 年營運期由政府公務預算編列約 **NT$ {{SUBSIDY_PV}}** 之補貼現值，以維持營運單位之財務健全。
- **投資建議**：{{INVESTMENT_RECOMMENDATION}}

---

*本報告依據台灣自來水公司最新公告數據及 PCCC 架構進行編製，僅供可行性評估階段參考。*
