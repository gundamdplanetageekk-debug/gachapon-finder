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

## 検索対象のページを絞る（2026-12-23、オーナー承認）
- 2026-12-13 ごろから、japantravellabs.com 配下のサイトが Google 検索にほとんど出なくなった（手動対策なし。似たページの多さが原因と推測）。回復するまで、**検索対象のページを増やさない**。今あるページの確認・書き直しを優先する。
- noindex・サイトマップ対象外にしたもの: 月別の新商品（`/new-releases/YYYY-MM/`）、作品別（`/characters/`）、個別イベント（`/events/<id>/`）、詳しい説明のない店舗ページ。上の「検索対象になる」の条件（4件以上）は停止中。
- 店舗ページは、`data/spots.json` の `sections`（確認済みの独自の説明）が2つ以上ある店だけ検索対象になる（`build.py` の `store_indexed`）。数合わせの短い文では増やさない。
- noindex のページには AdSense のコードを入れない（2026-12-24、オーナー承認）。検索対象に戻したページには、ビルド時に自動でコードが入る。

- 都市・地区ページの手書きの案内は `city_plans.py`。`data/spots.json` の営業時間・台数・閉店を変えたら、該当する文も直す。
