# ASOBEAT ゲームホーム

- 公式トップ: https://asobeatapps-ops.github.io/
- ゲームホーム: https://asobeatapps-ops.github.io/gamehome/
- プライバシーポリシー: https://asobeatapps-ops.github.io/gamehome/privacy.html
- お問い合わせ: asobeat.apps@gmail.com

## ローカル確認

```sh
python3 -m http.server 8000
```

http://localhost:8000/ を開きます。`file://` ではJSONを読み込めない場合があります。

## ゲームの管理

`data/games.json` に、重複しない `id`、`title`、`description`、`genre`、`image`、`url`、`releaseDate`（YYYY-MM-DD）、`status` を設定します。`published` の作品のみが一覧に表示され、HTTPSのURLがある作品に遊ぶボタンが有効になります。公開前に実際のゲームの内容・URL・説明を確認してください。

ゲーム一覧・検索・ジャンル・並び替えの処理は `js/app.js` にあります。

## 注目TOP5

`data/ranking.json` の手動順位を先に表示します。`data/config.json` の `apiBase` に設定されたCloudflare APIの `/ranking` から30日間のプレイ数を取得し、公開中でHTTPSのURLがある作品を対象に自動順位を反映します。残りを手動順位・登録済み作品で補完します。非公開・未登録IDは除外し、API障害時は手動TOP5を維持します。

`js/asobeat-tracker.js` は各対応ゲームの実際の開始時に `ASOBEATTrack.play()` を呼んで使う共通トラッカーです。ホーム閲覧をプレイ数として送信するものではありません。APIやD1の設定変更は、このリポジトリの案内文更新には含めません。

## 広告・AdSense

AdSenseは申請中です。`index.html` のheadにはパブリッシャーID `ca-pub-3935348557592966` の確認用スクリプトを1回設置済みです。コード設置、所有権確認、審査承認、広告配信開始は別の段階です。

既存の `#ad-slot` は掲載予定位置のままで、CSSでは非表示です。広告枠の追加や自動広告の設定変更は行っていません。

`ads.txt` は、ルート用リポジトリ `asobeatapps-ops/asobeatapps-ops.github.io` で管理します。公開先は https://asobeatapps-ops.github.io/ads.txt です。`/gamehome/ads.txt` に複製しないでください。

審査結果・所有権確認・ads.txtの認識状態はAdSense管理画面で確認します。サイト側の整備は合格を保証しません。広告配信を始める前に、対象地域や広告設定に応じた同意管理とポリシーの整合性を確認してください。

## 情報、漏れすぎ。カード（2026-11-23）

`data/games.json`に`jouhou_moresugi`を追加。公開URLは`https://asobeatapps-ops.github.io/jouhou_moresugi/`。`assets/gameplay/jouhou_moresugi.jpg`は実際のオフィス探索画面のCanvasを撮影したものです。既存のゲーム情報、検索・並べ替え・TOP5・API設定・広告枠は変更していません。

## 作品紹介と遊び方（2026-12-01）

`guides/` に公開中の各ゲームの紹介ページを用意しています。ゲーム本体は変更せず、操作方法・見どころ・最初のコツ・記録の取り扱いを説明します。ゲームホームの `#guides` はJavaScriptを使わずに閲覧できます。広告枠の追加はありません。

- 公開作品のID・URL・画像：`data/games.json`（既存の検索・ランキングも使用）
- 作品ごとの紹介文：`data/guides.json`
- 静的HTML生成：`scripts/build-guides.py`（Python 3標準ライブラリのみ）
- 紹介用スタイル：`css/guides.css`

紹介文の更新後は、このリポジトリで以下を実行し、生成されたHTMLも一緒にコミットします。

```sh
python3 scripts/build-guides.py
node --test tests/navigation.test.cjs
```

公式トップの紹介も同時に更新する場合は、隣にチェックアウトしたユーザーサイトのパスを指定します。

```sh
python3 scripts/build-guides.py --root-site ../root
```

公開ゲームを追加した場合は `data/guides.json` にも実装で確認した情報を記載してください。未公開作品は紹介しません。紹介ページのゲーム画像は既存のプレイ画面を再利用し、脳内チェッカーのみ既存の紹介画像であることを明記しています。ゲームのルールや保存方法を変更した場合は紹介文も見直してください。
