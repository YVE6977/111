# ESG 產業數據管理平台（Streamlit）

本 Repository 是本專案的 Streamlit 網站版本。Streamlit Community Cloud 會直接執行根目錄的 `app.py`。

## 專案結構

```text
.
├── app.py
├── esg_ai/
│   ├── client.py
│   └── prompt.py
├── data/
│   └── 資料庫.xlsx
├── requirements.txt
├── .gitignore
├── .streamlit/
│   ├── config.toml
│   └── secrets.toml.example
└── 碳排放源api/             # 專案既有的 FastAPI 後端原始碼；本次 Streamlit Cloud 不會啟動它
```

## 在 GitHub 建立 Repository

1. 在 GitHub 建立新的 Repository（例如 `BigPlat`）。
2. 將本 ZIP 解壓縮。
3. 將解壓縮後的**所有檔案與資料夾內容**上傳到 Repository 根目錄。
4. 確認 `app.py` 與 `requirements.txt` 直接位於 Repository 根目錄。

## 部署到 Streamlit Community Cloud

1. 前往 <https://share.streamlit.io/>，使用 GitHub 帳號登入。
2. 選擇 **Create app**，選取剛建立的 Repository 與 `main` 分支。
3. **Main file path** 填入 `app.py`。
4. Python 版本選擇 3.12。
5. 在 App 的 Secrets 設定貼入以下 TOML，並填入自己的金鑰：

   ```toml
   OPENAI_API_KEY = "填入自己的 OpenAI API Key"
   OPENAI_MODEL = "gpt-5.6-luna"
   OPENAI_VECTOR_STORE_ID = ""
   ```

6. 按 **Deploy**，等待套件安裝與 App 啟動。
7. 部署完成後，使用 Streamlit 提供的 `*.streamlit.app` 網址開啟。

## API 金鑰設定

- Streamlit Cloud：在 App 的 **Settings → Secrets** 設定。
- 本機開發：可複製 `.streamlit/secrets.toml.example` 為 `.streamlit/secrets.toml`，再填入金鑰；也可使用專案根目錄 `.env`。
- 真正的 `.env` 與 `.streamlit/secrets.toml` 已加入 `.gitignore`，不可上傳 GitHub。
- `.env.example` 與 `secrets.toml.example` 僅為空白範本，不含真正金鑰。

## 本機執行

```bash
python -m venv .venv
# Windows PowerShell：.venv\\Scripts\\Activate.ps1
# macOS / Linux：source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## 本次 GitHub 整理範圍

- 保留 Streamlit 主程式、AI 模組、必要 Excel 資料、既有 FastAPI 原始碼與文件。
- 排除本機 `.env`、已編譯的 `dist/app.exe`、PyInstaller `app.spec` 等不適合放入 Streamlit 原始碼 Repository 的檔案。
- 不修改既有業務邏輯。
