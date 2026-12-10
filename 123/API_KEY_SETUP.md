# API 金鑰設定與自動載入

## 第一次設定

1. 在專案根目錄找到 `.env.example`。
2. 複製一份並命名為 `.env`（不要覆蓋已存在的 `.env`）。
3. 使用文字編輯器開啟 `.env`，填入服務提供的 API 金鑰：

```dotenv
OPENAI_API_KEY=貼上你的OpenAI_API金鑰
OPENAI_MODEL=gpt-5.6-luna
OPENAI_VECTOR_STORE_ID=
MOENV_API_KEY=
```

值不需要引號時請不要加引號。若金鑰本身含有特殊字元，請依 dotenv 格式處理。

## 下次啟動

- Streamlit 主程式會從專案根目錄 `.env` 自動讀取 OpenAI 與環境部 API 設定。
- FastAPI 後端會以專案根目錄 `.env` 為主要設定檔；亦保留 `碳排放源api/.env` 作為本機次要設定來源。
- 系統環境變數與部署平台的 Secrets 仍可覆蓋本機 `.env` 設定。
- 設定檔只在程式啟動／讀取設定時載入；修改 `.env` 後，請重新啟動服務。

## 安全規則

- `.env` 已列入 `.gitignore`，不可提交到 GitHub。
- `.env.example` 只放空白欄位與非機密預設值，可以提交。
- 不要把 API 金鑰貼到聊天、程式碼、截圖或錯誤紀錄。
- `.env` 是明文本機檔案，請限制電腦帳戶存取權限；它不是加密保險箱。
- 若金鑰曾經誤傳或提交至公開儲存庫，應立即到服務供應商撤銷並重新產生。
