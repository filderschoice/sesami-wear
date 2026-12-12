# ストア掲載情報の管理

Google Play Console へ提出する掲載情報を、このディレクトリで管理します。Play Consoleの各入力欄へ
転記する前の**原本**をここに置き、変更はすべてリポジトリ側で行います。

## ファイル一覧

| ファイル | 内容 | Play Consoleでの用途 |
| --- | --- | --- |
| [STORE_LISTING.md](STORE_LISTING.md) | アプリ名・短い説明・詳細な説明・カテゴリ・対象デバイス | ストアの掲載情報 |
| [PRIVACY_POLICY.md](PRIVACY_POLICY.md) | 収集する情報・保存方法・送信先・削除方法 | プライバシーポリシーURL、データ安全性の申告根拠 |
| [images/play_store_icon_512.png](images/play_store_icon_512.png) | 512x512 PNG（アルファチャンネルなし） | アプリアイコン |
| [images/play_feature_graphic_1024x500.png](images/play_feature_graphic_1024x500.png) | 1024x500 24bit PNG（アルファなし）。`scripts/make-feature-graphic.py` で作る（下記「機能グラフィック」） | 機能グラフィック |
| [images/screenshots_captioned/](images/screenshots_captioned/) | スマートフォン用8枚（説明文入り） | スクリーンショット（スマートフォン） |
| [images/screenshots/](images/screenshots/) | スマートフォン用8枚（元画像）・Wear OS用9枚（投入は8枚） | Wear OS用の投入元。スマートフォン用は説明文入り画像の元画像として残す |

`images/screenshots/` の内訳は次のとおりです。スマートフォン用（`phone_*`）は、Play Consoleへ投入するのは
説明文入りの `images/screenshots_captioned/` の同名ファイルです（下記「説明文入りの画像」）。元画像は
紹介ページ（`site/`）とウィジェットのプレビュー画像（`scripts/make-widget-previews.py`）の元として残すため、
上書きしません。ファイル名の接頭辞がPlay Consoleの投入先の枠に
対応します（スマートフォン用とWear OS用は別の枠です）。

| ファイル | 内容 | サイズ |
| --- | --- | --- |
| `phone_1_widget_locked.png` | ホーム画面ウィジェット（全施錠中、タップで選ぶ）。2x1と4x2をどちらも全デバイスで並べて表示。取得時刻は日時表示。アプリのウィジェット一覧のプレビュー画像の元でもある（差し替えたら `scripts/make-widget-previews.py` で作り直す） | 1350x2400 |
| `phone_2_widget_unlock_confirm.png` | ウィジェットのタップで開く、施錠・解錠を選ぶ画面（全デバイス。［キャンセル｜全施錠｜全解錠］）。背後は一部解錠のウィジェット | 1350x2400 |
| `phone_3_widget_unlocked.png` | ホーム画面ウィジェット。2x1は1台（玄関、解錠中）、4x2は全デバイス（一部解錠、タップで選ぶ） | 1350x2400 |
| `phone_4_device_list.png` | アプリ主画面（Sesameごとのカード。状態バッジ・電池・角度・最終取得時刻・経路・Bluetoothの到達状況・「鍵を操作」（施錠・解錠を選ぶ画面）と「Bluetooth」（ダイヤル操作・接続確認のメニュー）のボタン・API呼び出し回数。右上のBluetoothアイコンと、一覧末尾の「全デバイスの接続確認」を含む） | 1350x2400 |
| `phone_5_menu.png` | 右上の歯車「⚙」から開く設定画面（接続＝操作の経路・Bluetoothで直接操作／通知／ホーム画面＝ウィジェットを追加／サポート＝ヘルプ・操作履歴（診断ログ）） | 1350x2400 |
| `phone_6_radar.png` | Bluetooth接続の確認（レーダー）。Sesameの電波を輪の上に示し、距離の目安・電波強度と、「接続を試す」の成功（電池残量・角度）、接続の保持を表示 | 1350x2400 |
| `phone_7_radar_all.png` | 全デバイスの接続確認（1枚のレーダーに全台。台ごとの段階・距離・ダイヤル操作への入口。「全台の接続を試す」） | 1350x2400 |
| `phone_8_dial.png` | ダイヤル操作（Bluetoothで直接操作。サムターンの角度を針で表示し、半周なぞって施錠・解錠） | 1350x2400 |
| `wear_1_complication.png` | ウォッチフェイスのコンプリケーション（施錠状態の表示） | 384x384 |
| `wear_2_tile_locked.png` | タイル（全デバイス、全施錠中、タップで選ぶ）。ウォッチのタイル追加の一覧のプレビュー画像の元でもある（差し替えたら `wear/src/main/res/drawable-nodpi/tile_preview.png` へも写す、BL-310） | 384x384 |
| `wear_4_tile_mixed.png` | タイル（全デバイス、一部解錠、タップで選ぶ）。複数デバイスの状態が混在した場合 | 384x384 |
| `wear_5_unlock_confirm.png` | タイルのタップで開く、施錠・解錠を選ぶ画面（全デバイス。「全施錠」「全解錠」の2ボタン。やめるときは右へスワイプ） | 384x384 |
| `wear_6_device_select.png` | 操作対象デバイスの選択画面 | 384x384 |
| `wear_7_radar.png` | 接続確認（レーダー）。Sesameの電波を輪の上に示し、段階（発見）と距離の目安（約2m）を表示 | 384x384 |
| `wear_8_radar_connected.png` | 「接続を試す」に成功した接続確認（接続OK・電池残量・角度） | 384x384 |
| `wear_9_radar_all.png` | 全デバイスの接続確認（台ごとの名前・段階・距離の一覧）。Play Consoleへは投入しない（下記） | 384x384 |
| `wear_10_control_panel.png` | 操作専用タイル「Sesami 操作パネル」（上に「全台の鍵を操作」、下に台ごとの状態。玄関だけ解錠中の3台。BL-307の1ボタン化の後に撮り直し）。操作パネルのタイル追加の一覧のプレビュー画像の元でもある（差し替えたら `wear/src/main/res/drawable-nodpi/tile_control_preview.png` へも写す、BL-310） | 384x384 |

- 2026-11-21に、施錠・解錠を選ぶ画面（BL-295）と主画面のカードの「施錠」「解錠」ボタンに合わせて、スマートフォン用の
  `phone_1`〜`phone_4` とWear OS用の `wear_2` / `wear_4` / `wear_5` をPixel 8 Pro / Pixel Watch 2実機で撮り直し、
  操作専用タイルの `wear_10_control_panel` を追加しました（0.17.0の表示。BL-296）。撮影モードの見本の3台を使っており、
  実Sesame・実資格情報は使っていません。ホーム画面の配置は2x1を左上・4x2をその下に変えています（2x1は
  `phone_1` / `phone_2` が全デバイス、`phone_3` が玄関）。スマートフォン用の加工はこれまでと同じ（ステータスバーとドックはモザイク、
  壁紙はウィジェットとダイアログ以外をぼかす）で、ウォッチの画面は加工していません。`phone_1` の差し替えに合わせて
  ウィジェットのプレビュー画像と説明文入りの画像も作り直しました。`phone_4` は、同じ日にカードのボタンを「鍵を操作」
  「Bluetooth」の2つへまとめた（BL-303）後の表示で撮り直しています。
- 2026-11-21（同日の後ほど）に、ウォッチのタイルの取得時刻をウィジェットと同じ日時表記（「11/21 17:50」）へ変えた（BL-313）のに合わせて、
  `wear_2_tile_locked` と `wear_4_tile_mixed` をPixel Watch 2実機で撮り直しました（撮影モードの見本の3台、全デバイスのタイル。ウォッチの画面は
  加工していません）。`wear_2` と同じ画像を、タイル追加の一覧のプレビュー（`tile_preview.png`）へも写しました。ほかのウォッチの画像は
  時刻の文言が写らないため据え置きです。
- Wear OS用はGoogle Playの上限（8枚）を超えるため、`wear_10_control_panel` を入れる代わりに `wear_9_radar_all` を
  Play Consoleへ投入しません（接続確認は `wear_7` / `wear_8` で伝わるため。2026-11-21、BL-296で選んだ既定。画像は紹介ページ用に残します）。
- 2026-11-08に、設定画面の再編・接続確認の追加に合わせて `phone_4_device_list` / `phone_5_menu` の2点を
  Pixel 8 Pro実機（ダークテーマ・撮影モードの見本の3台・「目印を10分隠す」）で撮り直しました（BL-284）。
  アプリ内の画面のためステータスバーだけをモザイクにしています。Google Playのスマートフォン用は最大8枚のため、
  同じ日に補助画面の `phone_6_device_edit`（追加・編集画面）と `phone_7_help`（ヘルプ）を外し、
  Bluetooth接続の確認（レーダー）の `phone_6_radar` / `phone_7_radar_all` に入れ替えました
  （撮影モードはBluetoothを使わず見本の電波を出すため、実機のSesameは要りません）。Wear OS用にも
  `wear_7_radar` / `wear_8_radar_connected` / `wear_9_radar_all` を追加しました（Pixel Watch 2実機・同じ撮影モード。ウォッチの画面は
  実機の状態が写らないため加工していません。「接続を試す」の成功後の画面は、スマートフォンの画面を点けたまま撮る必要があります）。
- スマートフォン用の `phone_1`〜`phone_8` は、2026-10-17にPixel 8 Pro実機（ダークテーマ）で撮り直しました
  （0.14.3。ウィジェットの日時表示・UIのモダン化・「操作履歴（診断ログ）」への改名・ダイヤル操作の追加、
  BL-236 / BL-237 / BL-243 / BL-245 を反映。BL-250）。デバッグ版の撮影モード（README.md「撮影モード（デバッグ版のみ）」）
  で見本の3台（玄関・勝手口・ガレージ）と状態を出しているため、実Sesameデバイス・実資格情報は使っておらず、
  実デバイス名も写っていません。アプリ内の画面（`phone_4`〜`phone_8`）は撮影モードの「目印を10分隠す」（BL-249）で
  「📷 撮影モード」とメニューの項目を消して撮っています。編集画面のapikey欄は、撮影用の内部の値
  （`showcase-dummy`）が写らないよう、保存せずに `DUMMYAPIKEY0001` へ打ち替えて撮っています。
- 実機の状態が写るステータスバーはモザイク、ホーム画面の3点はドックもモザイクにし、壁紙はウィジェットと
  ダイアログ以外をぼかしています（手順は Skill `store-screenshot-masking`）。いずれも内容を切らずに左右へ
  背景色の帯（`#1E3A5F`）を足して9:16（1350x2400）へ整えています。Play Consoleは縦横比の上限があり、
  実解像度のままでは弾かれる可能性があるためです。
- 0.13.0（2026-09-21）まではアプリ内の画面をAndroidエミュレータ（AVD `nocompanion`）とモックAPIで撮っていました。
  撮影モード（BL-212 / BL-213）と目印を隠す操作（BL-249）で、実機でも実Sesame・実資格情報なしに撮れるようになったため、
  0.14.3は実機で撮りました（ウィジェットと同じ見本のデバイス名で揃う）。
- ファイル名の番号はPlay Consoleへ投入する順序に対応します。スマートフォン用は「ウィジェットの
  状態表示 → 操作の確認 → アプリ画面 → 設定 → ヘルプ → ダイヤル操作」、Wear OS用は「状態表示 → タイルの
  各状態 → 操作の確認 → 設定」の流れで並べています。
- Google Playの上限（各8枚）に合わせ、Wear OS用は接続確認の追加で9枚になったため、表示の差が小さい
  `wear_3_tile_unlocked`（タイル・全解錠中）を外しました（2026-11-08。番号は欠番のままで、投入順は番号順です）。
  紹介ページ（`site/`）には枚数の上限が無いため、同名の画像を残しています。
- Wear OS用の `wear_6` は、2026-09-25にPixel Watch 2実機で撮り直しました（0.14.0。同時に撮った `wear_2` / `wear_4` は2026-11-21に再度撮り直し）。
  タイルは帯の経路マーク（図柄）・左列の幅・帯の色の変更を反映しています。撮影モードの見本の3台
  （玄関・勝手口・ガレージ）で状態を作っているため、実物のセサミは操作しておらず、デバイス選択画面にも
  実デバイス名は写っていません。画面をそのまま保存しており、加工はしていません（384x384）。
- `wear_1_complication.png` は2026-09-06撮影のままです。
  撮影時の文字盤が手元に無いため撮り直しておらず、0.13.0で長いテキストへ加わった経路の絵文字と
  最終取得時刻は写っていません。
- Wear OSエミュレータ（AVD `wearos`）はスマートフォンのエミュレータとペア設定できず、タイルが常に
  「スマホ未接続」表示になるため撮影には使えません（`docs/INSTALL.md`「1.8」）。

### 機能グラフィック

`images/play_feature_graphic_1024x500.png` は、掲載文（STORE_LISTING.md）と文言を揃えるため、2026-12-12に
`scripts/make-feature-graphic.py` で作り直しました（それまでは「既存アイコンと図形・テキストの座標指定合成」の手作業の画像）。
見出し「Sesami Wear」、サブ「手首のウォッチやホーム画面から、アプリを開かずにSesameを施錠・解錠」、
「Bluetoothとインターネットを自動で切り替え」の3つで、機種名や「対応」の断言は入れていません。鍵の図柄は
`images/play_store_icon_512.png` から切り出して使います。文言は同スクリプトの定数（`TITLE` / `SUB_LINES` / `NOTE`）で持ち、
直したら次を実行します（Pillowが必要。フォントは同梱せず、既定でWindows標準のNoto Sans JPを参照します）。

```bash
python scripts/make-feature-graphic.py
```

### 説明文入りの画像

`images/screenshots_captioned/` は、`phone_1`〜`phone_8` の元画像へ機能の短い説明文を入れた版です
（1350x2400・24bit PNG。上端400pxを帯色 `#1E3A5F` の説明文の領域とし、元画像は高さ2000pxへ縮小して下側へ置いています）。
Wear OS用（`wear_*`）は、ユーザーの決定（2026-11-19）により説明文を入れず、元画像をそのまま掲載します。
Wear OS用はアプリの画面そのものを求められる可能性が高く、文字の追加で審査が差し戻されるのを避けるためです
（Google Playの要件の一次情報は未確認）。

| ファイル | 説明文 |
| --- | --- |
| `phone_1_widget_locked.png` | ホーム画面から 施錠・解錠 |
| `phone_2_widget_unlock_confirm.png` | 施錠か解錠かを 選んでから実行 |
| `phone_3_widget_unlocked.png` | 1台ずつ・全台まとめて 状態がひと目で分かる |
| `phone_4_device_list.png` | Sesameごとの状態を確認して アプリから施錠・解錠 |
| `phone_5_menu.png` | 操作の経路や通知を設定 |
| `phone_6_radar.png` | Bluetoothの届き具合を レーダーで確認 |
| `phone_7_radar_all.png` | 全台の接続をまとめて確認 |
| `phone_8_dial.png` | ダイヤルをなぞって Bluetoothで直接操作 |

作り直しは、元画像を差し替えたとき、または説明文（`scripts/caption-screenshots.py` の `CAPTIONS`）を
直したときに行います（Pillowが必要。フォントは同梱せず、既定でWindows標準のNoto Sans JPを参照します）。

```bash
python scripts/caption-screenshots.py
```

リリースごとの「このリリースの新機能」欄の文面は、このディレクトリではなく
[../RELEASE_NOTES.md](../RELEASE_NOTES.md) の各バージョンの「ストア掲載用の要約」で管理します。

## Play Consoleの入力項目との対応

| Play Consoleの項目 | 参照元 | 備考 |
| --- | --- | --- |
| アプリ名 | STORE_LISTING.md「アプリ名」 | 30文字以内 |
| 短い説明 | STORE_LISTING.md「短い説明」 | 80文字以内 |
| 詳細な説明 | STORE_LISTING.md「詳細な説明」 | 4000文字以内 |
| アプリのカテゴリ | STORE_LISTING.md「カテゴリ（案）」 | |
| アプリアイコン | images/play_store_icon_512.png | 512x512、32bit PNG（アルファなし） |
| 機能グラフィック | images/play_feature_graphic_1024x500.png | 1024x500、24bit PNG（アルファなし） |
| スクリーンショット（スマートフォン） | images/screenshots_captioned/phone_*.png | 最低2枚。説明文入りの方を投入する |
| スクリーンショット（Wear OS） | images/screenshots/wear_*.png | スマートフォン用とは別の枠へ投入する |
| プライバシーポリシーURL | PRIVACY_POLICY.md（下記「公開URL」） | 必須項目 |
| データ安全性（Data safety） | PRIVACY_POLICY.md の記載内容 | 申告済み（下記「データ安全性の申告内容」） |
| サポートメールアドレス | PRIVACY_POLICY.md「お問い合わせ先」 | 必須項目 |
| このリリースの新機能 | ../RELEASE_NOTES.md「ストア掲載用の要約」 | 500文字以内 |

## プライバシーポリシーの公開URL

Play Consoleは、誰でも閲覧できるURLでのプライバシーポリシー掲載を求めます。本リポジトリのPublic公開後は、
次のURLをそのまま利用できます。

```text
https://github.com/filderschoice/sesami-wear/blob/main/docs/store/PRIVACY_POLICY.md
```

- URLはブランチ名（`main`）を含むため、ブランチ名を変更した場合はPlay Console側の登録も更新します。
- 恒久的なURLが必要になった場合はGitHub Pagesでの公開へ切り替えます（その場合も原本は本ファイル群です）。

## データ安全性の申告内容

2026-09-07にPlay Consoleへ申告済みの内容です。実装（`core.api.SesameApiClient.sendCommand`が
実際に送信する項目）に基づいて決定しています。再申告・内容変更の際はこの表を基準にします。

| 設問 | 回答 |
| --- | --- |
| ユーザーデータを収集または共有するか | はい |
| 転送中のデータは暗号化されるか | はい（Sesame APIはHTTPS） |
| ユーザーがデータの削除をリクエストできるか | いいえ（削除導線は未実装。端末内の登録削除のみ可能） |
| 独立したセキュリティ審査（MASA）を受けたか | いいえ |

申告したデータタイプは次の2つのみです。いずれも「収集」「共有」の両方に該当し、一時的な処理ではなく、
利用者にとって必須、目的は「アプリの機能」のみとしています。

| データタイプ | 該当する値 |
| --- | --- |
| 個人情報 > ユーザーID | `apikey` |
| デバイスIDまたはその他のID | Sesameデバイスの `uuid` |

- **`secretKey` は申告対象外です。** 端末内でAES-CMAC署名の計算にのみ使用され、端末外へ送信されないため、
  Googleの「収集」の定義（端末外への送信）に該当しません。認証情報として申告しないよう注意してください。
- 送信先のSesame APIはCANDY HOUSE社（第三者）が運営するため、「収集」だけでなく「共有」にも該当します。
- 広告ID（`AD_ID`）は使用していません。広告SDKを含まないため、マージ後のマニフェスト・AABのいずれにも
  `com.google.android.gms.permission.AD_ID` は含まれません（広告の宣言は「いいえ」）。

## 更新手順

1. 掲載内容を変更する場合は、このディレクトリのファイルを更新します（Play Console側を直接書き換えて
   原本と乖離させないこと）。
2. 文字数の上限（上表参照）を超えていないか確認します。
3. `npx markdownlint-cli2 "**/*.md"` を実行します。
4. Play Consoleへ転記し、反映日を各ファイルの「最終更新日」へ記録します。
5. プライバシーポリシーを変更した場合は、データ安全性の申告内容に影響がないかもあわせて確認します。
6. 機能グラフィックの文言を直した場合は、`python scripts/make-feature-graphic.py` で作り直します（上記「機能グラフィック」）。
7. スクリーンショットを撮り直す場合は、Androidエミュレータで撮影します（手順はスキル
   `store-screenshot-capture`）。0.14.3では、ウィジェットと見本のデバイス名を揃えるため、デバッグ版の
   撮影モードで実機を使いました（アプリ内の画面は「目印を10分隠す」を押してから撮り、加工はスキル
   `store-screenshot-masking`）。実機のPlayストア版では実資格情報と実デバイス名が写り、
   操作すると実際の鍵が動くため使いません。Wear OS用は、ウォッチ側の表示を
   変えたときにPixel Watch 2の実機で撮り直します。

## 関連ドキュメント

- [../RELEASE_NOTES.md](../RELEASE_NOTES.md): バージョンごとの変更点とストア掲載用の要約
- [../SUPPORT.md](../SUPPORT.md): 利用者向けのサポート窓口・アップデート確認先
- [../../README.md](../../README.md): リリースビルド手順（署名・AAB作成）
- [../records/managed/BACKLOG.md](../records/managed/BACKLOG.md): Google Play公開に関する人手検証タスク
  （未対応分の有無は同ファイルを参照してください）
