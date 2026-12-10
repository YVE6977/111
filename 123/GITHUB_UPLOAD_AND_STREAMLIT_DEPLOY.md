# GitHub 上傳與 Streamlit 部署步驟

## A. 上傳 GitHub

1. 解壓縮 `BigPlat_Streamlit_GitHub_Ready.zip`。
2. 開啟 GitHub，建立 Repository，例如 `BigPlat`。
3. 將解壓縮資料夾內的所有內容上傳至 Repository 根目錄。
4. 確認根目錄看得到 `app.py`、`requirements.txt`、`esg_ai/`、`data/`。

## B. Streamlit Cloud 部署

1. 開啟 https://share.streamlit.io/。
2. 使用 GitHub 登入並按 Create app。
3. 選擇 Repository、Branch `main`。
4. Main file path 填 `app.py`。
5. Python version 選 3.12。
6. Advanced settings / Secrets 填入：

```toml
OPENAI_API_KEY = "你的金鑰"
OPENAI_MODEL = "gpt-5.6-luna"
OPENAI_VECTOR_STORE_ID = ""
```

7. 按 Deploy，等候建置完成。

## C. 更新網站

之後只要把修改後的程式碼推送到同一個 GitHub Repository，Streamlit Cloud 通常會自動重新部署；網站網址不需要改變。

## 注意

- 不要上傳 `.env` 或 `.streamlit/secrets.toml`。
- `碳排放源api/` 是保留的既有後端原始碼；本次 Streamlit Cloud 入口只啟動根目錄 `app.py`，不會另外啟動 FastAPI。
- 本次只完成 GitHub 上傳包整理，尚未替你建立 GitHub Repository 或實際部署網站。
