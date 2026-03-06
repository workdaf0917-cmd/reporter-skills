# 淨水場設備規格與用地需求報告

**專案名稱**：{{PROJECT_NAME}}
**設計水量**：{{Q_DESIGN_CMD}} CMD ({{Q_DESIGN_CMH}} CMH)
**報告日期**：{{DATE}}
**原水水質依據**：Agent 3 水質分析報告

---

## 一、設計條件摘要

| 項目 | 數值 | 備註 |
|------|------|------|
| 設計日水量 | {{Q_CMD}} CMD | |
| 設計時水量 | {{Q_CMH}} CMH | |
| 原水濁度 (設計值) | {{TURBIDITY}} NTU | Agent 3 分析結果 |
| 原水氨氮 (設計值) | {{NH3N}} mg/L | Agent 3 分析結果 |
| 原水 TOC (設計值) | {{TOC}} mg/L | Agent 3 分析結果 |
| 安全係數 | 0.8× 法規限值 | 本案最高指導原則 |

---

## 二、製程流程圖

```mermaid
{{MERMAID_FLOWCHART}}
```

---

## 三、主處理設備規格表

| 系統類別 | 單元名稱 | 數量 (含備用) | 尺寸規格 (L×W×H, m) | 關鍵設計參數 | 配置依據 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 主線 | 快混池 | {{RAPID_MIX_QTY}} | {{RAPID_MIX_DIM}} | HRT: {{RAPID_MIX_HRT}} s, G: {{RAPID_MIX_G}} s⁻¹ | {{RAPID_MIX_BASIS}} |
| 主線 | 膠凝池 | {{FLOC_QTY}} | {{FLOC_DIM}} | HRT: {{FLOC_HRT}} min, G: {{FLOC_G}} s⁻¹ | {{FLOC_BASIS}} |
| 主線 | 沉澱池 | {{SED_QTY}} | {{SED_DIM}} | SLR: {{SED_SLR}} m³/m²/day | {{SED_BASIS}} |
| 主線 | 快濾池 | {{FILTER_QTY}} | {{FILTER_DIM}} | 過濾速率: {{FILTER_RATE}} m/day | {{FILTER_BASIS}} |
| 主線 | 清水池 | {{CW_QTY}} | {{CW_DIM}} | 容量: {{CW_VOL}} m³ | {{CW_BASIS}} |
| 主線 | 加氯設備 | {{CL_QTY}} | - | CT值: {{CL_CT}} mg·min/L | {{CL_BASIS}} |

---

## 四、廢水/污泥處理設備規格表

| 系統類別 | 單元名稱 | 數量 (含備用) | 尺寸規格 (L×W×H, m) | 關鍵設計參數 | 配置依據 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 污泥線 | 廢水調節池 | {{EQ_QTY}} | {{EQ_DIM}} | 容量: {{EQ_VOL}} m³ | {{EQ_BASIS}} |
| 污泥線 | 污泥濃縮池 | {{TH_QTY}} | {{TH_DIM}} | 固體負荷率: {{TH_SLR}} kg/m²/day | {{TH_BASIS}} |
| 污泥線 | 污泥脫水機房 | {{DW_QTY}} | {{DW_DIM}} | 設備: {{DW_TYPE}} | {{DW_BASIS}} |

---

## 五、綜合用地分析

| 項目 | 面積 (m²) | 備註 |
|------|----------|------|
| 主水線設備實體佔地 | {{MAIN_AREA}} | |
| 廢水/污泥線實體佔地 | {{SLUDGE_AREA}} | |
| 設備實體佔地小計 | {{SUBTOTAL_AREA}} | |
| 用地擴充係數 | ×{{LAND_FACTOR}} | 含道路、綠地、行政、擴建預留 |
| **總用地需求估算** | **{{TOTAL_AREA}} m² ({{TOTAL_HA}} 公頃)** | |

---

## 六、特別備註

{{SPECIAL_NOTES}}

---

*本報告依據 Agent 3 水質分析結果與《自來水工程設施標準》進行設計，所有出水指標均以法規限值 0.8 倍為目標。*
