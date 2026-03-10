"""Generate a simple dashboard with current date and random weather tidbits."""
from datetime import datetime
from pathlib import Path
import random

WEATHER_SNIPPETS = [
    "紐約：多雲轉晴，溫度 15°C，風速 8 km/h。",
    "舊金山：清晨霧散，午後高溫 18°C，適合戶外散步。",
    "倫敦：陣雨，氣溫 10°C，建議攜帶雨具。",
    "東京：午後雷陣雨，氣溫 22°C，未來 2 小時請留意天氣消息。",
    "台北：午後短暫陣雨，舒適 23°C，交通小心路滑。",
    "新加坡：熱帶驟雨，溫度 31°C，空調是今天的好朋友。",
    "雪梨：晴朗 25°C，適合下午海邊漫步。",
    "巴黎：偏冷 11°C，有偽靜止冷空氣，穿外套較好。",
    "美國拉斯維加斯：高溫 33°C，午後請高溫防曬。",
]


def render_dashboard(updated_at: str, weather: str) -> str:
    return f"""<!doctype html>
<html lang=\"zh-Hant\">
<head>
  <meta charset=\"utf-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">
  <title>OpenClaw Auto News</title>
  <style>
    body {{
      font-family: 'Noto Sans TC', 'Segoe UI', system-ui, sans-serif;
      margin: 0;
      background: #0b1220;
      color: #e2e8f0;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      padding: 32px;
    }}
    .card {{
      background: rgba(15, 23, 42, 0.8);
      border: 1px solid rgba(148, 163, 184, 0.3);
      border-radius: 20px;
      padding: 32px;
      width: min(480px, 90vw);
      box-shadow: 0 20px 60px rgba(15, 23, 42, 0.5);
    }}
    h1 {{
      margin: 0 0 8px;
      font-size: 2rem;
      letter-spacing: 0.08em;
    }}
    p {{
      margin: 8px 0;
      line-height: 1.6;
    }}
    .weather {{
      margin-top: 16px;
      font-size: 1.2rem;
      color: #34d399;
    }}
    footer {{
      margin-top: 24px;
      font-size: 0.8rem;
      color: rgba(226, 232, 240, 0.6);
    }}
  </style>
</head>
<body>
  <div class=\"card\">
    <h1>OpenClaw Auto News</h1>
    <p>這是一個自動更新的簡單儀表板，每天午夜會自動重新整理最新日期與隨機氣象資訊。</p>
    <p><strong>最後更新：</strong>{updated_at}</p>
    <p class=\"weather\">{weather}</p>
    <footer>Powered by GitHub Actions</footer>
  </div>
</body>
</html>
"""


def main() -> None:
    now = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    weather = random.choice(WEATHER_SNIPPETS)
    html = render_dashboard(now, weather)
    Path("index.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()
