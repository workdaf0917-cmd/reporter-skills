# 計畫財務效益與現金流分析報告

**專案名稱**：{{PROJECT_NAME}}
**報告日期**：{{DATE}}

---

## 壹、基礎假設與計算公式聲明

> **資料基準**：官方漏水率假設為 {{NRW_RATE}}%，基準水價為 NT$ {{TARIFF}}/度。
> **折現率 (Discount Rate)**：{{DISCOUNT_RATE}}% / **分析年期**：{{ANALYSIS_YEARS}} 年

本財務模型嚴格依據以下公式進行計算：

- **淨現值 (NPV)**：
$$NPV = \sum_{t=1}^{n} \frac{CF_t}{(1+r)^t} - CAPEX$$

- **內部報酬率 (IRR)**：
$$0 = \sum_{t=1}^{n} \frac{CF_t}{(1+IRR)^t} - CAPEX$$

- **自償率 (SLR)**：
$$SLR = \frac{\sum_{t=1}^{n} \frac{Operating\_CF_t}{(1+r)^t}}{CAPEX} \times 100\%$$

*(註：$CF_t$ 為第 t 年淨現金流，$r$ 為折現率，$n$ 為分析年期)*

---

## 貳、財務效益指標摘要 (情境分析)

| 財務指標 | 基準情境 (Base Case) | 情境 I (電價/OPEX +15%) | 情境 II (漏水率惡化 +3%) |
| :--- | :--- | :--- | :--- |
| **淨現值 (NPV)** | NT$ {{NPV_BASE}} | NT$ {{NPV_S1}} | NT$ {{NPV_S2}} |
| **內部報酬率 (IRR)** | {{IRR_BASE}}% | {{IRR_S1}}% | {{IRR_S2}}% |
| **自償率 (SLR)** | **{{SLR_BASE}}%** | {{SLR_S1}}% | {{SLR_S2}}% |
| **回收年限** | {{PAYBACK_BASE}} 年 | {{PAYBACK_S1}} 年 | {{PAYBACK_S2}} 年 |

---

## 參、{{ANALYSIS_YEARS}} 年期現金流量展開表 (Base Case)

> **單位：NT$ 千元**

| 年期 | 建設成本(CAPEX) | 營運成本(OPEX) | 營運收入(Revenue) | 淨現金流(Net CF) | 折現淨現金流(DCF) | 累計折現現金流 |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **0** | -{{CAPEX_TOTAL}} | 0 | 0 | -{{CAPEX_TOTAL}} | -{{CAPEX_TOTAL}} | -{{CAPEX_TOTAL}} |
| **1~5** | 0 | -{{OPEX_1_5}} | +{{REV_1_5}} | {{NET_CF_1_5}} | {{DCF_1_5}} | {{CUM_DCF_5}} |
| **6~10** | 0 | -{{OPEX_6_10}} | +{{REV_6_10}} | {{NET_CF_6_10}} | {{DCF_6_10}} | {{CUM_DCF_10}} |
| **11~15** | 0 | -{{OPEX_11_15}} | +{{REV_11_15}} | {{NET_CF_11_15}} | {{DCF_11_15}} | {{CUM_DCF_15}} |
| **16~20** | 0 | -{{OPEX_16_20}} | +{{REV_16_20}} | {{NET_CF_16_20}} | {{DCF_16_20}} | **{{FINAL_NPV}}** (即 NPV) |

*(註：為簡潔版面，以5年為一期折疊顯示，最終累計數值精確對應基準情境之 NPV)*
