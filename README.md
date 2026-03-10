# OpenClaw Auto News

這個專案會在 GitHub Pages 上提供一個簡單的儀表板（`index.html`），透過 GitHub Actions 每天午夜更新一次，內容包含：

- 當下 UTC 時間戳。
- 隨機選出的一則氣象資訊提示（預先定義在 `update_dashboard.py`）。

## 使用方式

1. 每日午夜時段，GitHub Actions `main` workflow 會自動執行 `python update_dashboard.py`，再將更新後的 `index.html` commit & push。
2. GitHub Pages 可設定為 `main` 分支的 `/` 根目錄或 `gh-pages` 分支，供行動裝置直接存取 `https://<你>.github.io/openclaw-auto-news/`。

需要擴充內容或加入更多資料來源，請修改 `update_dashboard.py` 或補充其他資料檔，再同步更新 workflow。
