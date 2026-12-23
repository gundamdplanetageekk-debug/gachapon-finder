# Gachapon Finder — 作業メモ（自動実行・手動実行の両方が読む）

- 収益化とアフィリエイトの最新の状況は **docs/AFFILIATE_STATUS.md** にある。収益リンクを触る前に、必ず読むこと。
- **Awin のリンク（プレースホルダー・ダミーURLも含む）は、オーナーから承認の連絡があるまで入れない。**
- **Booking.com（CJ）が承認されるまでは、Agoda と Klook の既存の導線を維持する。**
- 収益用のID・リンク先・スイッチは、オーナーの許可なしに変えない。
- このリポジトリは公開。鍵や個人情報、非公開のメモをコミットしない。
- オーナーへの報告は日本語、サイトの内容は自然な英語。
- Google AdSense パブリッシャーID: **ca-pub-5430601809748856**（公開情報。`build.py` の HEAD_COMMON に審査用スクリプト、ads.txt は build.py が `public/ads.txt` に出力）。`public/config.js` の ADS（ENABLED/ADSENSE_CLIENT/SLOTS）はオーナー管理のまま変えない。

## 新商品の英訳と自動投稿（2026-12-23〜）
- **新商品名は必ず英語にする。** 毎日の同期は翻訳キーがないと日本語名のまま載せるので、週次の見直しで `python3 scripts/sync_releases.py` を実行し、「still in Japanese」に出たIDを `data/releases_en.json` に `{"name": "英語名"}` で追加する（作品名は公式の英語表記）。
- 作品別ページは `characters.py`。条件に合う商品が4件以上ある作品だけ検索対象になる。新しい人気作品が4件以上になったら追加する。
- Pinterest用のRSSは `public/pins.xml`（`pins.py`）。1日2件ずつ増える。`data/pins.json` の日付は書き換えない。画像に作品のキャラクターやロゴを描かない。
