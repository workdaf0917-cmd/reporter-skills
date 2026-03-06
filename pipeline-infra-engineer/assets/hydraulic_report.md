# 輸水管網水力與工法設計評估報告

**專案名稱/描述**：{{PROJECT_DESCRIPTION}}
**報告生成日期**：{{DATE}}
**分析檔案來源**：{{SOURCE_FILE_NAME}}

---

## 一、管網系統總覽

本模型共包含 `{{TOTAL_NODES}}` 個節點與 `{{TOTAL_LINKS}}` 條管線。系統整體水力狀態如下：

- **系統總需水量**：`{{TOTAL_DEMAND_CMD}}` CMD (`{{TOTAL_DEMAND_M3S}}` m³/s)
- **整體節點水壓範圍**：`{{MIN_PRESSURE_M}}` ~ `{{MAX_PRESSURE_M}}` m H₂O
- **整體管線流速範圍**：`{{MIN_VELOCITY_MS}}` ~ `{{MAX_VELOCITY_MS}}` m/s

> **系統健康度判定**：{{SYSTEM_HEALTH_STATUS}}

---

## 二、關鍵水力瓶頸診斷

### 1. 異常流速管段

*規範標準：配水管網流速建議維持在 0.6 m/s ~ 2.0 m/s。*

| 管線編號 | 當前管徑 (mm) | 模擬流速 (m/s) | 單位水頭損失 (m/km) | 狀態 | 改善建議 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `{{LINK_ID}}` | `{{DIA_MM}}` | `{{VEL_MS}}` | `{{HEADLOSS_MKM}}` | {{STATUS}} | {{ADVICE}} |

### 2. 異常水壓節點

*規範標準：服務水壓建議維持在 15 m ~ 60 m H₂O。*

| 節點編號 | 當前高程 (m) | 模擬水壓 (m H₂O) | 狀態 | 改善建議 |
| :--- | :--- | :--- | :--- | :--- |
| `{{NODE_ID}}` | `{{ELEV_M}}` | `{{PRESS_M}}` | {{P_STATUS}} | {{P_ADVICE}} |

---

## 三、管材與特殊工法建議

### 1. 管材選用建議

- **推薦管材**：{{RECOMMENDED_MATERIAL_NAME}} (代碼: {{RECOMMENDED_MATERIAL_CODE}})
- **建議 C 值**：{{RECOMMENDED_C_VALUE}}
- **選用理由**：{{MATERIAL_REASON}}

### 2. 施工地形與工法評估

- **地形特徵**：{{TERRAIN_FEATURES}}
- **推薦工法**：{{RECOMMENDED_METHOD}}
- **工法風險與水力影響**：{{METHOD_RISK_ASSESSMENT}}

---

*本報告所有數值均為 SI 公制單位。報告內容僅供工程規劃參考。*
