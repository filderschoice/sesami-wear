# 変更履歴

このリポジトリの運用ルール・ドキュメント・ガードレールの変更は本ファイルに記録します。
記録先は変更の種類によって分かれています。

- アプリ利用者向けのバージョンごとの変更点: [docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md)
- コード修正1件ごとの実施記録: [docs/records/managed/EXECUTE.md](docs/records/managed/EXECUTE.md)
- 本ファイル: 上記以外（運用ルール、ドキュメント構成、ガードレールの変更）

## 2026-12-24（紹介ページの公開反映の完了）

- `docs/records/managed/BACKLOG.md`: BL-321（紹介ページの gh-pages 反映）を完了として削除した。ユーザーが反映し、
  公開ページの「Google Playで入手」ボタン、版表記 1.0.001、掲載ページの応答（HTTP 200）を確認した

## 2026-12-24（製品版公開中の案内への切り替え）

製品版の公開（1.0.001）を受け、クローズドテスト・未公開を前提にした記述を直した（BL-319）。コード変更はない。

- `README.md` / `docs/SUPPORT.md` / `docs/INSTALL.md`: 配布状況を「Google Playで公開中」にし、掲載ページへのリンクを入れた
- `docs/CLOSED_TEST.md`: 参加手順を、募集終了と登録解除の案内へ置き換えた（テストのトラックは閉じていない）
- `CLAUDE.md`: 参照先マップの `docs/CLOSED_TEST.md` の説明を、上記の内容に合わせた（ユーザー承認）
- `site/index.html` / `site/app.json` / `site/README.md`: ボタンと配信の表記を製品版向けにし、`status` を `released` にした
- `docs/RELEASE_NOTES.md`: 1.0.001の「未リリース」を公開を確認した日付へ直し、1.0.0は配信していない旨を追記した
- ストア掲載文に該当する記述は無く、この変更に伴うPlay Consoleへの転記は不要
- `docs/store/STORE_LISTING.md` の公開状況と `docs/records/managed/DESIGN.md` の配布の経緯・スプラッシュの確認範囲を直した。
  以前の掲載文・画像はPlay Consoleへ反映済みとユーザーから確認できたため、同ファイル冒頭の転記・差し替えの注記を削除した（BL-322は起票後に完了として削除）

## 2026-12-24（1.0.001の製品版配信の完了とBACKLOGの整理）

1.0.001（mobile versionCode 18 / wear 1016）がGoogle Playの審査を通過した。掲載ページ
<https://play.google.com/store/apps/details?id=com.sesamiwear.mobile> の公開と、タグ v1.0.001・GitHub Releaseの
公開を確認した。1.0.0は差し戻されて配信していないため、タグ v1.0.0 は作らない。

- `docs/records/managed/BACKLOG.md`: BL-318（製品版の配信）とBL-320（スプラッシュ画面の確認と1.0.001の提出）を
  完了として削除した。BL-318のうち紹介ページの gh-pages 反映はBL-321として起票した
- BL-320のスプラッシュ画面は、実機（Pixel Watch 2）ではアプリ一覧からの起動だけを確認した。タイルと
  コンプリケーションの設定画面を開く経路は、実機未確認のまま審査を通過した

## 2026-12-17（1.0.001: Wearアプリのスプラッシュ画面）

Google Playの審査で、Wearアプリの品質ガイドライン WO-V15（スプラッシュ画面にアプリアイコンが表示されない）として1.0.0が差し戻された。
対応としてwearへスプラッシュ画面を追加し、審査が通るまでパッチを上げる方針（ユーザー指示）で版を1.0.001とした（BL-320）。

- `scripts/version.properties` / `site/app.json` / `site/index.html`: 1.0.001（versionCode 18 / wear 1016）へ更新した
- `docs/RELEASE_NOTES.md` / `docs/store/STORE_LISTING.md`: 1.0.001の節と「このリリースの新機能」の要約（76字）を追加し、文字数の表を更新した
- `docs/records/managed/BACKLOG.md`: ウォッチ実機での確認とGoogle Playへの1.0.001の提出（BL-320）を起票し、BL-318の提出物を
  1.0.001へ読み替える旨を追記した
- 円形アイコンの見え方は実機・エミュレータで未確認。ここまでの変更は審査の再提出前に人が確かめる

## 2026-12-12（ストア掲載アセットの総点検と機能グラフィックの作り直し）

ストア掲載文の見直し（機種名を前面に出さない、「対応」と断言しない）に合わせて、掲載アセットを点検しました。
コード修正は伴いません。

- `docs/store/images/play_feature_graphic_1024x500.png`: 旧画像は「Pixel Watch とホーム画面ウィジェットから施錠・解錠」
  「タイル・コンプリケーション・ウィジェットに対応」で、掲載文と文言が合わなかったため作り直した（見出し「Sesami Wear」、
  サブ「手首のウォッチやホーム画面から、アプリを開かずにSesameを施錠・解錠」、「Bluetoothとインターネットを自動で切り替え」）。
  1024x500・24bit PNG・アルファなし。生成スクリプト `scripts/make-feature-graphic.py` を追加した
- `scripts/caption-screenshots.py` / `docs/store/images/screenshots_captioned/phone_4_device_list.png` / `docs/store/README.md`:
  説明文の「セサミ」を「Sesame」へ統一し、画像を作り直した（ほかの7枚は出力が変わらない）
- `docs/store/README.md` / `docs/store/STORE_LISTING.md`: 機能グラフィックの作り方と更新手順を追記し、Play Consoleへの
  画像の差し替えが必要な旨を記した
- `docs/records/managed/BACKLOG.md`: BL-318へ、機能グラフィックと `phone_4` の説明文入り画像の差し替えを追記した
  （スクリーンショット自体の差し替え不要の判断は据え置き）
- 点検で食い違いなし: `site/` の画像・文言（機種名は仕様・検証状況の表にだけあり、事実どおり）。
  据え置き（実機撮影が必要）: `phone_5_menu` ほかの0.16.0以前の表示の画像、`wear_1_complication`（2026-09-06撮影）

## 2026-12-12（1.0.0のリリース準備）

Google Playの製品版へのアクセスが承認された（2026-12-12）ため、次の版を1.0.0（製品版として初の版）とするリリース準備を行った
（BL-318 / BL-319 / BL-314 / BL-106）。

- `docs/RELEASE_NOTES.md`: 1.0.0（2026-12-12）を追加した。0.17.0から1.0.0までの利用者に見える変更（送信後の状態確認の
  改善・機種の書き方の見直し）と、ストア掲載用の要約を載せた
- `scripts/version.properties`: versionCode 17 / wear 1015 / versionName 1.0.0 へ更新した（署名付きAAB x2をビルド、署名SHA256一致確認済み）
- `site/`: 紹介ページの版表記を1.0.0へ更新した。「クローズドテスト」の記述は公開前のため変更していない
- `docs/records/managed/BACKLOG.md`: 1.0.0の配信・タグ作成（BL-318。ユーザー作業）と、公開後の「クローズドテスト」記述の
  整理（BL-319。BL-318完了後に着手）を起票した。製品版アクセスの承認でBL-106を完了として削除した。
  BL-314（0.17.0の配信）は、0.17.0が両トラックで公開済み（クローズドテスト）と確認でき、タグ・GitHub Releaseも作成済みのため完了として削除した（製品版は1.0.0から）
- `docs/store/STORE_LISTING.md`: 掲載文を1.0.0に合わせて見直した。「主な機能」の「セサミ」を「Sesame」へ統一し、
  「アプリが使う権限」のBluetoothの記述を「許可しない場合もインターネット経由で施錠・解錠・状態取得を利用できます
  （Bluetooth専用の機能を除く）」へ直した（Play Consoleのデータセーフティ申告は変更なし）。通知の権限の説明は、
  電池・解錠のお知らせも含むため「だけ」を外した。画像は1.0.0の配信時に差し替え不要（ユーザー判断）とし、
  差し替え時期の記述を「1.0.0の配信時」へ改めた
- `docs/store/STORE_LISTING.md`（詳細な説明の整理）: 見直しの途中で3904字になった「詳細な説明」を3038字へ整理した
  （上限4000に対する余裕を確保）。冒頭の5つの利点を3つへまとめ、機能そのものは残したうえで、細部
  （電池残量の表示先と警告の印、一覧末尾の更新ボタン、コンプリケーションの枠の種類、ウィジェットのサイズ変更・テーマ色・TalkBack、
  二重送信防止など）の記述を省略した。機種の補足・ウォッチ側の別途インストールの注意・必要な準備・権限・サポート・
  非公式の表記は維持した。文字数の実測値の表は、詳細な説明3038字・短い説明60字（変更なし）・
  「このリリースの新機能」157字（1.0.0の要約）へ更新した

## 2026-12-08（機種表記を動作確認の状況へ寄せる）

「Sesame 5専用」と読める機種表記を、機種別の対応状況の正本である `docs/USER_GUIDE.md`「動作確認の状況」へ
寄せた（BL-316）。「対応」とは断言せず、開発者が実機で確認したのはSesame 5 + Hub 3のみである事実は維持した。

- `README.md` / `docs/CLOSED_TEST.md` / `docs/store/STORE_LISTING.md` / `docs/records/managed/DESIGN.md`: 冒頭の機種表記を
  Sesameシリーズ＋利用ガイド参照へ変更した。`STORE_LISTING.md` の「詳細な説明」はPlay Console上の掲載文へ転記が必要
- `docs/store/STORE_LISTING.md`（続き）: 機種名を前面に出さず、利用者が得る価値（手首からワンタップ・ウィジェット・
  Bluetoothとインターネットの自動切り替え・複数台・誤操作防止）から読み始める構成へ見直し、機能一覧を用途別にグループ化した。
  文字数の実測値も更新した。Bluetooth直接操作は機能として書き、全機種で使えるとは書いていない
- `docs/store/STORE_LISTING.md`（差分点検の指摘への対応）: 「必要な準備」へHub 3 / Wi-Fiモジュール2の要否を追記し、ウィジェットを設定画面から置ける旨を戻した。機種の確認状況の補足は、詳細な説明冒頭の1文（Bluetooth直接操作を含む・利用ガイドのURL付き）に集約し、短い説明と機能の箇条書きは宣伝性のある言い切りに戻した
- `docs/store/STORE_LISTING.md`（日本語の整合）: ホーム画面（スマホ側）と矛盾する「スマホを出さずに」を「アプリを開かずに」へ、事実と合わない「ワンタップ」を「すばやく」へ直し、長い1文の分割・表記（Watch単体→ウォッチ単体）・箇条書き末尾の句点を揃えた
- `docs/records/managed/BACKLOG.md`: BL-317（BLEのモデルコード判定の照合調査）を起票した
- `site/`: 紹介ページは既に機種を限定していないため変更なし
- `docs/records/managed/BACKLOG.md`: BL-106へ製品版アクセスの申請（承認待ち）を追記した

## 2026-11-21（BL-297の実機検証結果の記録）

BL-297の人手検証（手順書 VERIFICATION-0.17.0 の No.1〜17）を、Claude Codeがadbで操作して実機（Pixel 8 Pro・Pixel Watch 2、
撮影モード）で確かめ、スマホ未接続時に押せない表示（No.16）はユーザーが確認した。結果を記録した。

- `docs/records/managed/BACKLOG.md`: BL-297へ確認済みの範囲を追記し、残りを「送信中の無効化」だけにした（状態は進行中のまま）
- `docs/records/managed/DESIGN.md`: 操作専用タイルの実機検証結果を記録した（送信後はタイルへ戻る）
- BL-306（Hub 3オフライン時の送信後の状態確認）は未実施のまま。BL-314（配信）の前提は変わらない

## 2026-11-21（0.17.0のリリース準備）

0.17.0のリリース準備を行った（BL-314）。

- `docs/RELEASE_NOTES.md`: 0.17.0の「未リリース」を日付（2026-11-21）へ確定した
- `scripts/version.properties`: versionCode 16 / wear 1014 / versionName 0.17.0 へ更新（署名付きAAB x2をビルド）
- `site/`: 紹介ページの版表記を0.17.0へ更新した
- BACKLOG へ配信・タグ作成（BL-314）を起票した。実機検証（BL-297 / BL-306）の結果待ち

## 2026-11-21（BL-297の実機確認の追記）

BL-297の残り項目を実機（Pixel 8 Pro・Pixel Watch 2、撮影モード）でClaude Codeがadbで確かめ、結果をBACKLOGへ追記した。
タイル追加の一覧の並び、操作パネルの4台・6台（「他N台」）・0台の表示を確認した。スマホ未接続時と送信中の無効化は確かめられず、
ユーザーの確認に残した。撮影モードの「見本の3台に置き換える」の後に主画面が読み直されない点を気づいた点として記録した。

## 2026-11-21（ドキュメント点検: BL-307〜BL-309への追随）

BL-307（操作パネルの1ボタン化）・BL-308（一覧の末尾の「全台の鍵を操作」）・BL-309（一覧から開いた選ぶ画面の戻り先）の後に、
リポジトリ内のドキュメントを点検した。相対リンクの切れは無かった。

- `docs/RELEASE_NOTES.md`: 0.17.0の「改善」に、一覧から開いた選ぶ画面を閉じると一覧へ戻ることを加えた
- `docs/store/STORE_LISTING.md`: 文字数の実測値を取り直した（詳細な説明 3451／4000）
- `docs/design/UI_DESIGN.html`: 対象コミットを ca61b45 へ改め、BL-307〜BL-309の反映を更新手順の注記と状態一覧の説明に加えた
- `wear.action.SesameActionActivity`のKDoc: 起動元（Tile・操作パネル・一覧）と、施錠の直接指定がアプリ内から使われなくなったことを直した
- タップで施錠・解錠を選ばせる導線を mobile / wear で突き合わせた。タイル・操作パネル・一覧（行と末尾）・ウィジェット・クイック設定タイル・
  カードの「鍵を操作」はすべて選ぶ画面を開く。例外は、スマホのアプリアイコン長押しの「全施錠」（ボタン名が操作そのもの）と、
  Bluetoothの「ダイヤル操作」（半周なぞる専用の操作）の2つ

## 2026-11-21（BL-294の原因が確定）

ユーザーがHub 3をインターネットへ再接続したところ、同じ操作で実機が動いた。アプリ上は施錠・解錠に切り替わるのに
Sesameが動かなかった原因は、Hub 3のネット未接続（クラウドはHTTP 200で受理するが実機へ届かない）と確定し、BL-294を
完了としてBACKLOGから削除した。DESIGN.md「送信後の状態確認」へ結果を記録し、成功時の`Log.w`は操作履歴の通信の詳細でも
使うため残すことにした。未確認の2点（Hub 3オフライン時の送信後の状態確認の結果、状態取得の`timestamp`の意味）は
BL-306（人手検証）へ引き継いだ。`docs/USER_GUIDE.md`「困ったときは」に、Hub 3がオフラインでも成功に見える症状と対処を加えた。

## 2026-11-21（BL-294の実機調査の途中経過を記録）

アプリ上は施錠・解錠に切り替わるのにSesameが動かない件（BL-294）を、Pixel 8 Proのログと操作履歴の「通信の詳細」（BL-302）で調べた。
Web APIはどちらの命令もHTTP 200（本文18バイト）で受理しており、ユーザーの確認でHub 3がインターネットに接続できていない
可能性が高いと分かった。BL-294を`進行中`にし、結果と残る確認（Hub 3の復旧後の再試行、オフライン時の送信後の状態確認の挙動）を追記した。

## 2026-11-21（公開向けの掲載文・紹介ページを0.17.0へ追随）

ユーザーの判断（2026-11-21。操作パネルを掲載文へ書き足す、公開向けの記述は0.17.0のリリースに合わせて直す）により、
BL-299を実施した（BACKLOGから削除）。

- `docs/store/STORE_LISTING.md`「主な機能」: タイルの説明を「タップで施錠・解錠を選ぶ画面」へ直し、操作専用タイル
  「Sesami 操作パネル」、カードの「鍵を操作」、送信後の状態確認、操作履歴の通信の詳細、接続確認を加えた。
  「解錠は確認ダイアログを経由し、施錠は即時実行」を削除した。文字数の実測値を直した（詳細な説明 3464／4000、新機能 185／500）
- `docs/CLOSED_TEST.md`: 「タイルをワンタップで施錠」「確認画面」を直し、0.17.0の動きを加えた
- `site/`: 操作の流れ（タップ→選ぶ画面→操作パネル）・機能カード・画面の説明と`alt`・使い方を直した。画像は撮り直したストア画像から
  作り直し（`phone-widget`・`phone-2`〜`phone-4`・`wear-tile-locked`・`wear-tile-mixed`・`wear-unlock-confirm`）、
  `wear-control-panel.png`を加えた。古い「タップで全施錠」が写る`wear-3-tile-unlocked.png`は撮り直していないため削除した。
  版の表記（v0.16.0）は0.17.0のリリース作業で上げる
- Play Consoleへの掲載文・画像の反映はユーザーが行う

## 2026-11-21（UI設計書を0.17.0の画面へ追随）

`docs/design/UI_DESIGN.html` を、対象コミット 84b7116（2026-11-09）から dd80f61 までのUI変更へ追随させた（BL-305。BACKLOGから削除）。
生成スクリプトが残っていないため、前回と同じくHTMLを直接編集した（Skill `ui-design-doc-html`）。

- 主画面: カードの再現図4枚と部品表を「鍵を操作」「Bluetooth」の2ボタンへ直し（BL-303）、選ぶ画面と「Bluetooth」メニューの図を加えた。
  失敗理由の表へ「未反映」（BL-293）を加えた
- 遷移図: カードの2つのメニュー、タップ（施錠中・解錠中・一部解錠とも選ぶ画面。BL-304）、操作専用タイルを反映した
- ウィジェット・タイル・ウォッチの状態一覧: 再現図の操作文（「タップで解錠」など10か所）を「タップで選ぶ」へ直し、操作の表を直した。
  選ぶ画面の幅を画面の90%で描き直した（BL-301）
- 設定画面に「送信後の状態確認」の行とダイアログの説明を、操作履歴に「通信の詳細」（BL-302）を加えた
- 所見の「スマホ主画面に施錠・解錠の直接操作が無い」を解消済みの内容へ書き換え、ヘッダの対象コミットと更新日を改めた
- ヘッドレスのEdgeで描画し、カード・追加した図・遷移図の見え方を確認した

## 2026-11-21（ドキュメント点検: 0.17.0の変更への追随）

BL-301〜BL-304（選ぶ画面のダイアログ幅・操作履歴の通信の詳細・カードのメニュー化・解錠中のタップの統一）の後に、
リポジトリ内のドキュメントを点検した（Skill `docs-consistency-review`）。相対リンクの切れ・陳腐化する時点情報は無かった。

- `README.md`: 「主な機能」のタイルの説明を0.17.0の動き（タップで選ぶ画面）へ直し、載っていなかった接続確認（0.16.0）・
  操作パネル・カードの「鍵を操作」「Bluetooth」・送信後の状態確認（0.17.0）・操作履歴を加えた。冒頭の「ワンタップで施錠・解錠」を外した
- `docs/USER_GUIDE.md`: 「このアプリでできること」のタイルの説明を版の注記つきで直し、操作パネルを加えた
- `.claude/skills/store-screenshot-capture`・`realmachine-verification`: ストア画像を「エミュレータで撮るのが既定」としていた記述を、
  撮影モードを使った実機での撮影（2026-11-21のユーザー指示）へ直した（エミュレータの節は代替として残す）。
  `store-screenshot-masking`: 今回のホーム画面の配置で使った`--keep`の値と、撮影前にページを確かめる注意を加えた
- `docs/records/managed/BACKLOG.md`: 公開向けの文書（`docs/store/STORE_LISTING.md`・`docs/CLOSED_TEST.md`・`site/`）に残る
  0.16.0までの動き（ワンタップの施錠・解錠の確認画面）の記述を、0.17.0の配信に合わせて直す箇所としてBL-299へ行番号つきで追記した
  （外部へ公開する掲載文のため、本文はユーザーの判断まで変えない）。`docs/design/UI_DESIGN.html`（2026-11-09時点の再現）の
  追随を BL-305 として起票した（図と文言をセットで直す必要があるため、点検では直さない）

## 2026-11-21（ストア掲載画像を施錠・解錠を選ぶ画面に合わせて撮り直し）

施錠・解錠を選ぶ画面（BL-295）と主画面のカードのボタンで表示が変わったため、Google Playの掲載画像を
Pixel 8 Pro / Pixel Watch 2実機（デバッグ版の撮影モード）で撮り直しました（BL-296。BACKLOGから削除）。

- `docs/store/images/screenshots/`: `phone_1`〜`phone_4`、`wear_2` / `wear_4` / `wear_5` を撮り直し、
  操作専用タイルの `wear_10_control_panel.png` を追加。スマートフォン用はステータスバーとドックをモザイクにし、
  壁紙はぼかした（Skill `store-screenshot-masking`）
- `docs/store/images/screenshots_captioned/`: `scripts/caption-screenshots.py` の説明文のうち `phone_1`
  （「ホーム画面から 施錠・解錠」）・`phone_2`（「施錠か解錠かを 選んでから実行」）・`phone_4`
  （「セサミごとの状態を確認して アプリから施錠・解錠」）を画面に合わせて直し、作り直した。
  Wear OS用は2026-11-19の決定どおり説明文を入れない（2026-11-21にユーザーが再確認）
- `mobile/src/main/res/drawable-nodpi/widget_preview*.png`: `phone_1` の差し替えに合わせて作り直した
- `docs/store/README.md` / `docs/store/STORE_LISTING.md`: 画像の説明を実際の画像に合わせ、旧称「解錠確認」を
  選ぶ画面の呼び方へ直した。Wear OS用は9枚になったため、上限（8枚）に合わせて `wear_9_radar_all` をPlay Consoleへ
  投入しないことにした（接続確認は `wear_7` / `wear_8` で伝わるため。既定として選んだもので、変える場合はユーザーが判断する）
- 撮影中に見つけた選ぶ画面の「キャンセル」の折り返しは、BL-301として別のコミットで直した

## 2026-11-21（Sesame上流の定期調査をスキルとサブエージェントとして追加）

Sesame公式の変更履歴・API_document・Android SDKの変更確認は今後も定期的に行うため、手順を残しました。
実行はユーザーの指示で行い、GitHub Actions やスケジュール実行は使いません。

- `.claude/skills/sesame-upstream-check/SKILL.md`: 確認先と本アプリとの照合点、差分だけを調べる手順、判定の型、
  外部取得物の扱い、コスト管理（初回調査は約14.7万トークン・ツール43回）。`baseline.md` に前回確認の基準点を持つ
  （API_document master `5fd2ac4c1`、SDK `add8303f5`、ChangeLog 2026-11-14 の項目まで確認済み。
  SDK は初回調査が `2e7d27d7c` までだったため、以降37コミットを追加調査して `add8303f5` まで進めた。下記）
- `.claude/agents/sesame-upstream-researcher.md`: 調査と判定だけを行う sonnet の担当。外部の信頼できない入力を読むため
  リポジトリへの書き込み権限（Edit・Write）を持たず、起票は呼び出し元が行う
- `guardrail-sync-local`: 両者を「配布元を採らない」へ追加し、配布元との同期で消えないようにした
- 本件は BACKLOG へ BL-292 として起票し、同じコミットで完了として削除した

SDK の追加調査（`2e7d27d7c`（2026-09-30）から `add8303f5725e07713a8df8d38f098c87c98b3f8`（2026-11-20）までの
37コミット・119ファイル）の結果は、影響なし（起票なし、人手検証なし）です。差分を読んだのは `sesameSdk/src` の5ファイルと
`sesameApp` の ble 配下5ファイルで、他は一覧のみ（WebView の biz アセット削除、QRライブラリ削除、UI・Gradle・README・
リソース）です。

- `CHBleManager` は `lastAdvertisedAt` / `scannedDevice` の API 追加のみで、アドバタイズの解釈と item code は不変
- `CHSesame2Device` は Sesame 2 の履歴の連続読み出し（本アプリは履歴を読まない）
- `CHSesameOS3LockBase` / `CHSesameBiometricDeviceImpl` / `CHHub3Device` は、登録時のサーバー登録失敗で ReadyToRegister へ
  戻す変更（本アプリは登録フローを持たない）
- `CHProductModel` は変更なし（機種一覧は不変）。Wear 関連の変更なし
- デモアプリ側（os2HistoryTag、batteryPercentage の JSON 化、HubSettings、Credential チャネル、NFC、WebView 化）は
  公式アプリ内部の変更
- 未確認: デモアプリの CredentialSession / CredentialChannel の中身と BleController 等は、キーワードの grep で該当行のみ読んだ

## 2026-11-21（Web API固定で実機が動かない件の調査と診断ログ）

ユーザーの依頼（追加タスク）により、Web APIを使う設定で「表示は施錠/解錠に切り替わるのに実際のSesameが動かない」
ケースが生まれる要素をコードレビューで調べました。Web APIの施錠/解錠はHTTP 2xxだけで成功扱いで、その後の状態照合は無い
（BL-142で自動状態取得を廃止）ため、クラウドが受理しただけで2xxが返る場合（Hub 3のオフライン・BLE不達・モーター失敗）や、
表示が古いまま逆の命令を送って既にその状態だった場合に起きうると推定しました（確度は BL-294 の根拠に記載）。

- 成否判定を変えない診断ログを追加（2xxのステータスコードと応答本文の長さだけを `Log.w` へ出す。
  本文は最大64KiBまで読み捨てて数えるため、成功の返却が上限までの読み取りぶんわずかに遅れうる。DESIGN.md「Sesame API」節）
- BL-293（未着手）: Web API送信後の状態照合を設定で切り替えられるようにする。ユーザー決定で、既定はOFF
  （BL-142の自動状態取得の廃止を維持し、ONにした利用者だけが命令ごとのAPI消費+1を受け入れる）
- BL-295（未着手）: 表示状態の逆ではなく、利用者が施錠・解錠を指定して実行できるようにする（ユーザーの要望）
- BL-294（人手検証）: 実機での切り分け手順

BL-293・BL-295の実装はこのコミットでは行っていません（後続のイテレーション）。

## 2026-11-21（Sesame公式の変更履歴とGitHubの調査を起票）

Sesame公式の変更履歴（<https://jp.candyhouse.co/pages/changelog>）の2026年10月・11月分と、それを受けて
CANDY-HOUSE/API_document（`docs/ja` 配下）・CANDY-HOUSE/SesameSDK_Android_with_DemoApp の2026-09以降の変更を確認し、
本アプリへの影響を判定し、2件の対応を挙げました。BL-290 は同じブランチで実施済みです（出典の更新のみで、コードの変更は
ありません）。BL-291 は判断が必要なため「要確認」として `docs/records/managed/BACKLOG.md` へ起票しました（実装はまだありません）。

- BL-290: Web APIの仕様の出典を参考実装pysesame3から公式ドキュメント（`docs/ja/SesameOS3/webapi.md`）へ更新する。
  エンドポイント・ヘッダ・コマンド番号・本文・署名は本アプリの実装と一致しており、動作の変更は不要
- BL-291（要確認）: 公式Androidアプリが3.0.266(939)からサーバー算出の電池残量（%）を使うようになったため、
  Web API応答の `batteryPercentage` を表示に使うか。既定は現状維持（電圧からの換算をBLE/Webで共通に使う）

影響なしと判断した主な項目は次のとおりです。

- 公式アプリのReact/WebView化と、AWS IoTからbiz.candyhouse.coのWebSocketへの移行（Android 2026-10-22・iOS 2026-11-14）は
  公式アプリ内部の変更で、本アプリが使う `app.candyhouse.co/api/sesame2` の仕様は変わっていない
- API_documentで「廃止済み」となった `restful.md` は公式アプリ内部のAPI（`/device/v1/...`）の文書で、本アプリは使っていない。
  新設のWebSocket API・Webhook・MCPは、Cognitoのログインや受信サーバーを要するため本アプリの構成では使わない
- Sesame 5 / Hub3 のSesameOS更新（2026-10-14・10-19・11-03）は履歴の文字化けやDFU中断時の再登録などの修正で、
  BLEの手順に変更は無い。SDKのBLE関連（item code・機種の一覧・アドバタイズの解釈・暗号）も2026-09以降で値の変更は無く、
  施錠/解錠応答の結果コードを見るようになったSDKの修正（2026-09-30）は、本アプリでは実装済み
- 一次情報はGitHubのコミット（API_document `fa50a22ac` ほか、SDK `2e7d27d7c`・`40c4780cc`・`249cda038`・`834a7802f`）で確認した

続き（同日）: BL-291 はユーザーが「いまのままでOK」と決め、(a)現状維持で確定しました。電池残量はBLE/Web APIとも
電圧からの換算を使い、応答の `batteryPercentage` は使いません。BL-291 は BACKLOG から削除し、決定を DESIGN.md
「セサミ本体の状態」へ残しました（コードの変更はありません）。

## 2026-11-21（説明文入りの掲載画像を公開）

説明文を入れたスマートフォン用の掲載画像8枚（`docs/store/images/screenshots_captioned/`）を、ユーザーが
Play Consoleのスマートフォン用の枠へ差し替え、公開されたことを確認したため、BL-288（人手検証）を削除しました。

## 2026-11-19（Wear OS用の掲載画像には説明文を入れないと決定）

ユーザーの決定（「Wear OS用は入れないで進めて」）により、Wear OS用の掲載画像（`wear_*`）には説明文を入れず、
アプリの画面をそのまま掲載する方針としました。BL-289 を削除し、`docs/store/README.md` へ方針と理由を追記しました。
決定の範囲はWear OS用画像へ説明文を入れないことだけです。

## 2026-11-19（スマートフォン用の掲載画像へ説明文を追加）

`scripts/caption-screenshots.py` と、説明文を入れたスマートフォン用8枚（`docs/store/images/screenshots_captioned/`）を
追加しました（BL-286）。Play Consoleのスマートフォン用の枠へ投入するのはこちらで、元画像（`screenshots/`）は
紹介ページ（`site/`）とウィジェットのプレビュー画像の元として残します。`docs/store/README.md`・`STORE_LISTING.md`・
Skill `store-screenshot-capture` / `store-screenshot-masking` へ、投入先の区別と作り直しの手順を追記しました（BL-287）。
Wear OS用は加工していません。

## 2026-11-19（掲載画像への説明文の追加を起票）

Google Playのスマートフォン用掲載画像へ、機能を説明する短い文を入れる作業を自律ループで進めるため、
`docs/records/managed/BACKLOG.md` へ BL-286〜BL-289 を起票しました（実装・画像の変更はまだありません）。

- BL-286: 説明文を入れた版を作るスクリプトの追加と8枚の生成（元画像は上書きせず別ディレクトリへ出力）
- BL-287: `docs/store/` と撮影・加工のスキルの追随
- BL-288（人手検証）: 目視確認とPlay Consoleでの差し替え
- BL-289（要確認）: Wear OS用にも入れるか。Wear OS用の掲載画像はアプリの画面だけを求められている可能性が
  高いため、既定では対象外としています

## 2026-11-15（Dependabot の実効性の記録）

GitHubのCode securityでDependabotの脆弱性アラートとセキュリティ更新が有効になっていること（BL-085で
設定済み）を確認しました。一方、依存関係グラフ（SBOM）にはリポジトリ自身の1件しか載っておらず、
Gradleの依存（`build.gradle.kts` / `libs.versions.toml`）を読めていないため、Dependabotは実質的に
働いていません（アラート0件・Dependabot由来のPR0件）。

- 設定は有効のまま維持し、記録だけを更新しました（ユーザー判断）。
- `CLAUDE.md` 品質ゲート表の「脆弱性チェック」行へ、上記の実態と、アラート0件を「脆弱性なし」と
  読まないこと、dependency submission のワークフロー追加はCI/CD定義の変更として人が判断することを追記しました。
- 品質ゲートのコマンド・合否基準は変えていません。

## 2026-11-14（ガードレール配布元 v0.30.0 の追従）

配布元 `copilot-rules` v0.30.0 の配布バンドルを取り込みました（Skill `guardrail-rules-sync` /
`guardrail-sync-local`）。任意の資産は、採否をユーザーが判断しました（2026-11-14）。

- **そのままコピー**: `rules/guardrails-unified.v1.md`（セクション12.7「サブエージェントへの委任」の追加）、
  `CONTRIBUTING.md`、`docs/guidelines/ADOPTION.md`、Skill `pr-create` / `docs-consistency-review`、
  `scripts/validate-records.py`（`区分` の許容値・`id` の重複・EXECUTE.md の必須キーと型の検査、UTF-8 出力）。
  更新後の検証で既存の記録（BACKLOG 2件・EXECUTE 183件）に違反はありませんでした。
- **秘密情報スキャンの導入**: `scripts/scan-secrets.py` を配置し、`CLAUDE.md` の品質ゲート表へ配布元どおりの行を
  追加しました。`README.md` のコマンド例と `.github/PULL_REQUEST_TEMPLATE.md` のチェックリストにも追加しています。
  既存コードの全履歴へ試しに実行すると、ヘッダ名の定数やテストのダミー値で23件の誤検出がありました。差分の追加行だけが
  検査対象のため既存コードは影響しませんが、同様の行を足すと不合格になります。除外指定は足さず、値を定数・外部から読む
  形へ書き換えて通す方針を `CLAUDE.md` に明記しました。
- **品質ゲートの段階**: 品質ゲート表へ「段階」列を追加しました（`毎回` = Markdown・記録ファイル・秘密情報スキャン、
  `コード` = Gradle の5ゲート）。自律ループの各イテレーションは該当する段階だけを実行し、ループの最後とPR作成前は
  全ゲートを実行します。対話実行での変更の種類ごとの適用範囲は従来どおりです。
- **記録ファイル検証フック**: `.claude/hooks/validate-records-after-edit.py` を配置し、`.claude/settings.json` の
  `hooks.PostToolUse` へ登録しました。配布元はフックが実行するスクリプトを確認なしで書き換えられないよう
  `Edit(scripts/**)` の許可を外していますが、本リポジトリはユーザー判断で許可を残しています。`CLAUDE.md`
  「記録ファイルの権限設定」に、フックの説明と、実際の許可範囲（記録ファイル以外の許可を含む）を書きました。
- **サブエージェントへの委任**: `.claude/agents/` の4定義（`backlog-planner` / `backlog-implementer` /
  `diff-reviewer` / `quality-gate-runner`）と Skill `loop-orchestration` を配置し、Skill `autonomous-loop` へ配布元の
  変更（分担の節、段階、秘密情報スキャン、`進行中` 更新の省略条件）を本リポジトリ固有の記述を残してマージしました。
  `CLAUDE.md`「自律ループ実行モード」の統制要件の行に 12.7 への言及を足しました。
- **取り込まないもの**: `templates/project-profile-SKILL-template.md`（プロファイルは `guardrail-sync-local` と
  各固有スキルが既にある）、`templates/CONTRIBUTING.local-template.md`、Skill `dependabot-alert-triage`。
  `.github/copilot-instructions.md`・`docs/records/spec/FORMAT.md`・`.markdownlint-cli2.yaml`・`.vscode/`・
  `.github/CODEOWNERS` は配布元の変更が無く、本リポジトリ版を維持しました。
- `docs/records/managed/DESIGN.md` の前提環境に残っていた旧区分「段階B」への参照を、品質ゲート定義への参照へ改めました。
- 規範の追加は配布元由来の guardrails 12.7 と秘密情報スキャンのゲートだけで、本リポジトリ独自の規範の追加・削除は
  ありません。常時読み込みの合計は 49,330 → 56,327 bytes（ルールファイル 41,166 → 45,130、skill description
  8,164 → 9,226、サブエージェントの description 0 → 1,971）。増加はすべて採用した資産の分です。

## 2026-11-08（0.16.0の配信完了、BL-284 / BL-285）

0.16.0 が Google Play の両トラック（電話・タブレット系 / Wear OS 専用）で公開されたため、タグ `v0.16.0`
（`e1771d5`）と GitHub Release（プレリリース）を作成し、BACKLOG.md の BL-284 / BL-285 を削除しました。
紹介ページ（`site/`）の gh-pages 反映は `site/README.md` の手順でユーザーが行います。

## 2026-11-08（Wear OS用の掲載画像を8枚へ絞る、BL-284）

接続確認の画像の追加でWear OS用が9枚になり、Google Playの上限（各8枚）を超えていたため、表示の差が小さい
`wear_3_tile_unlocked`（タイル・全解錠中）を外しました。`docs/store/README.md`・`STORE_LISTING.md`・
BACKLOG.mdのBL-284（Play Consoleで `wear_3` を入れずに `wear_7`〜`wear_9` を追加する）を更新しています。
紹介ページ（`site/`）の同名画像は、枚数の上限が無いため残しています。

## 2026-11-08（0.16.0のリリース準備、BL-284 / BL-285）

接続確認（BL-271〜BL-283）と設定画面の再編を含む 0.16.0 を Google Play のクローズドテストへ配信するための
準備を行いました（自律ループ実行モード）。

- **[docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md)** の「未リリース」を 0.16.0（2026-11-08）へ確定しました
  （「ストア掲載用の要約」は記載済み）。**`scripts/version.properties`** を `versionCode 15` / `wear 1013` /
  `versionName 0.16.0` へ更新し、署名付きAAB×2をビルドしました（`scripts/release-build.bat -VersionName 0.16.0`。
  両AABの署名SHA256は一致）。
- **紹介ページ**（`site/app.json` / `site/index.html`）の版表記を 0.16.0 へ、**`docs/USER_GUIDE.md`** の
  「次のバージョン以降」を「0.16.0以降」へ更新しました。
- **掲載用スクリーンショット3点**（`phone_4_device_list` / `phone_5_menu` / `phone_7_help`）を、Pixel 8 Pro実機の
  撮影モード（見本の3台）で撮り直しました。紹介ページの同名画像と、`docs/store/README.md`・`STORE_LISTING.md`・
  `site/index.html` の説明も追随させました（BL-284。Play Consoleの差し替えは残件）。
- **接続確認（レーダー）の掲載画像を追加**しました（BL-284）。スマートフォン用は `phone_6_radar` / `phone_7_radar_all`
  （Play Consoleの上限8枚のため旧 `phone_6_device_edit` / `phone_7_help` と入れ替え）、Wear OS用は `wear_7_radar` /
  `wear_8_radar_connected` / `wear_9_radar_all` です（いずれも実機の撮影モード）。
- **BACKLOG.md** へ 0.16.0 の配信・タグ・GitHub Release を BL-285（ユーザー担当）として起票し、BL-284 を
  Play Consoleの差し替えだけに絞りました。

## 2026-11-09（UIデザイン設計書を現行のUIへ追従）

`docs/design/UI_DESIGN.html` を、2026-10-20版（対象コミット acdb02b）から現行のUIへ更新しました（ユーザー指示。
アプリのコード変更は別コミット）。元の生成スクリプトはリポジトリ外で失われているため、HTMLを直接編集しています。

- 設定を歯車から開く設定画面へ再編した構成（一覧・通知・ヘルプ・操作履歴のページ、ダイアログとの使い分け）に差し替え
- 主画面の変更（右上のBluetoothアイコン、一覧末尾の「全デバイスの接続確認」、カードの「接続確認」、空状態の追加ボタン削除）を反映
- 接続確認（レーダー）の章を追加（スマートフォン3.7、ウォッチ6.4。画面イメージは実機のスクリーンショットではないと明記）
- 遷移図・面の一覧・版差分・所見を更新（ヘルプとタイルの食い違いは解消済みとして書き換え）
- 対象コミットと更新日をヘッダへ反映し、更新手順に「今回は直接編集した」旨を追記
- 旧UIのままの掲載スクリーンショットの撮り直しはBL-284（人手検証）で管理する
- レーダーの画面イメージ（サイト・設計書）から、止まった1コマの掃引線を外した（実機のアニメーションは仕様どおり残す）

## 2026-11-07（自律ループ実行モードの「継続」の扱いを追記）

`CLAUDE.md` の「自律ループ実行モード」へ「継続の扱い」を追加し、git操作の差分表（先頭の表）にも反映しました
（ユーザー指示）。規範（禁止操作・停止条件・品質ゲート）の変更はありません。

- ループで始めた作業の**同一セッション内の追加依頼**（実機検証結果の反映・補正・関連する追加対応・BACKLOGの
  起票など）は、ループの継続とみなし、作業ブランチへの `git add` / `git commit` を実行してよい
- **新しいセッションでは継続とみなさない**（改めて開始の指示が要る）
- `git push` とPRの作成・更新・マージは、継続中でも行わない
- 背景: 従来は「ループ終了と同時に通常の対話モードへ戻る」ため、終了報告の後の実機検証結果の反映などで
  コミットのたびに確認が要り、作業が分断されていた
- `rules/guardrails-unified.v1.md`（配布元のガードレール）は変更していない。本節は本リポジトリ固有の運用の追記

## 2026-10-24（ガードレール配布元 v0.29.0 の取り込み）

配布元 `copilot-rules` の v0.29.0（`dist/copilot-rules-v0.29.0`）を取り込みました（前回は v0.28.0）。
規範（禁止事項・git操作の範囲・品質ゲート・記録の更新）の追加・削除はありません。

- **そのまま取り込み**: `CONTRIBUTING.md`（Copilot にも効かせる固有規約は `.github/copilot-instructions.md` へ
  追記する旨を追加）、`docs/guidelines/ADOPTION.md`（`.github/copilot-instructions.md` の取り込み区分を
  「マージ」へ変更、`CONTRIBUTING.local.md` の作成と `*.local.md` 除外の回避策を追記）。
  `rules/` 2ファイル・`RULE.md`・`FORMAT.md` の本文・配布スキルなどその他の共通ファイルは差分なし
- **マージして取り込み**:
  - `.markdownlint-cli2.yaml`: `gitignore: true` を追加。`docs/**/*.local.md` の除外は `.gitignore` の
    `*.local.md` で同じ効果になるため削除した（`MD024: siblings_only` と `build` / `node_modules` の除外は維持）。
    `Linting: 40 files` が git 管理下の `.md` 件数と一致することを確認
  - `.github/copilot-instructions.md`: 規定ブランチの行へ `CONTRIBUTING.local.md` の参照を追加
- **固有の追記の配置は現状維持**（ユーザー判断）: v0.29.0 の `ADOPTION.md` は `.github/copilot-instructions.md` への
  固有の追記を「参照するドキュメント」表の行と「本リポジトリ固有の補足」小節に限るとしたが、冒頭のアプリ概要と
  「記録対象」の3項目（`CHANGELOG.md` / `docs/RELEASE_NOTES.md` / 利用者向けドキュメント）は現在の位置のまま残した。
  取り込みのたびに手作業でマージする（Skill `guardrail-sync-local` に記録）
- **採らなかったもの**: Skill `dependabot-alert-triage`（ユーザー判断。脆弱性チェックが未導入で Dependabot の
  運用も無いため）、`templates/CONTRIBUTING.local-template.md`（作成済みのため不要）、`.claude/settings.json`・
  `.github/CODEOWNERS`・`PULL_REQUEST_TEMPLATE.md`・`.vscode/`（本リポジトリ版を維持）
- 常時読み込み（`CLAUDE.md` + 共通規約 + guardrails）: 40,389 → 40,460 bytes（+71。規定ブランチの行の参照追加分）

## 2026-10-22（ウォッチ側の導入導線の改善、Issue #90 / BL-266）

Issue #90 の報告者が、スマートフォンへのインストール時にGoogle Playの画面へウォッチへ入れられる旨の
表示が無かったため、ウォッチ側のインストールをしていなかったことが原因と判明し（報告者が解決を報告）、
「スマートフォンに入れただけではウォッチに入らない」ことを各所で案内するよう改めました
（自律ループ実行モード）。

- **`docs/store/STORE_LISTING.md`**: 詳細な説明の冒頭へ「ウォッチにも別途インストール」の案内を追加
  （実測3206文字）。Play Consoleへの転記はユーザーが行う。
- **`docs/INSTALL.md` / `README.md`**: 「ペアリング済みのウォッチへ自動でプッシュインストールされる」を
  確実な動作として扱う記述を改め、ウォッチ側への手動インストールを手順に加えた。
- **`docs/CLOSED_TEST.md` / `docs/USER_GUIDE.md` / `docs/SUPPORT.md` / `site/index.html`**:
  同旨の案内と、タイル追加の一覧に出ないときの切り分け（トラブルシュート表）を追加した。
- アプリのコードは変更していないため `EXECUTE.md` と `RELEASE_NOTES.md` は更新していません。
  BL-266 の原因は (1) に確定したため、残る作業（Play Console掲載文の転記）をBACKLOGに記録しました。

## 2026-10-23（ストア掲載文の反映完了、BL-270 / BL-266）

- **BL-270（完了）**: `docs/store/STORE_LISTING.md` の詳細な説明（冒頭の「ウォッチにも別途インストール」の案内）を
  Play Consoleのメインのストア掲載情報へ転記し、審査を通過して公開されました（ユーザーの作業）。
  BACKLOG.mdから削除しています。
- **BL-266（完了）**: Issue #90 の原因はウォッチ側の未インストールと確定し、ユーザーが報告者へ返信しました。
  完了条件（原因の特定と必要な対処）を満たしたためBACKLOG.mdから削除しています。

## 2026-10-21（0.15.1の配信完了とv0.15.1の公開、BL-269）

- **BL-269（完了）**: 0.15.1（mobile の `versionCode 14` / wear の `versionCode 1012`）が、Google Playの
  クローズドテストの両トラックで公開中になりました。リリース準備のマージコミット（`077668d`）へ
  注釈付きタグ `v0.15.1` を作成し、[GitHub Release](https://github.com/filderschoice/sesami-wear/releases/tag/v0.15.1)
  を公開しました（`docs/RELEASE_NOTES.md` の0.15.1から、Play用の要約を除いて転記。0.xのため
  pre-releaseとしています）。
- 紹介ページ（`site/`）の版表記の更新（下記）と同じ作業ブランチで記録しています。マージ後に
  `gh-pages` へ反映します。
- ユーザーの作業が終わったため、BACKLOG.mdから削除しています。

## 2026-10-21（紹介ページの版表記を0.15.1へ更新）

0.15.1の公開申請中に行ったドキュメントの最新化点検（自律ループ実行モード）の結果です。

- **`site/app.json`** の `version` と **`site/index.html`** の版表示を 0.15.0 から 0.15.1 へ更新しました
  （過去のリリースと同じく、版の更新をリリース準備に合わせて行う運用に揃えるため）。
  GitHub Pages への反映（`site/README.md` の `git subtree split` 手順）は、両トラックでの公開後にユーザーが
  実行します。
- 点検の結果、`USER_GUIDE.md`（0.15.1の挙動まで反映済み）・`DESIGN.md`・`STORE_LISTING.md`・`SUPPORT.md`・
  `README.md` は更新不要でした。

## 2026-10-20（0.15.1のリリース準備）

デモ割り当てのタイル・コンプリケーションを登録後に未設定へ戻す修正（BL-266 / BL-267）を含む 0.15.1 を
Google Play のクローズドテストへ配信するための準備を行いました。

- **[docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md)** の 0.15.1 を「未リリース」から「2026-10-20」へ確定し、
  「ストア掲載用の要約」を追加しました。
- **`scripts/version.properties`** を `versionCode 14` / `wear 1012` / `versionName 0.15.1` へ更新し、
  署名付きAAB×2をビルドしました（`scripts/release-build.bat -VersionName 0.15.1`）。
- **[docs/records/managed/BACKLOG.md](docs/records/managed/BACKLOG.md)** へ、0.15.1 の配信とタグ・
  GitHub Releaseの作成を BL-269 として起票しました（Play Consoleの操作のためユーザー担当）。

## 2026-10-18（0.15.0の配信完了とv0.15.0の公開、BL-265）

- **BL-265（完了）**: 0.15.0（mobile の `versionCode 13` / wear の `versionCode 1011`）が、Google Playの
  クローズドテストの両トラックで公開中になりました。リリース準備のマージコミット（`352fd95`）へ
  注釈付きタグ `v0.15.0` を作成し、[GitHub Release](https://github.com/filderschoice/sesami-wear/releases/tag/v0.15.0)
  を公開しました（`docs/RELEASE_NOTES.md` の0.15.0から、Play用の要約を除いて転記。0.xのため
  pre-releaseとしています）。紹介ページ（`site/`）も `gh-pages` へ反映済みです。
- ユーザーの作業が終わったため、BACKLOG.mdから削除しています。

## 2026-10-18（0.15.0のリリース準備）

ウォッチの一覧からの操作、コンプリケーションの型追加、電池低下の警告表示、ウィジェットの改善
（BL-254〜BL-263）を中心とした 0.15.0 を Google Play のクローズドテストへ配信するための準備を行いました。

- **[docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md)** の 0.15.0 を「未リリース」から「2026-10-18」へ確定しました
  （「ストア掲載用の要約」は記載済み）。
- **`scripts/version.properties`** を `versionCode 13` / `wear 1011` / `versionName 0.15.0` へ更新し、
  署名付きAAB×2をビルドしました（`scripts/release-build.bat -VersionName 0.15.0`。両AABのSHA256一致を確認）。
- **[docs/records/managed/BACKLOG.md](docs/records/managed/BACKLOG.md)** へ、0.15.0 の配信とタグ・
  GitHub Releaseの作成を BL-265 として起票しました（Play Consoleの操作のためユーザー担当）。

## 2026-10-18（0.15.0の掲載文・紹介ページの更新、BL-259）

- 0.15.0の実機検証（BL-258 / BL-264）の完了を受け、`docs/store/STORE_LISTING.md` の主な機能と文字数の実測値
  （詳細な説明2989字、新機能欄314字）、`site/index.html` の機能カード、`site/app.json` の版（0.15.0）を更新しました。
- 掲載画像は撮り直していません（既存の画像と矛盾しないため）。Play Consoleの文言の転記・サイトの公開は
  0.15.0の両トラック公開時に行います。

## 2026-10-17（ウィジェットの改善の起票と不採用案の記録、BL-260〜BL-264）

- 自律ループ実行モード（作業ブランチ `feature/loop-20261017-widget-value`）でホーム画面ウィジェットの改善候補を
  検討し、ユーザーが選んだ「アプリからの配置」「ライト/ダーク追随」と、確認不要と判断した「読み上げ文言」
  「選択画面の選択中表示」を [docs/records/managed/BACKLOG.md](docs/records/managed/BACKLOG.md) へ起票しました
  （実装の記録は EXECUTE.md）。実機での確認は BL-264（人手検証）です。
- 不採用とした「複数台の一覧ウィジェット」「解錠確認の省略」は、判断と理由を
  [docs/records/managed/DESIGN.md](docs/records/managed/DESIGN.md) のホーム画面ウィジェットの節へ記録しました。
- 0.15.0（未リリース）の「このリリースの新機能」欄の要約へ、ウィジェットの3項目を追記しました。

## 2026-10-17（0.15.0の掲載文・紹介ページ更新の起票、BL-259）

- BL-254〜BL-257の実装を受け、Google Play掲載文と `site/` への反映を BL-259 として
  [docs/records/managed/BACKLOG.md](docs/records/managed/BACKLOG.md) へ起票しました。どちらもリリース時に更新する
  運用のため、実機での人手検証（BL-258）の後に行います。

## 2026-10-17（ウィジェット・ウォッチの追加機能の起票、BL-254〜BL-257）

- 自律ループ実行モード（作業ブランチ `feature/loop-20261017-uiux-features`）の第1イテレーションとして、
  ユーザーが追加機能候補から選んだ4件を [docs/records/managed/BACKLOG.md](docs/records/managed/BACKLOG.md) へ
  起票しました（ウォッチの状態一覧からの操作 BL-254、一覧の「更新」「全施錠」BL-255、
  コンプリケーションの型追加 BL-256、電池低下の強調表示 BL-257）。

## 2026-10-17（site/ の画像と操作イメージの拡充）

- `site/` に「操作の流れ」セクション（ウォッチの操作を CSS だけで繰り返し見せるアニメーションと、ウィジェットの
  3 コマ）を追加し、「画面」セクションをウォッチ 6 点・スマートフォン 5 点へ広げました（掲載用スクリーンショットから
  `site/assets/` へ縮小コピー）。JavaScript・外部読み込みは使っていません。`site/README.md` の構成表を追随させています。
- 公開（`gh-pages` への反映）は、mainへのマージ後にユーザーが行います。

## 2026-10-17（0.14.3の配信完了とv0.14.3の公開、BL-253）

- **BL-253（完了）**: 0.14.3（mobile の `versionCode 12` / wear の `versionCode 1010`）が、Google Playの
  クローズドテストの両トラックで公開中になりました。リリース準備のマージコミット（`300967a`）へ
  注釈付きタグ `v0.14.3` を作成し、[GitHub Release](https://github.com/filderschoice/sesami-wear/releases/tag/v0.14.3)
  を公開しました（`docs/RELEASE_NOTES.md` の0.14.3から、Play用の要約を除いて転記。0.xのため
  pre-releaseとしています）。
- ユーザーの作業が終わったため、BACKLOG.mdから削除しています。BL-242（実機での人手検証）は
  未完了のまま残しています。

## 2026-10-17（0.14.3のリリース準備）

ウィジェットの取得時刻の日時表示、通知、クイック設定パネルのタイル、アプリアイコンの長押しメニュー、
ダイヤル操作（BL-236〜BL-252）を中心とした 0.14.3 を Google Play のクローズドテストへ配信するための
準備を行いました。

- **[docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md)** の 0.14.3 を「未リリース」から「2026-10-17」へ確定しました
  （「ストア掲載用の要約」は記載済み）。
- **`scripts/version.properties`** を `versionCode 12` / `wear 1010` / `versionName 0.14.3` へ更新し、
  署名付きAAB×2をビルドしました（`scripts/release-build.bat -VersionName 0.14.3`）。
- **[docs/records/managed/BACKLOG.md](docs/records/managed/BACKLOG.md)** へ、0.14.3 の配信とタグ・
  GitHub Releaseの作成を BL-253 として起票しました（Play Consoleの操作のためユーザー担当）。

## 2026-10-17（BL-252 紹介ページを0.14.3の内容へ見直す）

紹介ページ（`site/`）を0.14.3の内容へ更新しました（ユーザー指示）。公開（`gh-pages` への反映）は
`main` へのマージ後にユーザーが行います（BL-242 に記録）。

- `site/index.html`: 版を v0.14.3 へ、機能カードへ「ダイヤル操作」「クイック設定パネル・長押しメニュー」
  「通知」の3枚を追加、「診断ログ」を「操作履歴（診断ログ）」へ、ヒーロー画像の代替テキストを更新
- `site/assets/phone-widget.png`: 撮り直した `phone_1_widget_locked.png`（BL-250）から 450x800 で作り直し
- `site/app.json`: `version` を 0.14.3、`updated` を 2026-10-17 へ
- 「画面」セクションのウォッチ画面は、ウォッチ側の表示が変わっていないため据え置き

## 2026-10-17（BL-251 リリースに向けたドキュメントの最新化）

0.14.3のリリースに向けて、利用者向けドキュメントを実装と突き合わせて更新しました（ユーザー指示）。

- `README.md`: 最終取得時刻の説明へ、ホーム画面ウィジェットだけ日時表示（「9/18 12:05」）であることを追記（2か所）
- `docs/USER_GUIDE.md`:「このアプリでできること」へ0.14.3の機能（クイック設定のタイル・長押しメニュー・
  ダイヤル操作・通知）を追記し、「最後に状態を取得した時刻」へウィジェットの日時表示を追記
- `docs/CLOSED_TEST.md`: アプリの紹介へ0.14.3の機能を1文追記
- `CLAUDE.md`「主要な処理フロー」へのクイック設定のタイル・ダイヤル操作の経路の追記は、ルールファイルの編集に
  確認が要るため見送り（各経路の正本は `DESIGN.md`）

## 2026-10-15（BL-244 任意角度の操作を対応不要として閉じる）

ダイヤル操作（BL-243）から任意の角度まで回す機能（BL-244、要確認）を、対応不要として閉じました。
ユーザー指示「公式に公開されている情報で角度操作がない場合は対応不要」に基づきます。

- 確認した一次情報: CANDY HOUSE公式SDK `CANDY-HOUSE/SesameSDK_Android_with_DemoApp`（master）の
  `sesameSdk/src/main/java/co/candyhouse/sesame/ble/os3/sesame5/CHSesame5.kt`。公開されている操作は
  `lock` / `unlock` / `toggle` / `magnet` / `configureLockPosition` / `autolock` / `opSensorControl` で、
  任意角度へ回す操作は無い（`configureLockPosition`は施錠・解錠位置の登録で、回す操作ではない）
- `docs/records/managed/BACKLOG.md` からBL-244を削除し、`DESIGN.md` のダイヤル操作の節へ判断と根拠を記載

## 2026-10-15（0.14.3の追加機能に合わせた機能一覧の更新）

0.14.3で追加した機能（クイック設定パネルのタイル、アプリアイコンの長押しメニュー、電池残量・解錠したままの通知、
ダイヤル操作）を、利用者向けの機能一覧へ追記しました。アプリ本体の変更は `docs/records/managed/EXECUTE.md`
（BL-237〜BL-245）を参照してください。

- `README.md`「主な機能」へ3項目を追記
- `docs/store/STORE_LISTING.md` の詳細な説明へ3項目を追記し、文字数の実測値を更新（詳細な説明2740字、
  0.14.3の「このリリースの新機能」407字）
- Play Consoleへの転記と `site/index.html` の機能紹介の更新は、リリース時の作業としてBL-242へ記録

## 2026-10-13（ガードレール配布元 v0.28.0 の取り込み）

配布元 `copilot-rules` の v0.28.0（`dist/copilot-rules-v0.28.0`）を取り込みました（前回は v0.26.0）。
規範（禁止事項・git操作の範囲・品質ゲート・記録の更新）の追加・削除はありません。

- **そのまま取り込み**: `rules/guardrails-unified.v1.md`（3.4の禁止カテゴリ列挙を1行の要約へ縮め、定義を
  `rules/guardrails-app.v1.md` 3.4 へ移設）、`rules/guardrails-app.v1.md`、`docs/guidelines/RULE.md` /
  `ADOPTION.md`、`scripts/validate-records.py`（BACKLOG の `依存` が存在しない `id` を指していないかの検査を追加）、
  Skill `docs-consistency-review` / `pr-create`
- **マージして取り込み**:
  - `.github/copilot-instructions.md`: 「提示の仕方」節を新設し、完全コード・差分の提示をファイルを編集できない環境に限定。
    優先順位2位へ `guardrails-app.v1.md` を明記。本リポジトリ固有の記述（アプリ概要・資格情報の補足・記録対象）は維持
  - `CLAUDE.md`: 固有差分表の2行（優先順位1位・記録ファイルの編集権限）と、自律ループ実行モード向けの重複文を削除
  - `docs/records/spec/FORMAT.md`: BACKLOG 項目の削除時に `依存` から `id` を外す規定を追加（記述例は本リポジトリ版を維持）
  - `.markdownlint-cli2.yaml`: `build` / `node_modules` 配下の除外を追加（`**/*.local.md` 除外と `MD024` は維持）
  - Skill `autonomous-loop`: 前提段落・「利用量を抑える」節・終了報告の圧縮を反映（人手検証の3類型や
    `docs/RELEASE_NOTES.md` の更新など本リポジトリ固有の記述は維持）
- **`CONTRIBUTING.md` を配布元版へ置換し、固有内容を `CONTRIBUTING.local.md` へ分離**（ユーザー判断）:
  外部コントリビューション方針、レビュー責任者、自律ループ採否、ドキュメント構成の追加分、変更手順の記録先、
  品質ゲートの補足を移した。移動に伴い次を変更
  - `.gitignore` に `!/CONTRIBUTING.local.md` を追加（`*.local.md` の除外から外す）。
    `.markdownlint-cli2.yaml` の除外は `**/*.local.md` から `docs/**/*.local.md` に絞った
  - Issueテンプレート（`config.yml` / `feature_request.yml`）・`README.md`・`docs/SUPPORT.md`・
    `PULL_REQUEST_TEMPLATE.md`・`CLAUDE.md` の参照先を `CONTRIBUTING.local.md` へ変更
  - 旧 `CONTRIBUTING.md` にあった品質ゲートのコードブロックは複製をやめ、`CLAUDE.md` を正本に一本化
  - 注意: GitHub が「Contributing」として表示するのは `CONTRIBUTING.md`（共通規約）になった。外部向けの窓口説明は
    Issueテンプレートの案内リンクから `CONTRIBUTING.local.md` へ誘導する
- **markdownlint の品質ゲートを1コマンドに修正**: `npx markdownlint-cli2 "**/*.md"` 単独で `.claude/` `.github/` も
  走査され `Linting: 41 files`（git 管理下の `.md` 件数）と一致することを確認し、2コマンドに分ける記述
  （`CLAUDE.md`・`README.md`・Skill `guardrail-sync-local`）を廃止。合否基準へ件数照合を追加
- **採らなかったもの**: `.claude/settings.json`（配布バンドルは固有の `Edit(...)` 許可を含まない）、
  `templates/CONTRIBUTING.local-template.md`（導入時に `CONTRIBUTING.local.md` を作るための雛形で、作成済みのため不要）
- 常時読み込み（`CLAUDE.md` + 共通規約 + guardrails）: 40,743 → 40,204 bytes（−539）

## 2026-10-12（ウィジェットのサイズ変更の人手検証の完了、BL-234）

- **BL-234（完了・削除）**: 0.14.2 を使うテスターの環境で、ウィジェットを横1マス×縦1マスまで縮められ、
  1マスでもアイコンと状態文言（「施錠中」）が省略されずに出ること、ウィジェットの一覧に
  「Sesami Wear（小）」のプレビュー画像が出ることを、受け取ったスクリーンショットで確認しました。
  2 × 1の状態文言が省略されなくなった点は、スクリーンショットではなくテスターからの
  「改善された」との報告によります。解消したためBACKLOG.mdから削除し、DESIGN.mdの
  ウィジェットのサイズの記述から「原因は未確認」の注記を外しました。
  テスターの端末・ホームアプリの情報は記録していません。

## 2026-10-12（0.14.2の配信完了とv0.14.2の公開、BL-235）

- **BL-235（完了）**: 0.14.2（mobile の `versionCode 11` / wear の `versionCode 1009`）が、Google Playの
  クローズドテストの両トラックで公開中になりました。リリース準備のマージコミット（`1a3d402`）へ
  注釈付きタグ `v0.14.2` を作成し、[GitHub Release](https://github.com/filderschoice/sesami-wear/releases/tag/v0.14.2)
  を公開しました（`docs/RELEASE_NOTES.md` の0.14.2から、Play用の要約を除いて転記。0.xのため
  pre-releaseとしています）。
- ユーザーの作業が終わったため、BACKLOG.mdから削除しています。BL-234（テスター環境での人手検証）は
  未完了のまま残しています。

## 2026-10-12（0.14.2のリリース準備）

ホーム画面ウィジェットの横1マスまでの縮小と、2 × 1の状態文言の省略の修正（BL-232 / BL-233）を中心とした
0.14.2 を Google Play のクローズドテストへ配信するための準備を行いました。

- **[docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md)** の 0.14.2 を「未リリース」から「2026-10-12」へ確定し、
  「ストア掲載用の要約」を追加しました。
- **`scripts/version.properties`** を `versionCode 11` / `wear 1009` / `versionName 0.14.2` へ更新し、
  署名付きAAB×2をビルドしました（`scripts/release-build.bat -VersionName 0.14.2`）。
- **[docs/records/managed/BACKLOG.md](docs/records/managed/BACKLOG.md)** へ、0.14.2 の配信とタグ・
  GitHub Releaseの作成を BL-235 として起票しました（Play Consoleの操作のためユーザー担当）。
  BL-234（実機での人手検証）は、0.14.2 の配信後にテスターの環境で確認するため未完了のまま残しています。

## 2026-10-12（ウィジェットのサイズ変更の確認結果を受けたタスクの登録、BL-232〜BL-234）

- **BL-225 / BL-227（完了・削除）**: 公開版でのテスターの確認結果から、2 × 1での配置と4 × 2版の
  プレビュー表示はできたものの、横1マスへは縮められず、2 × 1の右側の状態文言が省略されていることが
  分かりました。確認結果が得られたため両項目を閉じ、対処をBL-232（1マスまでの縮小）・
  BL-233（2 × 1の状態文言の省略）、再確認をBL-234（人手検証）として登録しました。
  テスターの端末・ホームアプリの情報は記録していません。

## 2026-10-12（VSCodeの推奨拡張機能からGradle for Javaを除外）

- **`.vscode/extensions.json`** の `unwantedRecommendations` へ Gradle for Java（`vscjava.vscode-gradle`）を
  追加しました。本リポジトリを開くと同拡張がGradleプロジェクトを自動で読み込み、Gradleデーモン
  （`-Xmx2048m`）とgradle-serverのJavaプロセスを起動します。メモリ8GBの開発機ではメモリが逼迫し、
  拡張ホストの起動が完了せず、組み込みGit拡張が動かなくなる事象が起きていました。ビルド・テストは
  `./gradlew` のコマンド実行で行う運用のため、同拡張は使いません。

## 2026-10-12（0.14.1の配信完了とv0.14.1の公開、BL-231）

- **BL-231（完了）**: 0.14.1（mobile の `versionCode 10` / wear の `versionCode 1008`）が、Google Playの
  クローズドテストの両トラックで公開中になりました。リリース準備のマージコミット（`9d3dcfa`）へ
  注釈付きタグ `v0.14.1` を作成し、[GitHub Release](https://github.com/filderschoice/sesami-wear/releases/tag/v0.14.1)
  を公開しました（`docs/RELEASE_NOTES.md` の0.14.1から、Play用の要約を除いて転記。0.xのため
  pre-releaseとしています）。
- ユーザーの作業が終わったため、BACKLOG.mdから削除しています。BL-225 / BL-227（実機での人手検証）は
  未完了のまま残しています。

## 2026-10-11（0.14.1のリリース準備）

ホーム画面ウィジェットの縮小下限の見直しと、ウィジェット一覧のプレビュー画像の追加
（BL-223 / BL-224 / BL-226）を中心とした 0.14.1 を Google Play のクローズドテストへ配信するための準備を行いました。

- **[docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md)** の 0.14.1 を「未リリース」から「2026-10-11」へ確定しました。
- **`scripts/version.properties`** を `versionCode 10` / `wear 1008` / `versionName 0.14.1` へ更新し、
  署名付きAAB×2をビルドしました（`scripts/release-build.bat -VersionName 0.14.1`）。
- **[docs/records/managed/BACKLOG.md](docs/records/managed/BACKLOG.md)** へ、0.14.1 の配信とタグ・
  GitHub Releaseの作成を BL-231 として起票しました（Play Consoleの操作のためユーザー担当）。
  BL-225 / BL-227（実機での人手検証）は未完了のまま残しています。
- **[README.md](README.md)** の「リリースビルド」節へ、空きメモリ不足でR8中にGradleデーモンが落ちて
  ビルドが失敗する場合の対処（`GRADLE_OPTS` で並列実行を止める）を追記しました。

## 2026-10-11（スキルの実行モデルを固定する、BL-228〜BL-230）

依頼ごとに必要な判断の重さに合わせ、スキルのfrontmatterの `model` で実行モデルを固定しました（自律ループ実行モード）。

- **BL-228**: `.claude/skills/pr-create/SKILL.md` の frontmatter に `model: haiku` を追加し、PRの作成・更新を
  軽量モデルで行うようにしました。手順が定型で、判断の材料（差分・`EXECUTE.md` の品質ゲート記録）が
  リポジトリに揃っているためです。指定はスキルを実行したターンの間だけ効き、セッションのモデルは変わりません
  （Claude Code のスキルの `model` フィールドの仕様）。配布元（copilot-rules）からの同期で指定が消えないよう、
  Skill `guardrail-sync-local` で `pr-create` を「そのままコピー」から「固有改変をマージ」へ移しました。
- **BL-229**: 単独で依頼が完結し、判断を一部含む `release-verification-prep`（検証手順書の作成）と
  `store-screenshot-masking`（隠す範囲の判断）へ `model: sonnet` を指定しました。他の作業の途中で読み込まれる
  参照用のスキルへ指定すると、その後の作業ごとモデルが切り替わるため、依頼の入口となるスキルに限っています。
- **BL-230（リポジトリ外の変更）**: ユーザー共通スキル（`~/.claude/skills/`。Git管理外）のうち、
  `backlog-summary`・`commit-changes` へ `model: haiku`、`prune-merged-branches`・`github-release-publish` へ
  `model: sonnet` を指定しました。後者2つはブランチ削除・リリース公開を伴い、判断の誤りの影響が大きいため
  Haikuにしていません。参照用のスキル（`guardrail-records-update`・`adb-device-connection` 等）と、実装・
  設計判断を伴うスキル（`autonomous-loop` 等）には指定していません。

## 2026-10-11（ウィジェットの大きさを変える操作と対処を利用者向けに追記、BL-224）

テスターからホーム画面ウィジェットの大きさを変えられないとの報告を受け、ウィジェット周りを集中レビューしました
（自律ループ実行モード）。縮小下限の見直し（BL-223）はコード修正のため `EXECUTE.md` に記録しています。

- **BL-224（完了）**: `docs/USER_GUIDE.md`「ウィジェットの大きさを変える」へ、枠を出す操作（長押しして指を離す）、
  枠が出ない・縮まない場合の対処（削除して置き直す、「Sesami Wear（小）」を置く）、アプリのキャッシュや
  データを消しても縮められる範囲は変わらないことを追記し、トラブルシューティングの表へ同じ症状の行を加えました。
- 報告環境での確認は BL-225（人手検証）として `BACKLOG.md` に残しています。報告者の端末・ホームアプリの情報は
  記録ファイル・ドキュメントへ残さない方針です。

## 2026-10-03（ポートフォリオの対応機種の表現を見直し、BL-222）

「Bluetoothの直接操作はSesame 5系のみ」「報告の機種はインターネット経由の動作」という書き方が、
テスターもBluetoothで実機確認している可能性を考えると強すぎたため、表現を改めました（自律ループ実行モード）。

- **BL-222（完了）**: `site/index.html` の「対応機器」を、Sesameの機種の行ごとに「インターネット（Wi-Fi）での
  操作」と「Bluetoothでの直接操作」の動作実績を記号（◎実機確認済み／○動作の報告あり／－未確認）で示す
  「検証状況」表へ改めました（`style.css` に `.matrix` を追加）。開発者かテスターかは凡例の区別に留め、
  Hub 3 / Wi-Fiモジュール2は検証状況の表へ混ぜず、CANDY HOUSE公式ページの記載（Hub 3: Sesame 5・6 Pro mini、
  Wi-Fiモジュール2: Sesame 5・3。確認日2026-10-03）にもとづく別の「対応機器」表にしています。
  ヒーロー・meta description・構成図から「Sesame 5」の限定を外し、`docs/USER_GUIDE.md`・`README.md`・
  `DESIGN.md` の同趣旨の記述も追随させました。
  アプリの挙動は変更していないため `RELEASE_NOTES.md` は更新していません。
  `docs/store/STORE_LISTING.md` は変更していません（Play Console反映が要るため、必要ならユーザー判断）。

## 2026-10-03（対応機種の動作報告を公開情報へ反映、BL-221）

クローズドテストのテスターから、Sesame 6 Pro mini + Hub 3、Sesame 3 + Wi-Fiモジュール2でも動作したとの
フィードバックがあったため、公開情報へ反映しました（自律ループ実行モード）。

- **BL-221（完了）**: `docs/USER_GUIDE.md` へ「動作確認の状況」の表を追加し、`README.md`・
  `docs/CLOSED_TEST.md`・`docs/store/STORE_LISTING.md`・`site/index.html`・`DESIGN.md` の対応機器の記述を
  追随させました。開発者が確認したのはSesame 5 + Hub 3のみで、追加の2構成は「テスターの報告」と明記しています。
  Bluetooth直接操作はSesame 5系のみが対象のため、報告の機種はインターネット経由の動作として書いています。
  アプリの挙動は変更していないため、`RELEASE_NOTES.md` は更新していません。
  Google Play Console上のストア掲載文の反映（`STORE_LISTING.md` の転記）はユーザーが行います。

## 2026-09-29（アプリ紹介ポートフォリオの追加とGitHub Pagesでの公開、BL-217〜BL-220）

Romcha（`C:\Dev\repo\play\romcha`）の `site/` をテンプレートとして、Sesami Wear を紹介する静的な
1ページを `site/` に追加しました（自律ループ実行モード）。

- **BL-217（完了）**: `site/index.html`・`style.css`・`app.json`・`README.md`・`assets/` を作成しました。
  構成はテンプレートと同じで、内容は0.14.0の仕様（STORE_LISTING.md・USER_GUIDE.md・DESIGN.md）に
  合わせています。テンプレートからの差分（「画面」セクションの追加など）は `site/README.md` に記載しています。
  画面の画像は、Google Play掲載用に加工済みのスクリーンショットを縮小して使っています。
- **BL-218（完了）**: `README.md`（プロジェクト構成・関連ドキュメント）と `CLAUDE.md`（参照先マップ）へ
  `site/` を追加しました。
- **BL-219（完了）**: ユーザー判断により、`site/` をGitHub Pagesで公開する方針になりました。公開方式は
  `site/` の中身を `gh-pages` ブランチへ切り出す方式（`git subtree push --prefix site origin gh-pages`）です。
  Pagesの公開元フォルダは `/ (root)` か `/docs` しか選べませんが、GitHub Actionsのワークフロー追加は
  自律ループ実行モードで禁止されているCI/CD定義の変更にあたり、本リポジトリはCIを持たない運用でもあるため
  採りませんでした。`site/.nojekyll` の追加、公開URL（<https://filderschoice.github.io/sesami-wear/>）の
  `README.md`・`site/README.md`・`site/app.json`・`index.html`（`og:url` / `canonical`）への反映、公開と更新の
  手順（`site/README.md`「GitHub Pages での公開」、`README.md` のリリース手順）の記載を行いました。
- **BL-220（完了、2026-10-03）**: ユーザーが `gh-pages` をpushして公開し、公開URLでHTML・CSS・`app.json`・画像7点が
  すべてHTTP 200で配信され、ページ内のGitHubリンク6件も到達することをClaude Codeが確認しました。
  公開中のページは対応機種の追記（BL-221）より前の版で、BL-221を含むブランチのマージ後に
  `git subtree push --prefix site origin gh-pages` で再公開すると反映されます。

## 2026-09-26（検証手順書をリリース時に削除する運用）

リリースごとの検証手順書 `docs/verification/VERIFICATION-<バージョン>.local.md` を、そのリリースが
Google Playの両トラックで公開中になった時点で削除することにしました（ユーザー判断）。これまでは
「リリース後に削除してよい」とだけ書いていたため、削除する時点が決まっていませんでした。

- Skill `release-verification-prep` に「4. リリース時の削除」を追加しました。削除の前に、手順書に
  載っているBLの結果が記録済みか（BACKLOG.mdに残っていないか）と、結果欄が空の項目が無いかを確かめます。
  descriptionにも削除を加えています。
- 手順書の雛形（同スキルの `template.md`）と、`CLAUDE.md`「本リポジトリの品質ゲート定義」の
  人手検証の記述を上記に合わせました。

## 2026-09-26（0.14.0の配信完了とv0.14.0の公開、BL-215 / BL-216）

- **BL-215（完了）**: 0.14.0（mobile の `versionCode 9` / wear の `versionCode 1007`）が、Google Playの
  クローズドテストの両トラックで公開中になりました。リリース準備のマージコミット（`50990c1`）へ
  注釈付きタグ `v0.14.0` を作成し、[GitHub Release](https://github.com/filderschoice/sesami-wear/releases/tag/v0.14.0)
  を公開しました（`docs/RELEASE_NOTES.md` の0.14.0から、Play用の要約を除いて転記。0.xのため
  pre-releaseとしています）。
- **BL-216（完了）**: Play Consoleの掲載スクリーンショットを、0.14.0の表示で撮り直した7枚
  （`phone_1`〜`phone_3`、`wear_2`〜`wear_4`、`wear_6`）へ差し替えました。
- 両項目ともユーザーの作業が終わったため、BACKLOG.mdから削除しています。

## 2026-09-26（0.14.0のリリース準備）

タイル・ホーム画面ウィジェットの「更新」ボタンと表示レイアウトの改善（BL-204〜BL-206 / BL-209 / BL-210）を
中心とした 0.14.0 を Google Play のクローズドテストへ配信するための準備を行いました。
リリース前の実機検証（BL-208 / BL-211 / BL-214）はすべてOKで完了しています。

- **[docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md)** の 0.14.0 を「未リリース」から「2026-09-26」へ
  確定しました。「ストア掲載用の要約」は105/500文字です。
- **`scripts/version.properties`** を `versionCode 9` / `wear 1007` / `versionName 0.14.0` へ
  更新し、署名付きAAB×2をビルドしました（`scripts/release-build.bat -VersionName 0.14.0`）。
- **[docs/records/managed/BACKLOG.md](docs/records/managed/BACKLOG.md)** へ、0.14.0 の配信とタグ・
  GitHub Releaseの作成を BL-215、掲載スクリーンショットのPlay Consoleへの差し替えを BL-216 として
  起票しました（どちらもPlay Consoleの操作のためユーザー担当）。

## 2026-09-26（掲載スクリーンショットの撮り直し完了、BL-198）

- **BL-198（完了）**: Google Play掲載用のスクリーンショットを、デバッグ版の撮影モード（BL-212〜BL-214）を
  使って0.14.0の表示へ撮り直しました。実物のセサミは操作しておらず、実デバイス名も写っていません。
  - Wear OS用: `wear_2`〜`wear_4`（タイルの各状態）と `wear_6`（デバイス選択）をPixel Watch 2実機で
    撮り直しました（2026-09-25）。`wear_5`（解錠確認）は表示が変わっていないため据え置き、
    `wear_1`（コンプリケーション）は撮影時の文字盤が手元に無いため2026-09-06撮影のままとしました
    （ユーザー判断）。
  - スマートフォン用: 0.14.0で表示が変わったホーム画面ウィジェットの `phone_1`〜`phone_3` をPixel 8 Pro実機で
    撮り直しました（2026-09-26）。実機の状態が写るステータスバーとドックはモザイク、壁紙はウィジェットと
    ダイアログ以外をぼかしています。アプリ内の画面の `phone_4`〜`phone_7` は表示が変わっておらず、
    デバッグ版では撮影モードの表示が写るため据え置きました。
  - `docs/store/README.md` の撮影方法・撮影日と、`docs/store/STORE_LISTING.md`「スクリーンショット」を
    更新しました。Play Consoleの画像の差し替えは0.14.0の配信時にユーザーが行います。
- Skill `store-screenshot-masking` を新設しました。実機で撮った掲載用スクリーンショットへの
  モザイク・ぼかしと9:16化の手順と、加工スクリプト `mask_screenshot.py`（隠す範囲の境界を色の連続区間で
  求める `regions` と、加工する `mask`）を持ちます。Skill `store-screenshot-capture` から参照しています。

## 2026-09-23（ガードレール分割のレビュー完了、BL-203）

- **BL-203（完了・クローズ）**: ガードレール配布元 v0.26.0 の追従（PR #59）で行った `rules/` 配下の変更
  （`guardrails-unified.v1.md` の圧縮と `guardrails-app.v1.md` の新設）について、`CONTRIBUTING.md`
  「レビュー要件」に従うセキュリティ観点・プライバシー観点の確認をメンテナーが完了しました。
  PR #59 は規定ブランチへマージ済みのため、BACKLOG.mdから削除しています。

## 2026-09-23（人手検証の分担とリリース単位の検証手順書）

コンテキストの消費を抑えるため、人手検証の分担を「実機へのインストールと手順書の作成までを Claude Code、
検証の操作をユーザー」へ改めました（ユーザー判断）。

- Skill `release-verification-prep` を新設しました。adb接続、デバッグ版のインストールと結果の確認、
  前提のテキストでの確認、手順書の作成、結果の記録の依頼の受け方までを扱います。手順書の雛形は
  同スキルの `template.md` です。
- 検証手順書は個別のBLに閉じず、次のリリースごとの `docs/verification/VERIFICATION-<バージョン>.local.md`
  （Git管理外）へBLごとの節として集めます。BL-208の手順書を `VERIFICATION-0.14.0.local.md` へ移しました。
- `CLAUDE.md`「本リポジトリの品質ゲート定義」の人手検証の記述を上記の分担へ改め、Claude Code が
  adbでUIを操作して検証するのはユーザーが明示的に求めた場合だけとしました。Skill
  `realmachine-verification` の説明と最重要原則もこれに合わせました。

## 2026-09-23（「更新」ボタンとデバイス名の位置の変更に伴う利用者向けドキュメントの追随）

タイル・ホーム画面ウィジェットの左上を「更新」ボタンにし、デバイス名と経路のマークを状態表示の
上の帯へ移した変更（BL-204〜BL-206）に合わせて、利用者向けドキュメントを更新しました（BL-207）。

- `docs/USER_GUIDE.md`: タイル・ウィジェットの構成表、状態の取り直し方（「デバイス名部分をタップ」→
  「更新をタップ」）、経路のマークの位置、「更新」でBluetoothの接続を確かめる動作の説明を更新しました。
- `docs/RELEASE_NOTES.md`: 0.14.0（未リリース）として変更点とストア掲載用の要約を追記しました。
  バージョン番号は機能追加のため0.13.0の次のマイナー版を仮に置いており、`scripts/version.properties`は
  リリース時に更新します。
- `README.md` / `docs/INSTALL.md`: 状態取得の操作を「更新」のタップへ直しました。

## 2026-09-23（ガードレール配布元 v0.26.0 の追従）

配布元（`C:\Dev\repo\play\copilot-rules`。旧所在 `C:\Dev\repo\copilot-rules` から移動）の
v0.26.0 を取り込みました。v0.26.0 の大半は本リポジトリからの逆輸入のため、取り込み対象は
ガードレールの分割と、配布元側で行われた重複削除・圧縮です。規範そのものの追加・削除はありません。

- **ガードレールの分割（BL-199）**: `rules/guardrails-unified.v1.md` を配布元版へ置換し、
  生成AIアプリの設計・運用にのみ関わるセクション4（プライバシー）・6（評価ゲート）・7（運用・
  インシデント対応）・8（コンプライアンス）を分離した `rules/guardrails-app.v1.md` を新規に取り込みました。
  `@import` はせず、生成AI機能の設計・実装・運用時に読みます（本アプリは生成AI機能を持たないため、
  常時読み込みから外れても判断に影響しません）。節番号は2ファイルで共通のため既存の番号参照
  （3.3、3.4、5.3、12.x）は変わりません。旧4.2を参照していた `DESIGN.md` の1箇所のみ参照先を
  `rules/guardrails-app.v1.md` へ直しました。
  - あわせて `docs/guidelines/RULE.md` / `ADOPTION.md`、`docs/records/README.md` を配布元版へ置換し、
    `.github/copilot-instructions.md`「参照するドキュメント」へ `rules/guardrails-app.v1.md` の行を、
    `CONTRIBUTING.md`「レビュー要件」の対象へ同ファイルを追加しました。
  - `rules/` 配下の変更のため、`CONTRIBUTING.md`「レビュー要件」に従うセキュリティ観点・
    プライバシー観点のレビューを BL-203（人手検証）として残しています。
- **PR規範の集約（BL-200）**: `.github/instructions/pr.instructions.md` から品質ゲートの対応表
  （変更の種類ごとの実行コマンド）を外し、配布元版へ置換しました。コマンドの複製を無くすため、
  変更の種類ごとの適用範囲は `CLAUDE.md`「本リポジトリの品質ゲート定義」の箇条書きへ移しています
  （内容は旧対応表と同じ。`RELEASE_NOTES.md` / `EXECUTE.md` の更新確認はPRテンプレートのチェックリストに残る）。
  - `.claude/skills/pr-create/SKILL.md` と `.github/prompts/pr-create.prompt.md` を配布元版へ置換
    （参照先を `CLAUDE.md` へ変更。description から「本リポジトリで」等の前置きを削除）。
  - `.github/copilot-instructions.md`「Copilot 固有の差分」のPR関連2項目を1項目へ統合し、参照表の
    `pr.instructions.md` の行へ「PR作成」を追加。`CLAUDE.md` の固有差分表・`CONTRIBUTING.md` の
    構成規約表も同じ表現へ揃えました。
  - `.github/PULL_REQUEST_TEMPLATE.md` は本リポジトリ版（Gradleのコマンド・資格情報の種類を明記した
    チェックリスト）を維持しています。
- **常時読み込みコンテキストの最適化（BL-201）**: 配布元で行われた重複削除・圧縮を、本リポジトリ固有の
  情報を残したまま取り込みました。
  - `CLAUDE.md`: 冒頭説明を1段落へ圧縮。固有差分表から「共通規約」列を削除し差分だけを残した。
    「1ブランチ1目的の例外」行は、共通規約が `CONTRIBUTING.md`「1ブランチ1目的の原則と例外」
    （自律ループ実行モードを含む両方の例外を定義）の参照になっているため削除。権限設定の理由と
    自律ループ節（適用条件・起動方法の小見出し）を箇条書きへ集約。配布元の所在を `play\copilot-rules` へ更新。
    アーキテクチャ概要・参照先マップ・よく使うコマンド・検証コストの抑制は維持しています。
  - Markdown静的解析ゲートへ `.claude/` `.github/` 配下を追加しました。配布元は
    `"**/*.md" ".claude/**/*.md" ".github/**/*.md"` を1コマンドに並べていますが、本リポジトリで実行すると
    検査対象が38件のままでドット配下が落ちる（単独指定では10件検査される）ことを確認したため、
    2コマンドに分けています。`CONTRIBUTING.md`「品質ゲート」「Markdownlintのローカル実行」と
    `README.md` の同じコマンドも追随させました。
  - `.github/copilot-instructions.md`: 冒頭説明を1段落へ圧縮（プロジェクトの一文紹介は Copilot が
    `CLAUDE.md` を自動では読まないため維持）、guardrails セクション11欠番の注記を削除（guardrails 本文に記載あり）、
    記録対象のパス重複と `EXECUTE.md` の必須キー列挙を `FORMAT.md` 参照へ。本リポジトリ固有のセキュリティ補足
    （実資格情報を使わない）と、記録対象の `docs/RELEASE_NOTES.md`・利用者向けドキュメントは維持しています。
  - 配布元と共有するスキルの description（`autonomous-loop` / `docs-consistency-review`）を配布元版へ。
    `autonomous-loop` の本文は本リポジトリ固有の記述（人手検証の3類型、`RELEASE_NOTES.md`、利用量の抑制）が
    あるため維持しています。`scripts/validate-records.py` はdocstringの `BL-163` 表記のみ配布元版へ。
  - `docs/records/managed/DESIGN.md` 末尾の陳腐化した参照（`CLAUDE.md`「出力要件の読み替え」。2026-09-12の
    再編で出力要件は共通規約へ、読み替え表はスキルへ移っていた）を修正しました。
  - 計測値（Claude Code のセッション開始時に常時読み込むルールファイル＋skill description）:
    **51,747 → 45,606 bytes（-11.9%）**
    - `CLAUDE.md`: 20,486 → 19,129 bytes
    - `.github/copilot-instructions.md`: 13,736 → 12,675 bytes（Copilot の常時読み込みも同値で -7.7%）
    - `rules/guardrails-unified.v1.md`: 11,083 → 8,358 bytes（分離した `guardrails-app.v1.md` 3,715 bytes は必要時のみ読む）
    - skill description 計: 6,442 → 5,444 bytes
- **配布先プロファイルの更新（BL-202）**: Skill `guardrail-sync-local` を今回の取り込みに合わせて
  更新しました（配布元の所在、取り込み実績、逆輸入された変更を採る前に固有の記述か確認すること、
  `guardrails-app.v1.md` と PR 関連ファイル・`autonomous-loop` の分類、markdownlint を1コマンドに並べると
  ドット配下が落ちる事象、skill description を含むベースライン値）。
- 配布元へ返すべき事項: 配布元 `CLAUDE.md` の Markdown 静的解析ゲート（3つのglobを1コマンドに並べる形）は、
  本リポジトリで実行するとドット配下が検査されませんでした。配布元でも同じ挙動かは未確認です。

## 2026-09-22（人手検証項目の棚卸し）

BACKLOG.md に残っていた人手検証5件について、対応可否を整理したうえでユーザーが判断しました。

- **BL-197（完了・クローズ）**: 0.13.0向けのPlay Console掲載情報（スマートフォン用スクリーンショット
  7枚・詳細な説明）の差し替えが完了しました。BACKLOG.mdから削除しています。
- **BL-149（クローズ）**: Complicationの`LONG_TEXT`枠の表示確認とAndroid 11以下での既定の配置サイズ
  確認が残っていましたが、いずれも該当機材（該当枠を持つ文字盤／Android 11以下の端末）が無く検証手段が
  無いため、未確認のまま運用する方針としてクローズしました。BACKLOG.mdから削除し、DESIGN.mdの該当箇所を
  更新しています。
- **BL-195（保留）**: BLEが数分単位で届かなくなる時間帯の原因切り分け（Hub 3の電源を抜いての検証）は、
  単発の観測のみで再現頻度が未確認のため、現時点では積極的な調査を行わず、同様の症状が再発した際の
  ユーザーからの報告を契機に対応を検討する方針としました。BACKLOG.md上は残し、`タスク内容`と`根拠`に
  この方針を追記しています。
- **BL-198**: 優先度を下げる検討をしましたが、既に本リポジトリの優先度スケールの最下位（P3）のため
  変更していません。

## 2026-09-21（0.13.0の配信完了と掲載スクリーンショットの撮り直し）

0.13.0 がクローズドテストの両トラックで公開中になりました。あわせて、スマートフォン用の掲載
スクリーンショットを 0.13.0 の画面へ全点撮り直しています。

- **BL-196（完了）**: 0.13.0（mobile の `versionCode 8` / wear の `versionCode 1006`）を両トラックへ
  アップロードし、公開中になりました。
- **BL-154（完了）**: データセーフティの収集項目は 0.12.0 から変更がなく（`apikey` と `uuid` の2点）、
  0.13.0 で増えた権限（`BLUETOOTH_SCAN` / `BLUETOOTH_CONNECT` / `ACCESS_FINE_LOCATION` /
  `POST_NOTIFICATIONS`）について Play Console から用途の説明を求められることはありませんでした。
  申告の転記元は `docs/store/STORE_LISTING.md`「アプリが使う権限」として残しています。
- **`docs/store/images/screenshots/`**: スマートフォン用を Android エミュレータで7枚撮り直しました
  （`phone_1_widget_locked` / `phone_2_widget_unlock_confirm` / `phone_3_widget_unlocked` /
  `phone_4_device_list` / `phone_5_menu` / `phone_6_device_edit` / `phone_7_help`）。
  旧構成の `phone_4_widget_config` / `phone_5_credentials` / `phone_6_help` は削除しています。
  `phone_4_device_list` の「Bluetooth：圏内」と経路「Bluetooth」は、エミュレータの近くに実 Sesame が
  無いため保存値へ圏内・経路BLEの値を書き込んで再現しました（施錠状態をモック API で作るのと同じ扱いで、
  Sesame の電波圏内にいる利用者が実際に見る表示です）。
- **Wear OS 用はタイルの2枚を Pixel Watch 2 実機で撮り直しました。**
  `wear_2_tile_locked` と `wear_3_tile_unlocked` に、0.13.0 で加わった経路の印と最終取得時刻が
  写っています。撮影はデバッグ版のタイルから実際に施錠・解錠して行い（ユーザーの判断）、
  終了後に全デバイスの施錠を確認し、追加したタイルと画面消灯時間、タイルの対象割り当てを
  すべて元へ戻しています。`wear_5_unlock_confirm` は撮り直した画像が既存とバイト単位で一致した
  ため差し替えていません（0.13.0 でも表示が変わっていない）。
  コンプリケーション・一部解錠・デバイス選択の3点は未実施で、**BL-198** に残しています。
  Wear OS エミュレータ（AVD `wearos`）でも試しましたが、2台のエミュレータをペア設定できず
  タイルが常に「スマホ未接続」表示になるため使えませんでした。
- **[docs/store/README.md](docs/store/README.md)** と
  **[docs/store/STORE_LISTING.md](docs/store/STORE_LISTING.md)** の内訳表・撮影環境・枚数を更新し、
  Play Console への掲載情報の差し替え作業を **BL-197** として起票しました。

## 2026-09-21（0.13.0のリリース準備 — リリースノートの確定とストア掲載情報の権限説明）

BLE直接操作を中心とした 0.13.0 を Google Play のクローズドテストへ配信するための準備を行いました。

- **[docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md)** の 0.13.0 を「未リリース」から
  「2026-09-21」へ確定し、Play Consoleの「このリリースの新機能」欄へ転記する
  「ストア掲載用の要約」（491/500文字）を追加しました。既知の問題の「本バージョンの動作は実機での
  確認が完了していません」は、2026-09-21のBL-193 / BL-194の実機検証で主要な経路を確認できたため
  削除し、代わりにBL-195で観測した「時間帯によってBluetoothがつながらないことがある」を
  利用者向けの表現で記載しています。
- **[docs/store/STORE_LISTING.md](docs/store/STORE_LISTING.md)** へ「アプリが使う権限」節を追加し、
  0.13.0 で増える権限（`BLUETOOTH_SCAN` / `BLUETOOTH_CONNECT` / `ACCESS_FINE_LOCATION` /
  `POST_NOTIFICATIONS`）の用途と、位置情報・スキャン結果を収集しないことを明記しました。
  Play Consoleの権限申告・データセーフティ欄への転記元になります（BL-154）。あわせて「主な機能」へ
  BLE経由の操作・経路の表示・電池残量・診断ログを追加し、文字数の実測値を更新しました。
- **[docs/records/managed/BACKLOG.md](docs/records/managed/BACKLOG.md)** へ 0.13.0 の配信作業を
  BL-196 として起票し、BL-154 の残作業を「Play Console上の操作だけ」へ更新しました。
- **`scripts/version.properties`** を `versionCode 8` / `wear 1006` / `versionName 0.13.0` へ
  更新し、署名付きAAB×2をビルドしました（`scripts/release-build.bat -VersionName 0.13.0`）。

## 2026-09-21（BL-191の実機検証を実施し、BLE失敗分岐の再現手順をスキルへ追加）

BLEの失敗理由で到達実績を消すかどうかを分ける挙動（BL-191）を Pixel 8 Pro で検証しました。
**BLEの失敗は実環境では狙って起こせない**（同日10時台の検証では9回連続で成功した）ため、
デバッグ版の非暗号化の保存値（`sesami_wear_ble_reachability.xml`）へ細工して各分岐を再現しています。
実資格情報は扱わず、操作はすべて状態取得で行い、施錠/解錠はしていません。

- **[docs/records/managed/DESIGN.md](docs/records/managed/DESIGN.md)** へ実機検証の記録を追加し、
  「実機での再確認は未実施」としていた記述を実測の結果へ置き換えました。
  `CONNECTION_FAILED`の直後の操作でもBLEを試すこと、`NOT_FOUND`ではBLEを試さずインターネット経由へ
  切り替わることを確認しています。
- **[docs/records/managed/BACKLOG.md](docs/records/managed/BACKLOG.md)** から、完了条件を満たした
  BL-191 を削除しました。あわせて、検証中に観測した「到達確認のスキャンがほとんど成功せず、
  保存済みBLEアドレスを失うとBLE経路へ自力で復帰できない」件を BL-193 として起票しました。
- **[.claude/skills/realmachine-verification/SKILL.md](.claude/skills/realmachine-verification/SKILL.md)**
  へ、保存値へ細工してBLEの失敗分岐（`NOT_FOUND` / `CONNECTION_FAILED`）を再現する手順と、
  ウィジェットのタップが `am force-stop` 直後の1回は反応しないことを追加しました。

## 2026-09-21（自律ループの終了報告からPR説明文を外す）

自律ループ実行モードの終了報告で、PR説明文の案とPR作成コマンドまで出力していました。
PRの作成手順と説明文の規範は Skill `pr-create`（および `.github/instructions/pr.instructions.md` と
`.github/PULL_REQUEST_TEMPLATE.md`）が正本であり、ループの報告へ先回りして載せると規範が二重になります。
ブランチへ後からコミットを積んだ場合に、その内容を反映していない本文が残る問題もあります。

- **[.claude/skills/autonomous-loop/SKILL.md](.claude/skills/autonomous-loop/SKILL.md)**
  の「終了時の報告」から、PR説明文の案とPR作成のコマンド例を削除しました。報告するのは作業ブランチ名と
  `git push` のコマンド例までで、PRはユーザーの指示を受けてから `pr-create` で作成します。
- **[CONTRIBUTING.md](CONTRIBUTING.md)** の「自律ループ実行モードのブランチ・コミット規約」から
  「エージェントはPR説明文の案までを提示します」を削除し、同じ趣旨へ書き換えました。

## 2026-09-20（検証コストの抑制を汎用スキルへ切り出し、実機検証の知見を反映）

実Sesameデバイスを伴うBLEの実機検証セッション（BL-165 / BL-189 / BL-190）で、
前回の対策（スクリーンショットの切り出し・縮小）が効いて画像は約60枚から12枚程度まで減った一方、
**別の3つが利用量を押し上げている**ことが分かりました。

1. フィルタ無しの `logcat -d | grep` が1回で2,000トークン超の `WindowManager` 行を返した。
   `dumpsys connectivity` は1行で1,000トークンを超える
2. スマートフォンのWi-Fiデバッグが6回切断し、そのたびに利用者への依頼と再接続の往復が発生した
3. 検証ループが120秒のツール制限を超えてバックグラウンドへ移り、結果を読むやり取りが増えた

- **`verification-cost-control` スキルを新規作成**しました（ユーザースコープ、対象プロジェクトを
  問わない汎用）。何にいくらかかるかの目安、画像を使わずテキストで取る方法、
  `logcat` / `dumpsys` の絞り方、接続断による往復の削減、バックグラウンド実行の使い分け、
  検証手順そのものの組み立て方を持ちます。
- **`adb-device-connection` スキル**へ、長い検証ではUSB接続を最優先で依頼すること
  （機内モードを伴う検証ではUSBが必須）、Wi-Fiを繋ぎ直すとワイヤレスデバッグがOFFへ戻ること、
  mDNSの待ちは12秒程度必要で、取りこぼすデバイスは `ADB_MDNS_OPENSCREEN=1` で現れることを追加しました。
- **[.claude/skills/realmachine-verification/SKILL.md](.claude/skills/realmachine-verification/SKILL.md)**
  の第8節を汎用スキルへ委譲し、本リポジトリ固有の確認コマンド対応表だけを残しました。
  あわせて、機内モードにしてもWi-Fiが残ること、短時間にBLEスキャンを繰り返すとAndroidの
  スキャン制限で `NOT_FOUND` が続くこと、実Sesameの操作で公式アプリが出す通知を
  自アプリの通知と取り違えないことを追加しました。
- **[CLAUDE.md](CLAUDE.md)** の「検証コストの抑制」へ、出力を絞ること・USB接続を先に依頼することを
  追加し、手順の正本を `verification-cost-control` としました。

## 2026-09-20（検証コストの抑制をスキルとルールへ反映）

実機・エミュレータでの検証が、エージェントの利用量（トークン）の最大要因になっていることが
2026-09-20のセッションで分かりました。約60枚のスクリーンショットを読み、うち20枚はフル解像度で、
**画像は会話の履歴に残って以降のすべてのやり取りで再送される**ため、1枚の重さが後続ターンぶん
積み上がっていました。次いで、1セッションを長時間続けたこと、成果の出ないUI操作の試行錯誤
（Wearのタイル位置探しで約10枚）、大きなファイルの全文読み込みが続きます。

- **[.claude/skills/realmachine-verification/SKILL.md](.claude/skills/realmachine-verification/SKILL.md)**
  へ第8節「利用量を抑える」を追加しました。スクリーンショットの切り出し・縮小、
  保存値やログをテキストで確認するための対応表（`run-as cat` / `dumpsys appwidget` / `logcat`）、
  当たらないUI操作を繰り返さないこと、エミュレータを1台ずつ起動すること、
  実装と検証のセッションを分けることを定めています。「やってはいけないこと」にも3項目を追加しました。
- **[.claude/skills/store-screenshot-capture/SKILL.md](.claude/skills/store-screenshot-capture/SKILL.md)**
  へ、確認のために読む画像は縮小版で足りることを追記しました（掲載用に保存する画像はフル解像度のまま）。
- **[.claude/skills/autonomous-loop/SKILL.md](.claude/skills/autonomous-loop/SKILL.md)**
  へ「利用量を抑える」を追加し、検証はループとセッションを分けること、
  ファイルは必要範囲だけ読むことを定めました。
- **[CLAUDE.md](CLAUDE.md)** へ「検証コストの抑制（MUST）」を追加し、3原則だけを置いて
  具体的な手順は `realmachine-verification` 第8節へ委ねています。

## 2026-09-20（PR作成手順を両エージェント共通化、`.github/prompts/` を追加）

Claude Code 専用だった PR 作成手順（`.claude/skills/pr-create/`）を、GitHub Copilot からも使える
構成へ組み替えました。規範を1か所へ集め、エージェント別ファイルは入口だけを持ちます
（`CONTRIBUTING.md`「エージェント指示ファイルの構成規約」の方針どおり）。

- **規範の正本を [.github/instructions/pr.instructions.md](.github/instructions/pr.instructions.md) へ集約**
  しました。言語要件に加えて、本文の型（正本は `.github/PULL_REQUEST_TEMPLATE.md` であること、
  チェックリスト節はテンプレート側にしか無いこと）、PRタイトルの規約、着手前の差分確認、
  チェックリストは実行結果に基づいてのみチェックすること、品質ゲートの対応表、
  PR作成が公開操作であることを追記しています。
- **[.github/prompts/pr-create.prompt.md](.github/prompts/pr-create.prompt.md) を新設**しました。
  Copilot Chat から `/pr-create` で呼び出す入口で、手順の順序と Copilot 固有の注意だけを持ちます。
- `.claude/skills/pr-create/SKILL.md` は、`gh pr create` / `gh pr edit` の実行手順
  （`--body-file` の使用、一時ファイルの置き場所）へ絞りました。
- `.github/copilot-instructions.md` の「PR説明文・コードレビュー」の記述を実態へ合わせました。
  `pr.instructions.md` には `applyTo` が無く、`.vscode/settings.json` の
  `pullRequestDescriptionGeneration.instructions` / `reviewSelection.instructions` から参照されています。
- 手順へ**「作業ブランチの push はユーザーが行うため、未 push ではPRを作成できない」**を明記しました。
  エージェントが push を代行しない規約（共通規約「ブランチ・コミット管理」）との接続が抜けていました。

## 2026-09-20（経路表示・状態表示の実機検証、BL-172 / BL-165）

BL-166〜BL-171 で追加した経路表示・状態表示を、Claude Code が adb 経由の UI 操作で検証しました
（Pixel 8 Pro + Pixel Watch 2）。実資格情報・実 Sesame デバイスは使わず、ダミー資格情報4台と
モック API（BL-132）で状態を作っています。結果は
[docs/records/managed/DESIGN.md](docs/records/managed/DESIGN.md)
「実機検証（BL-172 / BL-165、2026-09-20）」に記録しました。

- BL-172 の (1)〜(6)(8)(9) を確認し、表示の省略・見切れは1件もありませんでした（不具合の起票なし）。
- BL-165 のうち、権限を拒否した状態の挙動（`result=PERMISSION_DENIED` と Web API への退避）と、
  資格情報設定画面の Bluetooth 権限表示を確認しました。
- **BLE で届かなかったときのトーストと、経路アイコン📶を伴う表示は再現できませんでした。**
  `SesameBleAccess` は直近に BLE で到達できた実績があるデバイスにだけ BLE を試す設計のため、
  実 Sesame デバイスが無いと到達実績を作れず、フォールバックの経路へ入らないためです。
  BL-172 から BL-165 へ移し、どちらも `状態: 進行中` として残しています。

## 2026-09-19（経路の可視化方針を変更、BL-166〜BL-172）

BLE直接操作とWeb API経由の併用が動くようになったことを受け、**「利用者は経路を意識しない」という
方針を変更しました**（ユーザー判断）。BLEで届かなかったときに利用者が原因を切り分けられないためです。
あわせて、セサミ本体の状態（電池残量・角度）を見られる画面を追加する方針を決め、
BL-166〜BL-172 として起票しました。

- 経路は、Tile・Complication・ウィジェットでは既存行へアイコン（📶 / ☁）を前置する形で示します。
  表示余白が無く、過去に文言が収まらず省略された事例（BL-102 / BL-104 / BL-158）があるため、
  **行は増やしません**。スマートフォンの画面では文言で明示します。
- BLEを試して届かずインターネット経由へ倒れた場合は、スマートフォンでトーストを出します。
  通知（Notification）ではなくトーストを選んだのは、Android 13 以降で POST_NOTIFICATIONS 権限の
  要求が増え、データセーフティ申告（BL-154）も増えるためです。
- 経路の方針（「自動（Bluetooth優先）」「常にインターネット経由」）を設定画面から選べるようにします。
  「Bluetooth固定」は、圏外で操作できなくなるため用意しません。
- **電池残量はBLE専用の情報ではありません。** Sesame Web API の状態取得レスポンスも
  `batteryVoltage` と `position` を返しており、これまで捨てていただけでした。電池表示は経路に
  よらず成立します。

## 2026-09-19（公式SesameSDKの取り込みを断念、BL-151）

BL-151 の着手条件だった 2 点（AAB サイズへの影響、Amplify 初期化の要否）を実測し、**公式 SDK
（`CANDY-HOUSE/SesameSDK_Android_with_DemoApp`）の取り込みを断念して BLE 部分を自前実装する**
方針へ変更しました。DESIGN.md「BLE直接操作の併用方針」に「公式SDK取り込みの実測」節を追加し、
論点 2・論点 5 と外部実装一覧の記述を実測結果へ合わせています。

- JitPack の座標はリポジトリ単位の `com.github.CANDY-HOUSE:SesameSDK_Android_with_DemoApp:<tag>` で、
  従来 DESIGN.md に書いていたモジュール単位の座標（`...SesameSDK_Android_with_DemoApp:sesame-sdk`）は
  存在しませんでした。記載を修正しています。
- Amplify（AWS Cognito）・AWS IoT・Room・Navigation・RxJava・Tyrus が SDK の `api` 依存として
  不可避に付いてきます。依存アーティファクトは 95 個 / 45.8MB から 200 個 / 75.1MB へ増え、
  現状 5.09MB のリリース AAB に対して許容できる増分ではありません。
- さらに、Amplify が core library desugaring を要求すること、SDK と AWS 系の Kotlin メタデータが
  2.2.0 で本プロジェクトの Kotlin 2.0.21 と非互換であることから、そのままではビルドが通りません。
  解消にはプロジェクト全体の Kotlin を 2.2 系へ上げる必要があり、Compose コンパイラ・detekt・
  `wear` モジュールへ波及します。
- 計測用に加えた JitPack リポジトリ・依存宣言・プローブコードはすべて破棄済みで、リポジトリには
  残していません。

## 2026-09-19（BLE鍵の同一性を実証、BL-150）

本アプリが保持している secretKey（SESAME Biz 由来、16進数32文字）だけで Sesame 5 へ BLE 直接接続し、
状態を取得できることを実機で確認しました（BL-150、完了）。BLE 直接操作の併用方針
（DESIGN.md「BLE直接操作の併用方針」）の前提となっていた唯一の未実証事項が解消し、
BL-151〜BL-154 の着手条件が整いました。

- 手順は [docs/BLE_KEY_VERIFICATION.md](docs/BLE_KEY_VERIFICATION.md) に従い、
  gomalock 2.1.0 / Python 3.14.6 / Windows 11 で実施しました。周囲のスキャンで登録済みの
  Sesame 5 を検出し、同じ secretKey で `is_logged_in` が `True` となり、角度と電池残量を
  取得できています。施錠/解錠は実行していません（状態取得までで完了条件を満たすため）。
- PC のネットワークを切断した状態で再実行しても同じ結果が得られ、**クラウド（AWS Cognito 等）へ
  接続せずに BLE のみで完結する**ことも確認しました。Sesame Web API のリクエストは消費していません。
- 同手順書にあった「本リポジトリでは未実行です」の注記を実行済みの記述へ更新し、`check_status.py` を
  実際に使用した形（BLE アドレスを引数で受け取る）へ差し替えました。
- 資格情報の取り扱いは `rules/guardrails-unified.v1.md` 3.3 / 12.5 に従い、作業ディレクトリを
  リポジトリ外に置き、secretKey は実行時入力（`getpass`）のみで扱っています。本記録・BACKLOG・
  DESIGN のいずれにも secretKey・uuid・BLE アドレスの値は残していません。

## 2026-09-19（v0.12.0の公開、BL-164）

0.12.0 がクローズドテストの両トラックで公開中になったため、注釈付きタグ `v0.12.0` を作成し、
GitHub Releases へ [v0.12.0](https://github.com/filderschoice/sesami-wear/releases/tag/v0.12.0) を
公開しました（BL-164、完了）。

- タグが指すのは 0.12.0 のリリース PR #48 のマージコミット（`e0dfc24`）です。`scripts/version.properties`
  が versionName 0.12.0 / mobile の versionCode 7 / wear の versionCode 1005 になっており、
  `docs/RELEASE_NOTES.md` の配信日も入っている状態のコミットにあたります。
- 本文は [docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md) の 0.12.0 を転記し、相対リンクを絶対 URL へ
  変換したうえで、ストア掲載用の要約は除外しました。冒頭にクローズドテストでの配信であることと
  参加方法、末尾にセキュリティ上の注記と関連ドキュメントへのリンクを添えています。
- 一般公開前かつ `0.x` のため、v0.9.0・v0.10.0・v0.11.0 と同じく pre-release として公開しています。
- 手順は Skill `github-release-publish` に従い、タグの push はユーザーが実行しました。

## 2026-09-19（0.12.0の配信完了とAPI月間上限の解消、BL-155 / BL-141）

0.12.0 がクローズドテストの両トラックで公開中になり、ストア掲載情報の転記も完了しました。
あわせて、アプリが動作しない原因だった Sesame Web API の月間リクエスト上限も解消しています。

- **BL-155（完了）**: 0.12.0（mobile の versionCode 7 / wear の versionCode 1005）が
  電話・タブレット系トラックと Wear OS 専用トラックの両方で公開中になりました。
  [docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md) の 0.12.0 を「未リリース」から配信日へ更新し、
  [docs/store/STORE_LISTING.md](docs/store/STORE_LISTING.md) の「未転記の変更があります」の注記を
  削除しています。`docs/USER_GUIDE.md` の「0.12.0以降」の注記は**残す**判断としました。
  0.11.0 以前の版を使っている利用者が残るため、どの版から変わったかが分かる状態を保ちます
  （0.11.0 の注記と同じ扱い）。
- **BL-141（完了）**: プランの引き上げにより月間リクエスト上限が解消され、ホーム画面ウィジェットからの
  状態参照と施錠が成功することをユーザーが実機で確認しました。HTTP 403 が apikey の失効ではなく
  上限到達によるものだったことが裏付けられています（再発行は行っていません）。この結果を
  [docs/records/managed/DESIGN.md](docs/records/managed/DESIGN.md) の該当箇所へ反映しました。
- **BL-164（起票）**: 0.12.0 のリリースタグ v0.12.0 と GitHub Releases の作成を、BL-138 と同じ扱いで
  別項目として起票しました。

## 2026-09-19（0.12.0のリリース準備、BL-155）

0.12.0（Sesame Web API の月間リクエスト上限への対応）の配信準備を実施しました。Play Console への
アップロードと公開はユーザーが行うため、BL-155 は「進行中」のまま残しています。

- 品質ゲート（`ktlintCheck` / `detekt` / `lintDebug` / `testDebugUnitTest` / `test` /
  `assembleDebug`）が全て成功することを確認しました。
- `scripts/release-build.bat -VersionName 0.12.0` で署名付き AAB を2件ビルドしました
  （versionName 0.12.0 / mobile の versionCode 7 / wear の versionCode 1005）。
  `scripts/version.properties` も同値へ更新されています（ビルド成功時のみ更新される運用）。
- [docs/store/STORE_LISTING.md](docs/store/STORE_LISTING.md) の「詳細な説明」を 0.12.0 の内容へ
  更新しました。自動状態取得を廃止したため、コンプリケーションの「常時表示」という表現は実態と
  合わなくなっています。表現を改めたうえで、更新はタップで行うこと・最後に状態を取得した時刻を
  表示すること・ウィジェットのサイズ変更と振動を追記しました。文字数の実測値も再計測しています
  （詳細な説明 1546 / 4000、このリリースの新機能 429 / 500）。Play Console へはリリースの公開後に
  別送信で転記するため、「未転記の変更があります」の注記を再度置いています。
- BL-149 の残り2件（Complication の `LONG_TEXT` 枠の表示確認、Android 11 以下での既定の配置サイズ）は
  未確認のまま配信する判断です。前者は追試不要とユーザーが判断し、後者は該当端末が手元にありません。
  この判断を BL-149 と BL-155 の双方へ記録しています。

## 2026-09-19（0.11.0のストア掲載情報の転記完了とv0.11.0の公開、BL-127 / BL-138）

0.11.0（ホーム画面ウィジェット）の配信に関する残作業を完了しました。

- **BL-127（完了）**: ウィジェットを反映したストア掲載情報（短い説明・詳細な説明）と掲載アセットの
  Play Console への転記が済み、`androidx.fragment:fragment` の警告が消えたことも確認しました。
  [docs/store/STORE_LISTING.md](docs/store/STORE_LISTING.md) の「未転記の変更があります」の注記を
  削除しています。転記はリリースの公開とは別送信で行いました（差し戻し時にアプリ更新の配信まで
  止まることを避けるため）。
- **BL-138（完了）**: 注釈付きタグ `v0.11.0` を作成し、GitHub Releases に
  [v0.11.0](https://github.com/filderschoice/sesami-wear/releases/tag/v0.11.0) を公開しました。
  タグが指すのは 0.11.0 のリリース PR #41 のマージコミット（`e2ec4b2`）です。以降のコミット
  （#42〜#46）は 0.12.0 の内容のため含めていません。本文は
  [docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md) の 0.11.0 を転記し、相対リンクを絶対 URL へ
  変換したうえで、ストア掲載用の要約は除外しました。一般公開前かつ `0.x` のため v0.9.0・v0.10.0 と
  同じく pre-release として公開しています。手順は Skill `github-release-publish` に従い、
  タグの push はユーザーが実行しました。
- BL-127 に含まれていた「`docs/CLOSED_TEST.md` の参加条件変更（0.11.0 以降はスマートウォッチが
  無くてもウィジェットで試せる）を募集先の Qiita 記事・X へ反映する」は実施有無が未確認のため、
  募集そのものを扱う BL-106 へ移しました。あわせて、2026-09-18 時点でオプトイン中のテスターが
  1人であることを BL-106 へ記録しています。

## 2026-09-18（ドキュメント整合性レビュー、BL-162 / BL-163）

Skill `docs-consistency-review` の手順で Markdown 35ファイルを点検しました。相対リンクの到達性、
エージェント指示ファイル間の重複（`CLAUDE.md` と `.github/copilot-instructions.md` の見出し重複は0、
行単位の重複は1行）、`rules/` と `docs/guidelines/` の記載漏れ、陳腐化しやすい時点情報は問題なく、
コード側の TODO / FIXME も0件でした。検出した乖離は2件です。

- **BL-162（対応済み）**: `README.md`「主な機能」に 0.12.0 の追加機能が未反映でした。
  `docs/RELEASE_NOTES.md` と `docs/USER_GUIDE.md` には記載があり、README だけが古い状態でした。
  最終取得時刻の表示、失敗理由の表示、ウィジェットのサイズ変更と振動、今月の API 呼び出し回数を、
  既存のウィジェット項目に倣って「0.12.0以降」の注記付きで追記しました。アプリ内ヘルプの
  「APIのリクエスト回数の上限」は「既知の未確認事項・制約」に説明があるため重複させていません。
- **BL-163（対応済み）**: 品質ゲートの定義が `CLAUDE.md` と `CONTRIBUTING.md`・
  `.github/PULL_REQUEST_TEMPLATE.md` の間で乖離していました（記録ファイルの YAML 検証が参照側に無い）。
  `CLAUDE.md` 自身が両方の更新を義務付けているため、規約上の不整合にあたります。
  **検証手順が文章でしか定義されておらず、実行のたびにエージェントが使い捨てのスクリプトを書いて
  いた**ことが乖離の根にあるため、`scripts/validate-records.py` を追加してコマンド1つで実行できる
  ようにし、`CLAUDE.md` の品質ゲート表・`CONTRIBUTING.md`・PRテンプレート・`README.md` の4箇所から
  同じコマンドを参照させました。スクリプトはYAMLの読み込みに加え、`BACKLOG.md` の必須キーと
  `優先度`・`状態` の許容値、改行コードがLFであることも検査します。ルールファイルと `.github/` 配下の
  変更のため、ユーザーの承認を得てから反映しています。

## 2026-09-18（BLE鍵の同一性確認手順を追加、BL-161）

自律ループ実行モードの開始時点で、AIエージェント担当のタスク（BL-151〜BL-153）がすべて
BL-150（保持中のsecretKeyでSesame 5へBLE接続できるかの実機確認）に依存しており、着手できる
タスクが1件もない状態でした。BL-150 は実資格情報と実Sesameデバイスを要するためループ内では
実行できません（`rules/guardrails-unified.v1.md` 12.5）。そこで、**BL-150 をユーザーが最短で
実施できるようにする手順書**を作成し、ループ再開の律速を外すことにしました（BL-161）。

- [docs/BLE_KEY_VERIFICATION.md](docs/BLE_KEY_VERIFICATION.md) を追加しました。`meronepy/gomalock`
  （Python、MIT）を使い、PC から BLE 経由で状態（角度・電池残量）を取得するまでの手順です。
  準備、対象デバイスの BLE アドレスの調べ方（広告の `device_uuid` とアプリ登録済みの uuid の照合）、
  状態取得のスクリプト、クラウドへ接続していないことの確認方法（ネットワークを切断して再実行する）、
  失敗時の切り分け、記録へ戻す内容までを含みます。
- **secretKey はスクリプトへ書かず、実行時の入力（`getpass`）で渡す**形にしました。作業ディレクトリも
  リポジトリ外を指定しています。記録へ戻すときも値そのものは書かず、成否と段階だけを戻します。
- 施錠/解錠は手順に含めていません。実際に鍵が動くうえ、BL-150 の判定は状態取得で足りるためです。
- BLE のみで完結するため **Sesame Web API のリクエストを消費しません**。月間上限へ到達している
  状態（BL-141）でも実施できます。
- 手順書のスクリプトは gomalock の `examples/` に基づくもので、**本リポジトリでは未実行**です。
  その旨を手順書の冒頭に明記しています。

## 2026-09-18（0.12.0の表示を実機検証、BL-149 / BL-156 / BL-157 / BL-158 / BL-159）

BL-149（0.12.0で変わった表示の実機確認）のうち、実資格情報と実Sesameデバイスを要しない範囲を
Claude Code が adb 経由で検証しました。Pixel 8 Pro と Pixel Watch 2 へデバッグ版
（`applicationIdSuffix .debug`、Play版と併存）を入れ、ダミー資格情報2台とモックAPI
（`scripts/mock-sesame-api.py` と、常に403を返す検証用サーバー、到達不能な宛先）で状態を作っています。
実資格情報は一切扱っていません（`rules/guardrails-unified.v1.md` 12.5）。

- Tile・ホーム画面ウィジェットの最終取得時刻（BL-142）と失敗文言（BL-140）、サイズ別レイアウト
  （BL-128）、今月のAPI呼び出し回数（BL-147）、状態取得の連打抑止（BL-148）、自動取得の廃止
  （BL-142）は、いずれも意図どおり動作することを確認しました。内訳は
  [docs/records/managed/DESIGN.md](docs/records/managed/DESIGN.md) の
  「実機検証（BL-149、2026-09-18）」にあります。
- 検証の過程で5件の不具合・改善点を検出し、BL-156〜BL-160として起票しました。とくに **BL-157** は、
  Tileの「全デバイス」操作でロック状態の保存が後勝ちで失われ、**実際には解錠されているデバイスを
  「施錠中」と表示し続ける**もので、利用者が施錠済みと誤認しうるためP1としています。
- **BL-129（ウィジェット操作の振動）は実機では鳴っていませんでした**（BL-156）。バックグラウンドの
  プロセスからの振動をシステムが破棄するためで、ウォッチ側は前面のActivityから鳴らすため正常です。
  実装済みの機能でも、実機で鳴ることまでは自動テストで担保できないことの例として記録します。
- Complicationは `SHORT_TEXT` 枠の表示まで確認しました。`LONG_TEXT` 枠は該当枠を持つ文字盤へ
  割り当てられなかったため、BL-149 に「未確認」として残しています。

## 2026-09-18（自律ループ実行モードでのAPI上限対応、BL-128 / BL-129 / BL-139 / BL-140 / BL-142 / BL-144 / BL-147 / BL-148）

Sesame Web API の月間リクエスト上限への到達（BL-141）を起点に、観測性・消費量・利用者への
情報提供をまとめて見直しました。作業ブランチ `feature/loop-20260918-api-diagnostics` で
自律ループ実行モードにより9イテレーションを実施しています。コード修正の詳細は
[docs/records/managed/EXECUTE.md](docs/records/managed/EXECUTE.md) を参照してください。

運用・方針の面で決めたことは次のとおりです。

- **自動状態取得を廃止しました（BL-142）。** Complication のマニフェスト `UPDATE_PERIOD_SECONDS`
  （600秒）と鮮度閾値（30秒）から算出すると、Complication 枠1つ・登録2台だけで月間約8,600回を
  消費し、上限（月1000回 = 1日約33回）を8倍以上超過していました。実機での1日サンプルより設計値
  からの算出のほうが上限の見積もりとして確実で、実機・実資格情報も不要なため、計測はこの算出で
  代替しています。
- 代償として表示が古くなるため、**最後に取得した時刻**（24時間以内は相対表記、それ以降は日付のみ）
  と、**直近の失敗の理由**（認証エラー / 通信エラー）を表示へ添えることにしました（BL-142 / BL-140）。
  失敗しても表示中の施錠状態は「状態不明」へ戻さず、最後に分かった状態を残します。
- **BL-143（エラー後のバックオフ）は対象消滅として閉じました。** 抑制対象だった自動取得が
  無くなり、すべてのリクエストが利用者のタップ由来になったためです。失敗の種類を利用者へ伝える
  側面は BL-140 が引き取りました。
- 上限の存在そのものをアプリのヘルプと利用者向けドキュメントへ明示しました（BL-144）。
  併記する公式リンクは実際にアクセスして到達性を確認し、**認証が必要だった
  `doc.candyhouse.co/ja/SesameAPI/` は採用していません**（GitHub Pages の認証へ302でリダイレクト）。
  上限の具体的な回数は利用者環境での実測値で公式の記載を確認できていないため、文言では断定せず、
  書かないことをユニットテストで固定しています。
- ウィジェットは**複数台を横に並べる表示を採らない**方針としました（BL-128）。wear 側に無い機能に
  なり、以降の表示変更で両方を追従させる必要が出るためです。リサイズ（1マスまでの縮小）のみ
  対応しています。

## 2026-09-18（BLE直接操作の併用方針を採用、BL-145 / BL-146）

Sesame Web APIの月間リクエスト上限（BL-141）に対する構造的な対策として、BLE（Bluetooth Low Energy）
での直接操作をWeb APIと**併用**する方針を採用しました。調査の結論と実装の前提を
[docs/records/managed/DESIGN.md](docs/records/managed/DESIGN.md)「BLE直接操作の併用方針」へ記載し、
実装を段階ごとにBL-150〜BL-154として起票しています。コード修正は伴いません。

調査で判明した主な事実（2026-09-18時点、いずれも公開リポジトリのREADMEとGitHub APIで確認）:

- 本アプリが保持するsecretKey（SESAME Biz由来、16進数32文字）は、BLE操作に必要なsecret keyと
  **同一である確度が高い**。`meronepy/gomalock` のREADMEは入手元としてQRコードリーダーと
  SESAME Bizの両方を挙げており、両者は同じ値に収束します。**ただし実機では未実証**のため、
  先にBL-150（人手検証）で確かめます。
- 非公式実装（gomalock / libsesame3bt-core / ha-sesame-ble）はいずれもクラウドへ接続せずBLEのみで
  施錠/解錠まで到達しています。公式SDKのREADMEはAmplify（AWS Cognito）の初期化を「OS3の登録や
  クラウド機能を利用するには」必要としており、既登録デバイスのBLE操作のみの最小構成は未記載です。
- **BLEはスマートフォンがSesameの電波圏内にあるときしか使えず、外出先からの操作を代替できません。**
  secretKeyを`mobile`のみが保持する現行方針は変更せず、「自宅ではBLE、圏外ではWeb API」という
  併用として設計します。
- 位置情報権限はAPI 31以上では不要（`BLUETOOTH_SCAN`に`neverForLocation`を宣言）。minSdk 26のため
  API 30以下向けに`ACCESS_FINE_LOCATION`が要りますが、`android:maxSdkVersion="30"`で旧端末限定に
  できます。データセーフティ申告の更新は必要です（BL-154）。
- `-PsesameApiBaseUrl`のようなモック差し替えがBLEには存在せず、**検証は実機必須**になります
  （本リポジトリにCIは無く、ローカル実行が唯一の品質ゲート）。

BL-146（外部実装の調査結果）は、内容をDESIGN.mdの同節「参照する外部実装」へ移したため削除しました。

## 2026-09-18（ウィジェットの状態取得が「状態不明」のままになる事象の調査、BL-139〜BL-146）

Play版0.11.0を入れたPixel 8 Proで、ホーム画面ウィジェットの状態取得が常に「状態不明」のままに
なる事象をadb経由で調査しました。**原因はSesame API側でアカウントのAPIキーが拒否されていたこと（HTTP 403）**で、
状態取得の実装そのものに不具合はありません。コード修正は伴いません。

調査で確認した事実（Play版0.11.0 / versionCode 6 / 登録2台）:

- 状態取得タップで実際にHTTPSリクエストが飛んでいる（無操作10秒は送受信0バイト、タップ時は
  送信約3KB・受信約8〜12KB）。応答は約240msで返っており、タイムアウト（接続3秒・全体6秒）ではない。
- 応答はHTTP 403で、本文は `{"Message":"User is not authorized to access this resource with an
  explicit deny in an identity-based policy"}`。これは出鱈目なapikeyで同エンドポイントを叩いたときの
  応答と完全に一致する（ヘッダー無しの場合は401）。
- uuidは36文字・大文字で形式は正常。玄関上・玄関下の両方が同じ結果で、「全デバイス」の集約規則の
  問題でもない。
- `mobile/build/outputs/mapping/release/mapping.txt` で `SesameStatus` / `$$serializer` /
  `$Companion` がいずれも非難読化のまま残存しており、R8によるkotlinx.serializationの破壊ではない。
  そもそも403で弾かれてデコードまで到達していない。
- v0.10.0からの `SesameApiClient` の差分は例外の正規化（BL-133）とOkHttpの共有化・タイムアウト
  （BL-137）のみで、リクエストの組み立ては変わっていない。

調査の過程で、リリースビルドでは失敗理由がどこにも残らず、原因特定にデバッグ版（`.debug`、
BL-131の併存インストール）へ実資格情報を入力した一時的な診断ログが必要だったことが分かりました。
Play App Signingのため配布済みのリリース版へ後から診断ログを足すことはできません
（インストール済みAPKの署名は `CN=Android, O=Google Inc.`）。この観測性の欠如をBL-139、
失敗の種類が表示で区別されない点をBL-140、apikey再発行後の回復確認をBL-141として起票しました。
調査に使ったデバッグ版と入力された資格情報は、調査完了時にアンインストールで削除済みです。

その後、当月のAPI利用数が上限の1000回に達しており、biz.candyhouse.coのサイト上からのリクエストも
通らなくなっていることをユーザーが確認しました。**403はapikeyの失効ではなく、月間リクエスト上限の
到達による拒否**である可能性が高くなったため、アプリ側の調査を追加しました。その結果、リクエスト数を
抑える仕組みが経路のどこにも無いことが分かりました。

- `wear.tile.SesameTileStateResolver.requestStatusIfStale` は、保存済みスナップショットが30秒より
  古ければ状態取得を送る。これはTileの描画のたびに評価される。
- `wear.complication.SesameComplicationDataSourceService` も同じ `resolveState` を呼ぶため、
  Complicationの更新でも同じ経路で発生する。
- 対象が「全デバイス」の場合、1回の描画で登録台数ぶん（現状2台）飛ぶ。
- mobile側の `CommandDebouncer` は状態取得を対象外としており（施錠/解錠のみ）、
  `SesameDeviceCommandExecutor.refreshStatus` にも最小間隔が無い。

- `docs/records/managed/BACKLOG.md`
  - BL-139（APIエラーの失敗理由がリリースビルドに残らない）、BL-140（認証エラー・上限超過と
    未取得が表示で区別されない）、BL-141（月間上限到達の解消と回復確認）、
    BL-142（自動状態取得が月間上限を使い切る）、BL-143（エラー後にバックオフせず叩き続ける）、
    BL-144（月間リクエスト上限をヘルプと利用者向けドキュメントへ明示する）、
    BL-145（BLEでの直接操作をWeb APIの併用経路にできるかの検討）、
    BL-146（BL-145で参照する外部実装の調査結果）を追加。BL-145は公開リポジトリの調査結果に基づき、
    鍵の同一性の実証を最重要論点として書き直した。非公式実装（gomalock / libsesame3bt-core /
    ha-sesame-ble など）はいずれもクラウドへ接続せず、16進数32文字のsecret keyだけでSesame 5を
    BLE操作しており、本アプリが保持するsecretKey（BL-058）と同一である可能性が高い。
- `docs/records/managed/DESIGN.md`
  - Sesame APIクライアントの節へ、2026-09-18の実機調査結果とリクエスト数の抑制が無い点を追記。

## 2026-09-18（ストア掲載アセットを0.11.0の内容へ更新、BL-127）

機能グラフィックとスマートフォン用スクリーンショットが0.10.0時点の内容だったため更新しました。
撮影はAndroidエミュレータ（AVD `nocompanion`）で行い、ダミー資格情報とモックAPIで状態を作って
います（実Sesameデバイス・実資格情報は使用していません）。コード修正は伴いません。

- `docs/store/images/play_feature_graphic_1024x500.png`
  - 文言を「Pixel Watch とホーム画面ウィジェットから施錠・解錠」「タイル・コンプリケーション・
    ウィジェットに対応」へ差し替え。背景グラデーションと鍵アイコンは元画像のまま使用。
- `docs/store/images/screenshots/`
  - スマートフォン用を6枚へ刷新（ウィジェットの施錠中・解錠確認・解錠中・対象選択、資格情報設定、
    ヘルプメニュー）。旧 `phone_1_credentials.png` / `phone_2_help.png` は削除。
  - Wear OS用6枚は据え置き。BL-119は文言・色のcoreへの移設で表示は不変、BL-114のデモ説明文の
    修正は登録0台のときだけ出る画面のため、この6点には影響しないことを差分で確認。
- `docs/store/README.md` / `docs/store/STORE_LISTING.md`
  - スクリーンショットの内訳・サイズ（1350x2400）・撮影方法（モザイク不要のダミー名）を更新。
- `docs/records/managed/BACKLOG.md`
  - BL-127へ掲載アセットの差し替えもPlay Consoleの作業へ含める旨を追記。
- `.claude/skills/store-screenshot-capture/SKILL.md`
  - 掲載用スクリーンショットをエミュレータで撮る手順をスキル化（今後の既定）。撮り直しの要否を
    差分で判定する方法、SystemUIデモモードでのステータスバー整形、`input text` が文字を落とす原因
    （スタイラス手書きのチュートリアル割り込み）と無効化、9:16レターボックス加工、後始末を含む。
- `.claude/skills/realmachine-verification/SKILL.md`
  - 掲載用スクリーンショットの撮影は対象外であることと、上記スキルへの参照を追記。
- `docs/store/README.md`
  - 「更新手順」へスクリーンショット撮り直し時の参照先（エミュレータで撮る旨）を追加。

## 2026-09-18（0.11.0をクローズドテストの両トラックで公開、BL-127）

0.11.0（`versionCode 6 / 1004`）がクローズドテストの電話・タブレット系トラックと
Wear OS専用トラックの両方で「公開中」になったため、配信日を利用者向けドキュメントへ反映しました。
ストア掲載情報（短い説明・詳細な説明）の転記は、リリースと同じ送信へ混ぜると差し戻し時に
アプリ更新の配信まで止まるため、リリース公開後の別送信として残しています。コード修正は伴いません。

- `docs/RELEASE_NOTES.md`
  - `0.11.0（未リリース）` を `0.11.0（2026-09-18）` へ変更。
- `docs/CLOSED_TEST.md`
  - 「0.11.0の配信前は…」の記述を削除し、0.10.0以前のアプリを使っている場合は更新してから
    試す案内へ差し替え。
- `docs/store/STORE_LISTING.md`
  - 冒頭の未転記注記を、リリースは公開済み・掲載情報のみ未転記である旨と、掲載情報を
    リリースと同じ送信へ混ぜない理由を含む内容へ更新。
- `docs/records/managed/BACKLOG.md`
  - BL-127へ配信完了と残作業を追記。v0.11.0のタグとGitHub Releases作成をBL-138として起票。

## 2026-09-17（0.11.0のリリースビルドとBL-127の進行中化）

クローズドテストへ配信する0.11.0（ホーム画面ウィジェットを含む版）の署名付きAABを、
スマートフォン用（`versionCode 6`）とWear OS用（`versionCode 1004`）の2件ビルドしました。
Play Consoleでのアップロードと転記はユーザーの作業として残ります。コード修正は伴いません。

- `scripts/version.properties`
  - `6 / 1004 / 0.11.0` へ更新（`scripts\release-build.bat -VersionName 0.11.0` の成功により更新）。
- `docs/records/managed/BACKLOG.md`
  - BL-127の`状態`を`進行中`へ変更し、ビルド済みの範囲と残作業を`タスク内容`へ追記。

## 2026-09-17（BL-126の残項目をエミュレータで検証して完了）

Wear OSコンパニオンアプリ未導入環境での動作（BL-126の最後の残項目）を、Androidエミュレータで
検証して完了しました。コード修正は伴いません。

- `docs/records/managed/DESIGN.md`
  - 「実機検証（BL-126、2026-09-17、Androidエミュレータ Pixel 6 / Android 15）」を追加。
    ダミー資格情報2台とモックAPIで、起動・保存・削除・ウィジェットの追加/対象選択/状態取得/
    施錠・解錠・全デバイス一括操作の6項目がクラッシュせず完了したこと、Data Layer APIの失敗が
    `statusCode=17`として9件記録され`DataLayerBestEffort`が握りつぶしていること、`FATAL EXCEPTION`が
    0件であること、logcatに秘密情報が出ていないことを記録。
  - 品質ゲートの`assembleDebug`が`-PsesameApiBaseUrl`付きでビルドしたAPKを上書きする注意点を追記。
- `docs/records/managed/BACKLOG.md`
  - 完了したBL-126を削除。
- `docs/INSTALL.md`
  - 「1.7」のエミュレータ手順を実測に合わせて更新（エミュレータとAVDが導入済みであること、
    `-d pixel_6`と起動オプション、`devices.xml`のエラーが無害であること、ブート完了の待ち方、
    コンパニオン未導入をlogcatで確認する方法、APK上書きの注意、検証結果の参照先）。
- `.claude/skills/realmachine-verification/SKILL.md`
  - コンパニオン未導入環境の検証にエミュレータを使う節を追加。

## 2026-09-17（BL-126の実機検証結果を反映、コンパニオン未導入環境の検証手順を追加）

デバッグ版（BL-131の併存インストール）での実機検証が完了したため、結果を記録へ反映し、
残った1項目の検証手順を文書化しました。

- `docs/records/managed/DESIGN.md`
  - 「実機検証（BL-126、2026-09-17）」を追加。Tile操作・ウィジェットとウォッチの相互追随・
    Complicationの表示と追随・実Sesameデバイスと実資格情報での疎通を、デバッグ版で確認した旨を記録。
  - Play版とデバッグ版を併存させたときの注意点を3点記録。**Wear OSのタイル一覧は追加済みのタイルを
    表示しない**こと（デバッグ面のブロードキャストで追加したタイルは一覧から消えるため、
    未インストールと誤読しやすい）、`androidx.wear.tiles.PREVIEW`未指定は一覧非表示の原因ではないこと、
    Tile・Complicationがどちらのパッケージから提供されているかはlogcatの`for bound-service`で
    判別すること。
- `docs/records/managed/BACKLOG.md`
  - BL-126を「Wear OSコンパニオンアプリ未導入スマホでの動作確認」のみへ絞り込み、優先度をP2からP3へ
    変更（根拠を記載）。完了した検証項目は削除。
  - BL-127 / BL-128 / BL-129 の`依存`から BL-126 を解除。3件が BL-126 へ依存していた理由は
    リグレッション確認の結果待ちであり、その確認が完了したため。あわせて BL-127 のタスク内容から
    「BL-126 のリグレッション確認結果で判断する」という記述を、確認済みである旨の記載へ置き換え。
- `docs/INSTALL.md`
  - 「1.7 Wear OSコンパニオンアプリ未導入の環境で検証する（開発者向け）」を新設。環境の作り方3方式
    （エミュレータ／実機のコンパニオン一時無効化／別スマホ）と、動作確認ポイント6項目、logcatでの
    確認観点（`FATAL EXCEPTION`が無いこと、秘密情報が出力されていないこと）を定義。
- 汎用の adb 接続スキル（`adb-device-connection`、配布元は個人スキル側）へ、Wear OSでWi-Fi接続を
  維持するには充電器へ載せるのが確実であること（ウォッチ側にWi-Fi常時ONの設定が無いため）、
  タイル一覧が追加済みタイルを隠すこと、`input swipe`ではタイルカルーセルを移動できないことを追記しました。

## 2026-09-16（実機検証はadb接続を優先する方針を明文化、検証手順をスキル化）

BL-126 の人手検証を Claude Code が adb 経由の実機操作で実施できたため、その方針と手順を
ルール・スキルへ反映しました。

- `CLAUDE.md`
  - 「本リポジトリの品質ゲート定義」へ、`区分: 人手検証` は「Claude Code には検証できない」という
    意味ではないこと、実機検証を指示されたらエミュレータの用意やユーザーへの手動確認依頼より先に
    **adb 経由での実機接続を試す**こと、デモモード・ダミー資格情報・モックAPIで代替できる範囲は
    自動で検証し、実資格情報と実Sesameデバイスを要する範囲だけを人手検証として残すことを追記。
- `.claude/skills/realmachine-verification/SKILL.md`（新規）
  - 本リポジトリ固有の実機検証手順。検証できる範囲の見取り図、Play版を消さずに併存インストール
    する構成（BL-131）、モックAPIで施錠/解錠の成功を再現する手順（BL-132）、デモモードでは
    状態同期を検証できない理由、ウォッチへのTile追加（DEBUG_SURFACEブロードキャスト）、
    ウィジェット設置のUI自動操作、記録の残し方、検証後の後始末を定義。
- `scripts/mock-sesame-api.py`（新規、BL-132）
  - 検証用のSesame APIモックサーバー。実資格情報・実Sesameデバイスを使わずに状態変化を作る。
  - 汎用の adb 接続スキル（`adb-device-connection`、配布元は個人スキル側）にも、ペア設定用ポートの
    mDNS検出・再起動でワイヤレスデバッグが無効へ戻ること・`input`でのUI操作の注意を追記しました。

## 2026-08-18（自律ループ実行モード対応）

Claude Code による自律ループ実行（Loop Engineering）でアプリ実装を進めるため、
これを阻害するルールの改訂と、不足していたルールの追加を行いました。

- `rules/guardrails-unified.v1.md`
  - セクション5.3の禁止事項を改訂。`git push` と規定ブランチへの直接コミットは常時禁止とし、
    `git add` / `git commit` はセクション12の条件下でのみ許可する形へ変更。
  - セクション12「自律ループ実行モード統制」を新設（実行条件・許可範囲・停止条件・
    確認事項の非同期化・秘密情報の取り扱い・監査）。
  - セクション11は欠番として明示（旧「開発プロセス統制」削除の経緯を保持）。
  - セクション3.2にセクション12.4への参照を追加。
  - セキュリティ担当・プライバシー担当の承認完了に伴い、冒頭の暫定扱い注記を削除（2026-08-18）。
- `CONTRIBUTING.md`
  - AIエージェントのgit操作禁止規定に、自律ループ実行モードの例外を追記。
  - 「自律ループ実行モードのブランチ・コミット規約」を新設。ループ全体で長期作業ブランチ1本
    （`feature/loop-<YYYYMMDD>-<主題>`）を使用し、「1ブランチ1目的」原則の例外として扱う。
- `CLAUDE.md`
  - 「自律ループ実行モード（Loop Engineering）」セクションを新設。開始手順、イテレーション手順、
    タスク選択規則、対話前提の出力要件の読み替え、完了条件、終了時の報告を定義。
  - 「本リポジトリの品質ゲート定義」を新設。段階A（Markdownlintのみ）／段階B（Gradle）の
    コマンドを明記し、実機・実資格情報を用いる検証を自動実行対象外と定義。
  - 確認が必要な場合の規定に、ループ中は `状態: 要確認` として記録し継続する運用を追記。
- `docs/records/spec/FORMAT.md`
  - `BACKLOG.md` に必須キー `依存`、任意キー `根拠` を追加。`状態` に `要確認` を追加。
  - `区分: 人手検証` の意味を定義（ループの完了判定から除外）。
  - `EXECUTE.md` に任意キー `details.関連ID` を追加（ループ実行時は必須）。
- `docs/guidelines/RULE.md`
  - 汎用フレームワークへ「自律ループ実行モード」採用時の定義必須項目とDoD追加条件を記載。
- `.github/copilot-instructions.md`
  - 自律ループ実行モードが Claude Code 固有であり Copilot は対象外であることを明記。
  - 品質ゲートのコマンド定義を `CLAUDE.md` に集約する旨を追記。
- `.gitignore` を新規追加。`local.properties` や鍵ファイル等を除外し、自動コミット時の
  資格情報混入を防止。

## 2026-08-18

- `CLAUDE.md` に「リポジトリの現状とアーキテクチャ概要」「よく使うコマンド」セクションを追加。
  アプリのソースコードが未実装であること、`PLAN.md` が将来実装予定プロダクトの仕様メモであること、
  ディレクトリ間の参照関係、Markdownlintの実行コマンドを明記した（`/init` コマンドによる更新）。

## 2026-08-21（自律ループ実行モード、BL-031）

- `docs/records/managed/DESIGN.md`「実装制約」セクションへ、`mobile`/`wear`が別々の
  `applicationId`を持つ現行構成が、Google Play推奨の単一AAB配布方式（wear feature module化）
  と異なる制約であることを記録。影響範囲（掲載ページの分離、自動プッシュインストール不可、
  リリース管理が2アプリ分必要）と、今回のタスクスコープでは統合構成への移行を行わない方針、
  将来統合する場合の概要を明記した。コード変更を伴わないため`EXECUTE.md`は更新していない。

## 2026-08-21（BL-021）

- `docs/records/managed/BACKLOG.md` 冒頭（`COPILOT_RECORDS:BEGIN`より前、マーカー外）に
  `<!-- markdownlint-disable-file MD041 -->` を追加。`DESIGN.md`/`EXECUTE.md`には
  既に付与済みだったコメントが本ファイルのみinit commit時点から欠落しており、
  `npx markdownlint-cli2 "**/*.md"` 実行時にエラーとなっていた（BL-021）。
  マーカー外への追記はCLAUDE.md「records自動更新規約」の原則に抵触しうるため、
  BL-021としてユーザーへ対応可否を確認したうえで、明示的な許可を得て追記した。
  あわせてBACKLOG.mdの完了項目としてBL-021のレコード自体をマーカー内から削除した。

## 2026-08-22（CLAUDE.md コンテキスト最適化）

Claude Code セッション開始時に自動読み込みされる文字数が、`CLAUDE.md`本体と `@import` 3ファイル
（`rules/guardrails-unified.v1.md` / `docs/guidelines/RULE.md` / `CONTRIBUTING.md`）の合計で約55,800文字
に達し、内容の大半（初回/追加実装のMUSTリスト、例外管理、gitコミット権限の規定など）が複数ファイルへ
重複していたため、ユーザー依頼により整理した。`rules/guardrails-unified.v1.md`はセキュリティ・
プライバシー担当のレビュー必須文書のため対象外とし、変更していない。

- `CLAUDE.md`
  - `@import` を `rules/guardrails-unified.v1.md` のみへ縮小。`docs/guidelines/RULE.md` と
    `CONTRIBUTING.md` は内容の大半が本ファイルへ具体化済みで二重読み込みだったため、通常の
    Markdownリンクによる参照（必要時に読む方式）へ変更した（ファイル自体は無変更、他リポジトリへ
    配布するテンプレートとしての役割は維持）。
  - 「指示参照の優先順位」の記載を、上記import変更に合わせて更新。
  - 「セキュリティ要件」「例外と保守 > 例外管理」の各セクションから、`rules/guardrails-unified.v1.md`
    （上記import済み）と一字一句同内容だった箇所を削除し、本リポジトリ固有の補足のみを残す形へ圧縮。
  - 「ディレクトリと参照関係」の `CLAUDE.md` 項目説明を、import構成の変更に合わせて更新。
  - 上記の結果、自動読み込み合計は約55,800文字から約39,500文字（約29%減）になった。
  コード変更を伴わないため`EXECUTE.md`は更新していない。

## 2026-09-05（ドキュメント最新化・最適化）

実機（Pixel 8 Pro + Pixel Watch 2）へローカルビルドを配置した検証結果と、2026-08-22の`CLAUDE.md`
import構成変更が未反映だった箇所を、リポジトリ内のドキュメントへ反映した。各ドキュメントの目的・
役割は変更していない。

- 実態との差異解消
  - `CONTRIBUTING.md` / `CLAUDE.md`: `.github/workflows/` ディレクトリ自体が存在せずCIが一切
    動作していない事実へ記述を統一した（`markdown-quality.yml.disabled` と `lychee-action` への
    言及を削除）。`CLAUDE.md`側にあった「未確認の差異」の注記も解消した。
  - `docs/guidelines/RULE.md` / `docs/guidelines/ADOPTION.md` / `docs/guidelines/README.md`:
    `CLAUDE.md` が `@import` するのは `rules/guardrails-unified.v1.md` のみである現行構成へ更新した
    （2026-08-22の変更が配布用ガイド側へ同期されていなかった）。
- 検証実績の反映
  - `docs/INSTALL.md`: Wi-Fi経由デバッグのペア設定手順（`adb pair`、ペア設定用ポートと接続用ポートが
    別番号であること）と、`ANDROID_SERIAL`によるインストール先の指定手順を追加した。2台同時接続時は
    bundletoolが必要であるかのような記述を、実際に確認できた手順へ置き換えた。
  - `README.md` / `docs/store/STORE_LISTING.md` / `docs/records/managed/DESIGN.md`: 実機疎通確認
    （BL-010）・実機Tile操作（BL-011）・512x512アイコンの準備が完了済みであること、Complication表示の
    不具合（BL-072）が未解決であること、未検証なのはGoogle Play経由の自動プッシュインストールのみで
    あることを反映した。あわせてDESIGN.mdのBL-064の記述を「調査中」から確認済みの実装メモへ更新した。
  - `docs/records/managed/BACKLOG.md`: BL-038のタスク内容へ、ローカルインストールは確認済みである旨を
    注記した（区分・完了条件は変更なし）。
- 記述の整理
  - `PLAN.md`: 冒頭へ、本ファイルが初回依頼時点のメモであり最新は`DESIGN.md`である旨の注記を追加した。
  - `docs/store/PRIVACY_POLICY.md`: 問い合わせ先メールアドレスの記法をMD034準拠へ修正した。
  - `.markdownlint-cli2.yaml`: `.gitignore`対象の`*.local.md`を検査対象から除外した。
  - `docs/records/README.md`: 冒頭の余分な空行を削除した。
  コード変更を伴わないため`EXECUTE.md`は更新していない。

## 2026-09-05（人手検証タスクの棚卸し）

`BACKLOG.md`の`区分: 人手検証`タスクについて、ユーザーへ検証状況をヒアリングし、結果を反映した。

- BL-042（アプリアイコンのコンプリケーション風リング表示）: 実機（スマホ・Pixel Watch）での
  再確認が完了し、リングが欠けずに表示されることを確認したため`BACKLOG.md`から削除した。
  リング追加のコード変更自体は実施済み（`EXECUTE.md`の2026-08-30の記録を参照）。
- BL-033 / BL-034 / BL-038（Google Play公開まわり）: ユーザー判断により当面保留とし、現状のまま
  据え置いた（記録の変更なし）。
- BL-055（複数Complicationのデバイス別表示）: 前提となるBL-072（Complicationの状態文言が空欄に
  なる不具合）が未解決のため、引き続き検証待ち。BL-072の対応は自律ループ実行モードで実施する。
  `BACKLOG.md`のみの変更のため`EXECUTE.md`は更新していない。

同日、自律ループ実行モードでBL-072を修正した後、実機（Pixel Watch 2）での確認結果を受けて
以下を追加で処理した。

- BL-072（Complicationの状態文言が空欄）: 修正版のインストール後、文字盤へ状態文言が表示される
  ことを確認したため`BACKLOG.md`から削除した。
- BL-073（Complicationのデバイス設定・変更導線）: BL-072の解消により、デバイス割り当ての導線が
  「未設定枠のタップ」1経路しかなく枠ごとに別デバイスを設定できない問題が顕在化したため新規登録し、
  Wear OS標準の設定導線（`PROVIDER_CONFIG_ACTION`）への対応と設定済み枠への`tapAction`付与で
  対応した。実機で複数枠への別デバイス割り当てと設定済み枠の変更ができることを確認したため
  `BACKLOG.md`から削除した（コード変更の記録は`EXECUTE.md`参照）。
- BL-055（複数Tile/Complicationのデバイス別対応）: 上記BL-073の完了により、完了条件を
  「単一Tileのデバイス切り替え」に限定し、依存を解消した。

同日、限定した完了条件についてユーザーへ検証結果をヒアリングし、以下を処理した。

- BL-055（単一Tileのデバイス切り替え）: 実機（Pixel Watch + Sesame 5実機2台以上）で、
  デバイス切り替え後のデバイス名・状態表示、施錠/解錠が対象デバイスのみに作用すること、
  成否を判別できるハプティクス、「全デバイス」選択時の一括操作と🔀混在表示のいずれも
  問題ないことを確認したため`BACKLOG.md`から削除し、`DESIGN.md`の該当記述を確認済みへ更新した。
  コード変更を伴わないため`EXECUTE.md`は更新していない。

## 2026-09-05（GitHub Public公開対応、BL-074〜BL-086）

GitHubリポジトリをPublicへ切り替えるにあたり、公開リポジトリとして不足していたドキュメント・
テンプレートを整備し、既存ドキュメントを実態へ合わせて最新化した。あわせてストア公開後の
利用者向け導線（アップデート内容の確認先・問い合わせ先）をリポジトリ内で管理する構成へ整理した。
git履歴の秘密情報スキャンを実施し、混入がダミー値とRFC 4493公開テストベクタのみであることを
確認済み。

- `SECURITY.md` を新規作成（BL-074）。脆弱性報告の対象範囲（本リポジトリのコードのみ。
  CANDY HOUSE社のSesame本体・クラウドAPIは対象外）、非公開の報告経路（GitHub Security Advisories /
  メール）、報告に資格情報を含めない依頼、対応の目安、サポート対象バージョン（最新リリースのみ）を
  定義した。`README.md`の関連ドキュメントからも参照できるようにした。
- `CONTRIBUTING.md` をPublicリポジトリの実態へ合わせた（BL-075）。冒頭へ「外部コントリビューターの
  方へ」を新設し、受け入れの流れ（Issue先行）・判断基準（資格情報の取り扱い方針と非送信方針の維持）・
  注意事項（MIT Licenseでの公開への同意、資格情報を含めない）・PR作成前に実行する品質ゲートを
  明記した。「変更手順」をルールファイル前提からアプリコード・ドキュメント双方に対応する記述へ改め、
  記録ファイルの使い分け（EXECUTE.md / CHANGELOG.md / RELEASE_NOTES.md）を追記した。
  「レビュー要件」のテンプレート由来だった役割分担（セキュリティ担当・プライバシー担当・
  プロダクトオーナー）を、メンテナー1名が兼務する現在の体制の記述へ修正した。
- Issue・Pull Requestのテンプレートを整備した（BL-076）。`.github/ISSUE_TEMPLATE/` へ
  `bug_report.yml`（不具合報告）・`feature_request.yml`（機能要望）・`question.yml`（使い方の質問）・
  `config.yml`（空Issueの無効化と、脆弱性報告・サポート情報・リリースノートへの導線）を新規作成した。
  不具合報告・質問のテンプレートには、資格情報を記載しないことを確認するチェック項目を必須で設けた。
  `.github/PULL_REQUEST_TEMPLATE.md`（従来はCopilot向けコメント2行のみ）へ、`CLAUDE.md`が規定する
  PR説明構成（概要・変更内容・変更理由・テスト方法・関連事項）と、品質ゲート実行・資格情報混入確認を
  含むチェックリストを追加した。
- アプリ利用者向けの [docs/USER_GUIDE.md](docs/USER_GUIDE.md) を新規作成した（BL-077）。
  これまで利用手順は`README.md`（開発者向け）と`docs/INSTALL.md`（インストール手順）へ断片的に
  記載されているのみで、実際の操作手順をまとめたドキュメントが存在しなかった。資格情報の取得と登録、
  タイルの追加とデバイス割り当て、施錠/解錠操作、コンプリケーションの設定、状態表示が更新される
  タイミング（定期ポーリングを行わない仕様）、表示アイコンの意味、トラブル時の確認事項、
  資格情報の削除方法を、実装中の表示文言に合わせて記載した。
- アプリ利用者向けの [docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md) を新規作成した（BL-079）。
  バージョンごとの新機能・改善・修正・既知の問題を新着順で記録する様式と運用ルール（記載の粒度、
  `scripts/version.properties`との整合、Google Play「このリリースの新機能」欄への転記）を定義し、
  現行の0.1.0（未リリース）の内容を記載した。あわせて本ファイル冒頭へ、`CHANGELOG.md` /
  `RELEASE_NOTES.md` / `EXECUTE.md` の記録先の使い分けを明記した。
- アプリ利用者向けの [docs/SUPPORT.md](docs/SUPPORT.md) を新規作成した（BL-078）。アップデート内容の
  確認先（リリースノートを一次情報とし、GitHub Releases・Google Playの「新機能」を併記）、
  配布経路ごとのアップデート方法、現在の配布状況、問い合わせ窓口（GitHub Issuesのテンプレート別・
  メール・脆弱性は非公開経路）、報告時に資格情報を含めない依頼、対応方針、サポートの対象範囲
  （Sesame本体・純正アプリ・OS自体は対象外）、免責を記載した。
- `README.md` をPublic公開向けに再構成した（BL-080）。冒頭へアプリ概要と主な機能、
  「アプリを使う方へ」の導線表（利用ガイド・インストール・リリースノート・サポート・
  プライバシーポリシー・脆弱性報告）を配置し、以降を開発者向け情報と明示した。
  「既知の未確認事項・制約」からComplicationの状態文言が表示されない旨の記述（BL-072として解消済み）
  を削除し、実態に合わせてTileの多重追加制約とComplicationの枠別割り当て確認済みの記述へ置き換えた。
  プロジェクト構成ツリーへ`docs/`配下と`scripts/`・`config/`・`rules/`を反映し、関連ドキュメントを
  利用者向け・開発者向けに分けて最新化した。
- `docs/store/` をストア掲載情報の管理場所として整理した（BL-081）。索引となる
  [docs/store/README.md](docs/store/README.md) を新規作成し、Play Consoleの各入力項目と参照元ファイル・
  文字数上限の対応表、更新手順（原本をリポジトリ側に置きPlay Console側を直接書き換えない運用）を
  定義した。`PRIVACY_POLICY.md` はPublic公開後のGitHub上のURLをそのまま公開URLとして使う方針を明記し、
  「ドラフト」表記を解消して問い合わせ導線を追加した。`STORE_LISTING.md` の詳細な説明へ、利用ガイド・
  リリースノート・サポート情報のURLを追加した。
- `docs/INSTALL.md` の公開状況に関する記述を統一した（BL-082）。一般ユーザー向けセクションに残っていた
  「現状（2026-08-22時点）」を、冒頭の「現状（2026-09-05時点）」への参照へ置き換えた。あわせて、
  インストール後の使い方は `docs/USER_GUIDE.md`、配布状況とアップデート方法は `docs/SUPPORT.md` を
  参照する導線を追加した。
- リリースビルドから切り分け用のデバッグログ（`Log.d` / `Log.v`）を除去するR8ルールを
  `mobile/proguard-rules.pro` へ追加した（BL-083。コード修正のため詳細は
  [docs/records/managed/EXECUTE.md](docs/records/managed/EXECUTE.md) を参照）。
- エージェント向けルールの参照関係を、今回追加したドキュメントを含む実ファイル構成へ更新した
  （BL-084）。`CLAUDE.md`「ディレクトリと参照関係」へ`SECURITY.md`・`docs/USER_GUIDE.md`・
  `docs/SUPPORT.md`・`docs/RELEASE_NOTES.md`・`.github/ISSUE_TEMPLATE/`・
  `.github/PULL_REQUEST_TEMPLATE.md`を追加し、`docs/store/`の説明を索引付きの現構成へ改めた。
  `CLAUDE.md` / `.github/copilot-instructions.md` の「記録対象」へ`CHANGELOG.md`と
  `docs/RELEASE_NOTES.md`の使い分けを追記し、`CONTRIBUTING.md`「ドキュメント管理」へ利用者向け
  ドキュメントの一覧を追加した。

## 2026-09-05（外部コントリビューション方針の変更、BL-087〜BL-089）

本アプリの実装はClaude CodeによるAI実装を主体として開発者本人が行う体制のため、コードの変更経路を
開発者側へ一本化し、外部からのPull Requestを受け付けない方針へ変更した。Issue（不具合報告・要望・
質問）は引き続き受け付け、対応は開発者が行う。上記のPublic公開対応（BL-074〜BL-086）で整備した
外部コントリビューター向けの記述を、この方針へ合わせて改めた。

- `CONTRIBUTING.md` の「外部コントリビューターの方へ」を「受け付けている報告と、受け付けていないもの」
  へ全面的に書き換えた（BL-087）。受け付ける報告（不具合・要望・質問・ドキュメントの誤り・脆弱性）と
  受け付けないもの（Pull Request）を一覧化し、受け付けない理由（記録ファイルを含む一貫した手順の維持、
  資格情報を扱うアプリでの変更経路の限定、レビュー体制の制約）を明記した。Issue作成時のお願いと、
  要望を実装するかどうかの判断基準（従来の受け入れ判断基準を流用）を残した。あわせて、
  「外部コントリビューターの方へ」配下にあった品質ゲートを開発者向けの独立セクションへ移し、
  「レビュー要件」へAI実装主体である旨と、レビュー対象が開発者・AIエージェントの変更に限られる旨を
  追記した。
- Issue・Pull Requestのテンプレートを新方針へ合わせた（BL-088）。
  `.github/ISSUE_TEMPLATE/feature_request.yml` から「実装への参加意思」（Pull Request作成を選択肢に
  含む項目）を削除し、実装は開発者が行い外部PRを受け付けていない旨の案内へ置き換えた。
  `.github/ISSUE_TEMPLATE/config.yml` へ受け付け方針（CONTRIBUTING.md）への導線を追加した。
  `.github/PULL_REQUEST_TEMPLATE.md` の冒頭コメントへ、本テンプレートが開発者・AIエージェント専用で
  あることを明記した。
- 新方針を関連ドキュメントへ反映した（BL-089）。`docs/SUPPORT.md`「対応方針」へ、修正・改善は
  すべて開発者側で実装し外部PRを受け付けない旨と、判断基準の参照先（章名変更に追随）を反映した。
  `README.md`の`CONTRIBUTING.md`の説明を受け付け方針が分かる文言へ改め、`CLAUDE.md`の
  `.github/PULL_REQUEST_TEMPLATE.md`の説明へ開発者・AIエージェント専用である旨を追記した。
  `docs/records/managed/DESIGN.md`「GitHub公開対応」の記述を新方針へ更新した。あわせて`BACKLOG.md`の
  BL-085（Public切り替え）へ、fork抑止設定の可否確認（個人アカウントのPublicリポジトリで
  提供されているかは未確認）と、提供されない場合の運用を追記した。

## 2026-09-06（プライバシーポリシーの記述を実装と一致させた）

Google Play Consoleのデータセーフティ申告の準備にあたり実装を確認したところ、
`docs/store/PRIVACY_POLICY.md`「情報の送信先」の記述が実装と一致していないことが判明したため修正した。
実装上、secretKeyは端末内でのAES-CMAC署名の計算にのみ使用され、Sesame APIへ送信されるのは
その計算結果である署名値（`sign`）である（`core` の `SesameApiClient.sendCommand()` および
`SesameCommandSigner.sign()`）。

- `docs/store/PRIVACY_POLICY.md`
  - 「情報の送信先」を、Sesame APIへ実際に送信する項目（uuid・apikey・コマンド種別・操作履歴タグ・
    コマンド署名）の一覧へ改め、secretKeyは端末外へ送信しない旨を明記した。
  - 「保存方法」末尾の「外部のサーバーへ送信・バックアップすることはありません」を、Sesame APIへの
    送信と矛盾して読めないよう、開発者が管理するサーバーが存在しない旨の記述へ改めた。
  - 最終更新日を2026-09-06へ更新した。

なお本修正はドキュメントのみの変更であり、アプリの動作に変更はないため
`docs/RELEASE_NOTES.md` および `docs/records/managed/EXECUTE.md` は更新していない。

## 2026-09-06（Wear OS配布方式の変更に伴うドキュメント更新、BL-090〜BL-094）

Google Play Consoleへの初回アップロードで、Wear OS向けリリースは専用トラックでの公開が必須という
エラーが発生した。Googleは単一App BundleへWear OSアプリをdynamic featureとして同梱する構成を
サポートしていないため、`wear`を独立したapplicationモジュールへ変更し、`applicationId`を共通に
したまま2つのAABを生成する構成へ改めた（実装の詳細は
[docs/records/managed/EXECUTE.md](docs/records/managed/EXECUTE.md) を参照）。
これに伴い、単一AAB構成を前提としていた記述を更新した。

- `README.md`
  - 「アーキテクチャ概要」を、同一`applicationId`を共有する独立2モジュール構成の記述へ改めた。
  - 「リリースビルド・Google Play公開」に、スマホ用とウォッチ用の2つのAABをビルドするコマンドと、
    それぞれのPlay Consoleでのアップロード先を対応表として追加した。
  - 「プロジェクト構成」の`wear`の説明からdynamic featureの記述を除いた。
  - 「既知の未確認事項・制約」へ、旧構成が非サポートだった経緯と、旧構成では
    `uses-feature android.hardware.type.watch`のマージによりスマートフォンが配信対象から
    除外される状態だったことを追記した。
- `CLAUDE.md`
  - 「モジュール構成」へ、`mobile`/`wear`が同一`applicationId`を共有する独立した2つの
    applicationモジュールである旨と、Play Consoleでのトラック分離を追記した。
  - ビルド・インストール手順を、デバイス種別ごとにタスクを使い分ける形
    （スマホは`:mobile:installDebug`、ウォッチは`:wear:installDebug`）へ変更した。
    従来の「`:wear:`配下のモジュール単体タスクは失敗する」という記述は成立しなくなったため削除した。
- `docs/INSTALL.md`
  - 冒頭の構成説明を2成果物構成へ改め、同一`applicationId`のため1台のデバイスに両方は
    インストールできない旨の注意を追加した。
  - ローカルビルドのインストール手順を、インストール先に応じたタスクの対応表とともに更新した。
  - Google Play経由のインストール手順を、1つの掲載ページ内で2トラックへ配信する構成の説明へ改めた。
- `docs/records/managed/DESIGN.md`
  - 「Google Play配布方式」を全面的に書き換え、Googleの要件・旧構成が失敗した理由・
    versionCodeの系列分離・署名鍵の共通化・guava依存の整理・ランチャーアイコンの扱いを記載した。
  - 「対象システム概要」「Androidアイコンリソース」「ProGuard/R8」「モジュール構成・パッケージ方針」
    「実装制約」を新構成へ合わせて更新した。
- `docs/store/STORE_LISTING.md`
  - Google Playには1つのアプリとして登録するが、成果物は2つに分かれ、スクリーンショットも
    スマートフォン用とWear OS用の枠へそれぞれ投入する旨を追記した。

`.github/copilot-instructions.md` はモジュール構成・ビルド手順を記載していないため、今回の同期対象外。
`docs/RELEASE_NOTES.md` / `docs/SUPPORT.md` / `docs/USER_GUIDE.md` は利用者から見た動作・手順に
変更がないため更新していない。

## 2026-09-06（ストア素材のリポジトリ追加、BL-095）

Google Play Consoleへ提出したストア素材を、掲載情報の原本と同じ場所で管理するためリポジトリへ
追加した。素材はPlay Consoleの入力欄へ直接アップロードするため、リポジトリ側を原本として
更新履歴を追えるようにする。

- `docs/store/images/play_feature_graphic_1024x500.png` を追加。機能グラフィックは必須項目で
  未作成だったため、アプリアイコンと同じ配色（`#1E3A5F` / `#C99A46`）で作成した。
- `docs/store/images/screenshots/` を追加（スマートフォン用2枚、Wear OS用3枚）。実機
  （Pixel 8 Pro / Pixel Watch 2）で撮影したもの。スマートフォン用は実解像度1344x2992が
  Play Consoleの縦横比の上限を超えるため、内容を切らずに左右へ背景色の帯を足して16:9へ整えた。
  登録済みデバイスの表示名は公開を避けるため画像上でモザイク処理している。
- `docs/store/README.md` のファイル一覧へ機能グラフィックとスクリーンショットを追加し、
  各ファイルの内容・サイズ・加工内容を表で示した。「Play Consoleの入力項目との対応」の
  「スクリーンショット: 未作成」を、スマートフォン用とWear OS用で枠が分かれる旨とともに更新した。
- `docs/store/STORE_LISTING.md` の「未確認事項」を「文字数の実測値」へ置き換えた。文字数は
  すべて上限内であることを実測で確認済み（アプリ名11/30、短い説明50/80、詳細な説明1052/4000、
  新機能160/500）。スクリーンショットの所在も追記した。

作業中に生成したPlay Console貼り付け用のプレーンテキスト（`play_full_description.txt`）は、
`STORE_LISTING.md` からの派生物で原本と乖離するリスクがあるためリポジトリへは追加していない。

## 2026-09-06（Public化完了の反映と人手検証タスクの棚卸し、BL-096）

GitHubリポジトリのPublic化（BL-085）が完了したため、`docs/records/managed/BACKLOG.md` へ反映した。
あわせて、Google Play Consoleでの作業が進んだことで記述が実態と合わなくなった人手検証タスクを
更新し、完了済みタスクを指したままの依存を整理した。

- BL-085（Public化）を完了として削除した。Public化・Description/Topics・Issues有効化・
  Ruleset（`protect-main`、承認数0）・Code security（Secret scanning / Push protection /
  Dependabot / 非公開脆弱性報告）・Actionsのフォークワークフロー承認設定・Security policyの認識は
  すべて完了。fork抑止は個人アカウントのPublicリポジトリではGitHubが設定を提供しておらず
  不可能であることを確認し、`CONTRIBUTING.md`・PRテンプレートでの明示と、届いたPRをクローズする
  運用で対応する（記述は整備済みのため追加の変更は不要だった）。
- BL-085の残件だった初回リリースタグ v0.9.0 とGitHub Releasesの作成をBL-098として分離した。
  配信した成果物とタグを対応させるため、BL-097の完了を待って実施する。
- BL-086（プライバシーポリシーの公開URL確定）へ、Public化により
  `https://github.com/filderschoice/sesami-wear/blob/main/docs/store/PRIVACY_POLICY.md` が
  HTTP 200で到達可能であること、GitHub Pagesは不要と判断したこと、Play Consoleへ登録済みで
  あることを追記した。
- BL-033（データ安全性の申告）へ、実装確認の結果に基づく申告方針を記録した。apikeyを
  「個人情報 > ユーザーID」、uuidを「デバイスIDまたはその他のID」として収集・共有の両方で申告し、
  secretKeyはGoogleの「収集」の定義（端末外への送信）に該当しないため申告対象外とする。
- BL-034（Play Consoleへの登録）へ、アプリ新規作成・ストア掲載情報・アプリのコンテンツが
  完了済みであることを記録し、残るトラックへのアップロードとテスター登録はBL-097で扱う旨を
  明記した。
- 完了済みで既に削除されたタスク（BL-029 / BL-030 / BL-081 / BL-085）を指していた依存を整理した。

## 2026-09-06（人手検証タスクの代替可否の評価と検証結果の記録）

ユーザーの指示により、`区分: 人手検証` のタスクについてClaudeの機能で代替できる範囲を評価し、
実施できた検証の結果と、代替できない項目の理由を `docs/records/managed/BACKLOG.md` へ記録した。

- BL-097へ、adb経由で代替実施した検証の結果を記録した。各デバイスへ正しい成果物が配信されること、
  自動プッシュインストール、ランチャー登録Activityの数、Complicationの表示とデバイス変更、
  タイルの操作ラベルとチップの表示、スマートフォンのシステムバーの視認性、施錠・解錠・混在の
  各状態のタイル表示と解錠確認画面まで確認できている。代替できない項目として、Play Consoleへの
  アップロードとテスター登録（ブラウザ専用の操作でPlay Developer APIの認証情報も持たない）、
  ハプティクスの体感（adbで取得できない）、施錠・解錠の実行（可能だが物理的な錠を操作するため
  都度ユーザーの承認が必要）を明記した。
- BL-099へ、Tile・Complication・デバイス選択画面がtargetSdk 36環境で表示崩れなく描画されることを
  代替検証で確認済みと記録した。残りはリリースビルドでの再確認のみで、デバッグビルドとの
  レイアウト差はないため優先度は低いと判断している。
- BL-098へ、自律ループ実行モードでは`git push`が禁止されており（guardrails セクション12.2）、
  タグをリモートへ反映できないためGitHub Releasesも作成できず、ユーザーによる実施が必須である旨を
  根拠として記録した。
- BL-086 / BL-033 / BL-034へ、Play Consoleがブラウザ専用の操作であるため代替実施できないことと、
  その前段（公開URLの到達性確認、申告根拠となる実装調査、署名付きAABのビルドと検証）は
  代替実施済みであることを記録した。

## 2026-09-06（実機検証の完了に伴う人手検証タスクの整理）

Google Playの内部テストで配信したリリースビルド（mobile: versionCode 4 / wear: versionCode 1002）を
実機へ導入して検証を完了したため、`docs/records/managed/BACKLOG.md` から完了タスクを削除した。

- BL-097（2成果物・2トラック構成でのPlay配信の実機確認）を完了として削除した。各デバイスへ
  正しい成果物が配信されること（スマホ=versionCode 4 / ウォッチ=versionCode 1002、いずれも
  installerPackageName=com.android.vending）、スマホへの導入のみでウォッチへ自動プッシュ
  インストールされること、ランチャー登録Activityが各端末1件ずつであること、タイルとコンプリ
  ケーションの表示、スマートフォンのシステムバーの視認性をClaudeがadb経由で確認した。
  施錠・解錠の実行と振動による成否通知はユーザーが実機で確認した。
- BL-099（targetSdk 36への引き上げによる挙動変化の確認）を完了として削除した。Tile・
  Complication・各画面のいずれも表示崩れがないことを確認済み。
- BL-034（Play Consoleへのアプリ登録とテスタートラックへのアップロード）を完了として削除した。
  テスターがGoogle Play経由でインストールできることを実機で確認済み。
- BL-098（v0.9.0タグとGitHub Releases）の依存からBL-097を外した。実施可能な状態になっている。

データ安全性の申告（BL-033 / BL-086）は、ユーザーが申告済みだが内容に確信が持てないとのため、
申告内容が実装と整合しているかを確認したうえで判断する。未完了のまま残している。

## 2026-09-07（データ安全性の申告内容の検証、BL-033 / BL-086）

Play Consoleのデータ セーフティ申告の内容をユーザーが提示した画面と照合し、実装と整合していることを
確認したため、`docs/records/managed/BACKLOG.md` から完了タスクを削除した。

- BL-033（データ安全性の申告）とBL-086（プライバシーポリシーの公開URL登録）を完了として削除した。
  申告内容は「個人情報 > ユーザーID」（`apikey`）と「デバイスIDまたはその他のID」（Sesameデバイスの
  `uuid`）の2件のみで、いずれも収集・共有の両方・目的はアプリの機能のみ。`secretKey` が認証情報等
  として誤って申告されていないこと、転送中の暗号化が「はい」、削除リクエストが「いいえ」、
  プライバシーポリシーURLが登録済みであることを確認した。
- `docs/store/README.md` へ「データ安全性の申告内容」セクションを追加した。再申告や内容変更の際に
  実装との整合を再確認できるよう、設問ごとの回答と、`secretKey` を申告対象外とする理由
  （端末内での署名計算にのみ使用され端末外へ送信されないためGoogleの「収集」の定義に該当しない）を
  リポジトリ側の一次情報として残す。あわせて広告ID（`AD_ID`）を使用していないことも記録した。
- `docs/records/managed/DESIGN.md` のストア掲載情報の記述を、申告完了後の状態へ更新した。

これにより、`BACKLOG.md` の残タスクはBL-098（v0.9.0タグとGitHub Releasesの作成）のみとなった。
本タスクは `git push` を伴うためユーザーによる実施が必須である。

## 2026-09-07（v0.9.0タグとGitHub Releasesの公開、BL-098）

初回リリースタグ `v0.9.0` の作成とGitHub Releasesの公開が完了したため、
`docs/records/managed/BACKLOG.md` から完了タスクを削除した。

- BL-098（v0.9.0タグとGitHub Releasesの作成）を完了として削除した。タグはmainの `ca16754`
  （PR #20 のsquashマージコミット）を指しており、Releasesの本文は `docs/RELEASE_NOTES.md` の
  0.9.0の内容（新機能・既知の問題）に、secretKeyが端末外へ出ないことの説明と利用者向け
  ドキュメントへのリンクを加えたものとした。一般公開前かつ0.9.0であるためPre-releaseとして
  公開している。Play Console向けの「ストア掲載用の要約」はPlay Consoleの入力欄専用のため
  転記していない。
- BL-098の任意項目だった「`v*` タグを対象としたRulesetによる削除・更新の制限」を、BL-105として
  独立したタスクへ切り出した。リポジトリ設定の変更は作業ツリー外への影響を伴うため、自律ループ
  実行モードでは実行せず `状態: 要確認` としてユーザーの承認を待つ。
- `docs/store/README.md` の関連ドキュメント欄を、人手検証タスクがすべて完了した状態へ更新した。
- `docs/RELEASE_NOTES.md` の見出しは `0.9.0（未リリース・内部テスト配信中）` のまま維持した。
  同ファイルはアプリ利用者向けであり、利用者にとっての入手経路であるGoogle Playでの一般公開が
  まだ行われていないためである。

これにより、`BACKLOG.md` の未完了タスクはBL-105（`状態: 要確認`）のみとなった。

## 2026-09-07（リリースタグ保護Rulesetの追加、BL-105）

配信済み成果物とタグの対応が事後に壊れることを防ぐため、リリースタグを保護するRulesetを
GitHubへ追加した。ユーザーの承認を得たうえで `gh api` により作成している。

- Ruleset `protect-release-tags`（id: 22392023）を作成した。対象は `refs/tags/v*`、
  enforcement は `active`、bypass actors は無し。適用ルールは `deletion`（タグの削除を禁止）と
  `non_fast_forward`（強制上書きによるタグの付け替えを禁止）の2つ。既存の `protect-main`
  （branch対象、`deletion` / `non_fast_forward` / `pull_request`）と同じ考え方をタグへ適用した。
- 動作確認は設定内容の照合（対象パターン・enforcement・ルール種別・bypass actorsが空であること）
  までとした。実際に削除・強制上書きを試す検証は、Rulesetが未適用だった場合に公開済みの
  v0.9.0タグを破壊するため実施していない。
- `docs/records/managed/BACKLOG.md` からBL-105を完了として削除した。これにより未対応事項は
  すべて解消し、同ファイルは空のリストになった。

## 2026-09-07（クローズドテスト対応のタスク登録、BL-106〜BL-109）

Google Playの製品版公開には、個人用デベロッパーアカウント向けのクローズドテスト要件
（12人以上が14日間連続でオプトイン）を満たす必要があることが判明したため、対応タスクを
`docs/records/managed/BACKLOG.md` へ登録した。

- BL-106（クローズドテストの実施と製品版アクセス申請、人手検証）を登録した。テスター管理は
  メールアドレスのリストではなくGoogleグループ方式を採用する。参加者が自分でグループへ参加して
  オプトインする自己完結フローとし、ユーザーがメールアドレスを収集・保管しない方針とした。
- BL-107（`docs/CLOSED_TEST.md` の作成）とBL-108（X・Qiita向けの周知文作成）を登録した。
  募集の導線をBL-107のページへ一本化する。
- BL-109（デモモードの追加）を `状態: 要確認` で登録した。Sesame実機・APIキーを持たない
  テスターがアプリを操作できず、申請フォームで問われる「テスターのエンゲージメント」に
  実態を伴う回答ができない問題への対策案。実施の要否はプロダクト判断のため、募集開始前に
  ユーザーの判断を得る。
- `docs/store/PLAY_CONSOLE_STEPS.local.md`（`.gitignore` 対象のローカルメモ）へ、フェーズ8として
  クローズドテストの要件・Googleグループの推奨設定・実施手順・運用上の注意・申請フォームの
  3パート構成を記録した。あわせてスクリーンショット一覧を現状（8枚）へ更新した。

## 2026-09-10（デモモードの実装判断とバージョン方針、BL-109）

`状態: 要確認` として保留していたBL-109（デモモードの追加）について、ユーザーの承認を得て
実装した。実装内容そのものは [docs/records/managed/EXECUTE.md](docs/records/managed/EXECUTE.md)
に記録している。本ファイルには、これに伴う運用ルール・ドキュメント側の変更のみを記録する。

- `docs/RELEASE_NOTES.md` へ `0.10.0（未リリース）` を追加した。デモモードは利用者に見える機能追加で
  あるため追記が必要だが、`0.9.0` は既にタグ付け・GitHub Releases公開済みで本文を書き換えられない。
  機能追加であることからマイナーバージョンを上げる方針とした。
- `scripts/version.properties` を `VERSION_NAME=0.10.0` / `VERSION_CODE=5` /
  `WEAR_VERSION_CODE=1003` へ引き上げた。クローズドテスト（BL-106）は内部テストの
  `versionCode 4 / 1002` の昇格ではなく、この新しいビルドのアップロードから開始する。
- `.markdownlint-cli2.yaml` の `MD024`（重複見出しの禁止）を `siblings_only: true` へ緩和した。
  `docs/RELEASE_NOTES.md` はバージョンごとに「新機能」「改善」等の同名見出しを繰り返す構成
  （同ファイル「運用ルール」で規定）であり、2バージョン目の追加で必然的に違反するため。
  同一階層内での重複は引き続き検出する。`CLAUDE.md` の設定説明も追随させた。
- `docs/USER_GUIDE.md` へ「デモ（体験用）で操作を試す」を追加し、デバイス選択画面の説明
  （登録前の表示文言）を実装に合わせて修正した。
- `docs/records/managed/BACKLOG.md` からBL-109を削除し、実機での確認をBL-110（人手検証）として
  登録した。

## 2026-09-10（クローズドテストの参加手順ページ、BL-107）

X・Qiitaでのテスター募集（BL-108）からの導線先となる単一の窓口として、
[docs/CLOSED_TEST.md](docs/CLOSED_TEST.md) を新規作成した。

- 参加者が自己完結で参加からインストールまで行えるよう、Googleグループへの参加・オプトイン・
  スマートフォンとウォッチそれぞれのインストール・テスト期間中の協力依頼・退会方法を
  STEP形式で記載した。
- Sesame 5実機を持たない方も参加できることを「必要なもの」で明示し、デモ（体験用、BL-109）の
  案内を加えた。テスターの母数をSesameユーザー以外へ広げるため。
- メールアドレスの扱い（開発者は収集・保管しない、参加と退会は本人の操作で完結する、
  グループはメンバー同士でアドレスが見えない設定）を独立した節として記載した。
- GoogleグループURLとオプトインURLはPlay Console側のトラック作成（BL-106）後に確定するため、
  プレースホルダで作成し冒頭に準備中の注記を置いた。差し替えはBL-111として登録した。
- `README.md`（目的別の参照表・ディレクトリ構成・関連ドキュメント）と `docs/SUPPORT.md`
  （現在の配布状況）へ導線を追加した。`CLAUDE.md` の「ディレクトリと参照関係」および
  `.github/copilot-instructions.md` の利用者向けドキュメント一覧も同期した。
- `docs/records/managed/BACKLOG.md` からBL-107を削除した。BL-108の依存はBL-107を指していたが、
  完了により削除されたため空へ整理した。

## 2026-09-10（テスター募集の周知文の下書き、BL-108）

クローズドテストのテスター募集用に、X（旧Twitter）とQiitaへ掲載する周知文の下書きを
`docs/store/ANNOUNCEMENT_DRAFTS.local.md` として作成した。ユーザーの判断により、周知文は
リポジトリの成果物ではなく作業用の素材と位置づけ、`.gitignore` 対象の
ローカル専用メモ（`*.local.md`）として置いている。

- X用は2案（実機不要を前面に出す案と、公開制度の事情を素直に書く案）と、スレッドへぶら下げる
  補足リプライ案を用意した。いずれも `docs/CLOSED_TEST.md` へ誘導する。
- Qiita用は技術記事として構成した。Wear OS実装で実際に踏んだ落とし穴9点（スマホ用と
  ウォッチ用でAABが2つ要ること、secretKeyをウォッチへ置かない設計とData Layer APIの使い分け、
  Tilesに設定画面の仕組みが無いこと、ProtoLayoutのTextが既定1行であること、円形画面のセーフ
  エリア、Complicationが空欄になる3つの要因、設定完了時の `RESULT_OK`、タイル連打の
  デバウンス、個人デベロッパーアカウントのクローズドテスト要件）を本文とし、末尾でテスターを
  募集する構成とした。技術記事の体裁のほうが読まれやすく、Sesameユーザー以外にも届くため。
- 投稿前の必須確認としてBL-111（`docs/CLOSED_TEST.md` のプレースホルダURL差し替え）の完了を
  明記した。投稿そのものはユーザーが行う（外部への発信は自律ループ実行モードの禁止範囲、
  `rules/guardrails-unified.v1.md` セクション12.2）。クローズドテスト全体の実施はBL-106に含まれる。
- `docs/records/managed/BACKLOG.md` からBL-108を削除した。

## 2026-09-12（配布元ガードレールの取り込みとエージェント指示の再編）

配布元リポジトリ `copilot-rules`（v0.23.0）の更新を取り込み、エージェント指示を
「共通規約1ファイル + エージェント固有差分」構成へ再編した。同一の規範が `CLAUDE.md` と
`.github/copilot-instructions.md` の双方に複製されていた二重管理を構造的に解消している。
規範の内容自体は変更しておらず、正本の置き場所と重複の除去のみを行った。

- `.github/copilot-instructions.md` を**全AIエージェント共通の実行ルールの正本**へ再定義
  - 表題を「AIエージェント共通 実行ルール」へ変更し、ファイル名が GitHub の規約で固定されている
    一方で適用範囲は Copilot に限らないことを冒頭に明記した。
  - 「参照するドキュメント」表（読むタイミング付き）を追加し、本リポジトリ固有の参照先
    （`CLAUDE.md` / `README.md` / `DESIGN.md` / `BACKLOG.md`）を含めた。
  - 末尾に「Copilot 固有の差分」節を新設（git操作の全面禁止、自律ループ対象外、
    `pr.instructions.md` の自動適用）。
  - 「完了条件（Definition of Done）」を共通規約として追加した（従来は `docs/guidelines/RULE.md`
    にのみ存在し、常時読み込みされていなかった）。
- `CLAUDE.md` を Claude Code 固有の差分と本リポジトリ固有の情報のみへ縮小（34,842 → 約17,000 bytes）
  - `@import` 対象を `rules/guardrails-unified.v1.md` と `.github/copilot-instructions.md` の
    2ファイルとした。
  - 「共通規約に対する Claude Code 固有の差分」表を新設（git操作の例外、1ブランチ1目的の例外、
    優先順位1位、PR説明文の読み込み方法、記録ファイルの編集権限）。
  - 共通規約と重複していたセキュリティ要件・開発プロセス要件・品質信頼性要件・ドキュメント管理要件・
    出力要件・PR説明文の節をすべて削除した（正本は共通規約と `pr.instructions.md`）。
  - 「本リポジトリの品質ゲート定義」を表形式（ゲート / コマンド / 合否基準）へ変更し、
    `CONTRIBUTING.md`「品質ゲート」と定義が一致していなかった点を解消した
    （markdownlint と `test` タスクが `CLAUDE.md` 側に欠けていた）。記録ファイルのYAML検証を追加。
  - 段階A/段階Bの区分は、段階Aが完了済みで参照されないため削除した。
  - 「記録ファイルの権限設定」節を新設し、`.claude/settings.json` による権限の根拠を明文化した。
  - アーキテクチャ概要・処理フロー・ディレクトリ構成・よく使うコマンドは本リポジトリ固有の情報として
    保持した。
- `.claude/skills/autonomous-loop/SKILL.md` を新設し、自律ループ実行モードの**実行手順**を移設
  - 開始手順・イテレーション手順・タスク選択規則・確認質問の代替・出力要件の読み替え・完了条件・
    終了時の報告を収録。モード起動時のみ読み込まれる。
  - `CLAUDE.md` には適用条件とスキルの起動方法のみを残した（常時読み込みを約5,000 bytes 削減）。
  - 統制要件（禁止操作・停止条件・秘密情報の取り扱い）は `rules/guardrails-unified.v1.md`
    セクション12として常時読み込みされ続けるため、スキル未読込の状態でも禁止事項は有効。
  - 人手検証の対象として、本リポジトリ固有の3種類（実機検証、実資格情報を用いる疎通確認、
    Play Console上の操作）を明記した。
- `.claude/skills/docs-consistency-review/SKILL.md` を新設（配布元の汎用スキルをそのまま取り込み）
  - ドキュメントの乖離・二重管理・陳腐化した時点情報を検出して最適化するための手順。
- `CONTRIBUTING.md`
  - 「1ブランチ1目的の原則と例外」節を新設し、`BACKLOG.md` の一括対応と自律ループ実行モードの
    2例外を整理した（従来は箇条書き内に埋もれ、ループモードの例外は別節に分かれていた）。
  - 「エージェント指示ファイルの構成規約」節を新設。共通規約と固有差分の役割分担、正本が別ファイルに
    あるもの（品質ゲート定義・ループ統制・ループ実行手順・PR説明文）を表で定義した。
  - 「ドキュメント管理」へ `docs/guidelines/ADOPTION.md` と `.claude/skills/` を追加した。
- `rules/guardrails-unified.v1.md` を配布元 v0.23.0 へ同期（最終レビュー日 2026-08-18 → 2026-09-12）。
  規範内容の変更はなく、冗長表現の圧縮のみ。
- `docs/records/spec/FORMAT.md` を配布元 v0.23.0 へ同期
  - 「YAMLとしての体裁（MUST）」を追加（プレーンスカラーに「半角コロン＋半角空白」を含めない、
    ブロックスカラーでの回避方法、PowerShell一括置換によるCRLF化の禁止）。
  - `区分` の許容値6種（`不具合` / `UX改善` / `機能追加` / `性能` / `品質ゲート` / `人手検証`）と
    `担当` の許容値を表で定義した（従来は実運用で使う値が仕様書に未定義だった）。
  - `根拠` の記載契機を3種（既定値の選択、区分・優先度の変更、完了条件を満たさない項目の整理）へ拡張。
- `docs/records/managed/EXECUTE.md` の既存レコード3件を修正
  - `検証結果` の値に `tasks: 13 executed` のような「半角コロン＋半角空白」が含まれ、マーカー内が
    YAMLとして `safe_load` できない状態だった。上記 FORMAT.md の規約どおりブロックスカラー（`>-`）
    へ変更した。記録内容の削除・改変は行っていない。
- `docs/records/README.md` / `docs/guidelines/RULE.md` / `docs/guidelines/README.md` /
  `docs/guidelines/ADOPTION.md` を配布元 v0.23.0 へ同期
  - `ADOPTION.md` に「1. 導入資産一覧」（正本の表）、「1.1 `@import` について」、
    「1.2 自律ループ実行モードの採否」を新設。同一のファイル一覧が最大8回反復していた状態を解消。
  - `RULE.md` の陳腐化していた参照関係のASCIIツリーを「文書の役割分担」表へ置換。
- `README.md` の開発者向けドキュメント一覧へ `.github/copilot-instructions.md` を追加し、
  `CLAUDE.md` の説明を新構成に合わせた。

## 2026-09-12（常時読み込みコンテキストの最適化）

前項の再編に続き、セッション開始時に常時読み込むファイル（`CLAUDE.md` +
`rules/guardrails-unified.v1.md` + `.github/copilot-instructions.md`）のサイズを削減した。
`.claude/skills/docs-consistency-review/SKILL.md` の手順（機械検査 → 二重管理の判定 → 正本の寄せ方）に
従い、正本側の網羅性を機械的に確認したうえで圧縮している。規範内容と参照可能な情報に欠落はない。

計測値:

- 常時読み込み合計: 46,225 → 42,019 bytes（**-9%**。再編直後の 47,139 bytes からは -11%）
- `CLAUDE.md`: 34,842 → 17,784 bytes（**-49%**）
- `CLAUDE.md` と `.github/copilot-instructions.md` の重複行（エージェント名を正規化して比較）: 98 → 1行

変更内容:

- `CLAUDE.md`「主要な処理フロー」を5段落の散文から表（経路 / 起点→終点 / DESIGN.md の該当節）へ圧縮し、
  着手前に知る必要がある制約5点を箇条書きへ分離した（3,550 → 約2,000 bytes）。
  圧縮前に、同節が挙げる識別子60件すべてが `DESIGN.md` に記載されていることを機械的に確認している
  （未記載は「DESIGN.md」「Services」の誤検出2件のみ）。
- `CLAUDE.md`「ディレクトリと参照関係」を「参照先マップ」へ改称し、ファイルごとの個別解説から
  「知りたいこと → 参照先」の表と、設定ファイルの所在の箇条書きへ置換した（5,977 → 約2,200 bytes）。
  個別列挙はファイル追加のたびに更新が必要で陳腐化するため、正本（`README.md` /
  `CONTRIBUTING.md` / `DESIGN.md`）への参照へ寄せた。
- `CLAUDE.md`「よく使うコマンド」から、`README.md`「ビルド・実行・テスト」および `docs/INSTALL.md` と
  重複する記述を削除した（3,183 → 約1,700 bytes）。`--tests` による単一テスト実行、同一
  `applicationId` に起因するインストール先の制約、AAB2本のビルド、テスト可能な設計の指針は
  他ファイルに無いため残している。
- `CLAUDE.md` の品質ゲート定義から時点情報（「`.github/workflows/` が存在しない、2026-09-05確認」）を
  削除し、`CONTRIBUTING.md` への参照へ置換した。常時読み込みされるファイルの時点情報は必ず陳腐化するため。
- `.github/copilot-instructions.md`「参照するドキュメント」表から、`CLAUDE.md`「参照先マップ」と
  重複する3行（`README.md` / `DESIGN.md` / `BACKLOG.md`）を削除し、`CLAUDE.md` の行へ集約した。
- `README.md`「ビルド・実行・テスト」の「上記5コマンドが本リポジトリの品質ゲート（段階B）です」を修正した。
  前項で段階A/Bの区分を廃止し、品質ゲートが markdownlint を含む6項目になったことを反映していなかった。

未対応（配布元での対応が必要）:

- `rules/guardrails-unified.v1.md`（11,083 bytes）は常時読み込みの26%を占めるが、配布元
  `copilot-rules` の正本をそのまま置く資産のため本リポジトリでは圧縮しない。フォークすると
  以降の同期が破綻する。削減する場合は配布元側で実施する。

## 2026-09-12（ガードレール取り込み手順のスキル化）

配布元 `copilot-rules` からの取り込みと常時読み込みの最適化（前2項）で得た手順を、次回以降
再現できるようスキルへ落とした。グローバルスキル `guardrail-rules-sync`（汎用手順、全プロジェクト共通）と
本リポジトリの `guardrail-sync-local`（配布先プロファイル）の2層構成とし、本リポジトリ固有の判断だけを
後者へ置いている。

- `.claude/skills/guardrail-sync-local/SKILL.md` を新設（本リポジトリ固有のため配布対象外）
  - 配布元の所在（`C:\Dev\repo\copilot-rules`）と取り込み実績（v0.23.0）
  - 共通ファイルの三分類の確定値。特に `CONTRIBUTING.md` は汎用手順では「そのままコピー」に
    分類されているが、本リポジトリでは前半すべてが外部の方向けの受け付け方針であるため
    「固有改変をマージ」であることを明記した（丸ごと置換すると公開リポジトリの窓口説明が消える）
  - 配布元を採らないファイル4件（`.markdownlint-cli2.yaml` / `.github/PULL_REQUEST_TEMPLATE.md` /
    `.github/CODEOWNERS` / `.claude/settings.json`）とその理由
  - 取り込み後に必ず確認する3点（新しい記述仕様での既存記録の検証、品質ゲート定義の二重記述、
    `**/*.md` がドット配下を拾わない件）
  - 常時読み込みサイズのベースライン（2026-09-12時点）
- `CONTRIBUTING.md`「ドキュメント管理 > .claude/skills/」へ新スキルを追加し、既存2スキルには
  配布元と共有するものである旨を併記した

グローバルスキル `guardrail-rules-sync`（リポジトリ管理外、`~/.claude/skills/`）にも、本リポジトリでの
取り込みで判明した以下を反映した（本リポジトリの成果物ではないため参考記載）。

- 記述仕様に「体裁のルール」が追加された場合、取り込んだ仕様で既存レコードを必ず検証する手順
- 散文を表＋参照へ圧縮する前に、正本側の網羅性を識別子の突合で機械的に確認する手順
- 節名参照だけでなく「派生記述」（件数、廃止した概念名）も追う必要があること
- `**/*.md` と `glob('**/*.md')` がドット始まりのディレクトリを拾わないこと

常時読み込みへの影響: ルールファイル 42,019 bytes は不変。スキルの `description` 分が
2,429 → 3,230 bytes（+801）となり、合計 45,249 bytes。新スキルの `description` は
`guardrail-rules-sync`「skill description の圧縮」の指針（リポジトリ名の名乗りを削る、
本文にある内容の列挙を削る、トリガーとなる依頼の言い回しは残す）に従い 978 → 801 bytes へ整理した。

## 2026-09-13（デモモードの実機検証、BL-110）

BL-110（デモモードのPixel Watch実機確認、`区分: 人手検証`）を、Claude Code が adb 経由で実施しました。
実機検証そのものは自動品質ゲートの対象外ですが、実デバイスを操作せずに完結する検証であるため、
ユーザーの指示によりエージェントが代替実施しています。

- 検証は既存のPlay版アプリ・登録済み資格情報・文字盤設定へ影響を与えないよう、`applicationId` を
  `com.sesamiwear.mobile.demotest` へ変えた検証専用のデバッグビルドで実施した。ビルド設定の一時変更
  （`-PappIdSuffix` 対応とデバッグ用アプリ名）はコミットせず、検証後に両端末からアンインストールした。
  デモモードは「mobile側の登録済みデバイスが0台」が前提のため、実機の資格情報を消さずに前提条件を
  作るには別パッケージ化が必要だった。
- 確認できた内容は `docs/records/managed/DESIGN.md`「デモモード」の実機検証の項に記録した。
  デバイス選択画面・Tileの表示と施錠/解錠の往復・状態更新チップ・Complicationの表示と追随・
  1台登録時のデモ非提示までを確認している。
- ハプティクスは体感ではなく `dumpsys vibrator_manager` の履歴で、`SesameHapticPlayer` の
  SUCCESSパターン（`[0, 80, 40, 80]` ms）の再生完了を機械的に確認した。デモ中の無通信は、
  wear成果物の要求パーミッションに `INTERNET` が無いこととData Layer送信ログ0件で確認した。
- 検証で用いた資格情報はダミー値（uuid・apikeyは任意文字列、secretKeyは16進32桁のダミー）のみで、
  実資格情報は入力していない（`rules/guardrails-unified.v1.md` セクション12.5）。
- `docs/records/managed/BACKLOG.md` から BL-110 を削除した。コード修正を伴わないため
  `EXECUTE.md` は更新していない。
- Complicationの枠追加のみ、文字盤の長押し編集が合成入力（`input swipe` / `motionevent`）で
  反応しないためユーザーに操作を依頼した。その他の操作はすべて adb から実施している。

## 2026-09-13（入力正規化・ヘルプのメニュー化・デモ表示の修正、BL-112〜BL-115）

自律ループ実行モードで、ユーザーから指示された3件（mobileの入力欄の全角抑止、mobileヘルプへの
デモ導線追加、wearのデモモード表示の見切れ修正）を起票・対応しました。コード修正の実施記録は
`docs/records/managed/EXECUTE.md`、利用者向けの変更点は `docs/RELEASE_NOTES.md`（0.10.0）が正本です。

- `docs/records/managed/BACKLOG.md` へ BL-112（入力欄の全角抑止）・BL-113（ヘルプのメニュー化）・
  BL-114（デモ説明文の見切れ）を登録し、対応完了に伴い削除した。実機のIMEと画面サイズに依存する
  確認は BL-115（`区分: 人手検証`）として残している。
- `docs/records/managed/DESIGN.md` の「資格情報管理」「デモモード」を、
  `CredentialsInputSanitizer`・`HelpContent`・`DeviceSelectionContent` の追加に合わせて更新した。
- `docs/USER_GUIDE.md` へ、入力欄が半角のみを受け付けること、ヘルプがメニュー形式になったこと、
  デモの手順をスマートフォン側のヘルプからも辿れることを追記した（UIの表示文言への追随）。
- `docs/RELEASE_NOTES.md` の 0.10.0（未リリース）へ「改善」を追加し、ストア掲載用の要約にも
  2行を追記した。デモモード自体が未リリースのため、BL-114 は修正としては記載していない。

## 2026-09-13（BL-112〜BL-114の実機検証とデモ表示名の短縮、BL-115）

BL-115（`区分: 人手検証`）を、ユーザーの指示により Claude Code が adb 経由で代替実施しました。
検証は既存のPlay版アプリ・登録済み資格情報へ影響を与えないよう、`applicationId` を
`com.sesamiwear.mobile.demotest` へ変えた検証専用のデバッグビルドで行い、終了後に両端末から
アンインストールしています（ビルド設定の一時変更はコミットしていません）。

- 検証結果は `docs/records/managed/EXECUTE.md` と `docs/records/managed/DESIGN.md`「デモモード」へ
  記録した。`docs/records/managed/BACKLOG.md` から BL-115 を削除した。
- 検証中に、ユーザー報告の「デモモードの文字の見切れ」がデバイス選択画面ではなく **Tileの
  デバイス名チップ**（表示名「デモ（体験用）」7文字がチップ背景をはみ出す）であることが判明した。
  BL-102・BL-104と同じく文言側を短縮する方針で「デモ」へ変更し、上限を
  `SesameDemoMode.MAX_DISPLAY_NAME_CHARS` としてユニットテストで固定した。
- 表示名の変更に追随して `docs/USER_GUIDE.md`（節見出しを含む）・`docs/CLOSED_TEST.md`・
  `docs/SUPPORT.md`・`docs/RELEASE_NOTES.md` の「デモ（体験用）」を「デモ」へ更新した。
  本ファイルの過去の記録は履歴のため変更していない。
- 入力欄の全角抑止（BL-112）は、日本語IMEの変換候補から全角を確定しても半角へ正規化されることを
  実機のGboardで確認した。`adb shell input text` は全角文字を送出できないため、IMEの変換候補を
  タップする経路で検証している。
- 先に追記した3件の `EXECUTE.md` の `date` が実際の作業時刻とずれていたため修正した。

## 2026-09-13（クローズドテストの参加手順ページのURL確定、BL-111）

Googleグループ（`sesami-wear-testers@googlegroups.com`）とGoogle Play Consoleのクローズドテスト
トラックをユーザーが作成し、参加URLとオプトインURLが確定したため、`docs/CLOSED_TEST.md` の
プレースホルダを実際の値へ差し替えました。

- 冒頭の「このページは準備中です」の注記と、STEP 1の「※ URLは確定後に差し替えます」の
  但し書きを削除した。
- STEP 2のオプトインURLへ <https://play.google.com/apps/testing/com.sesamiwear.mobile> を記載した。
  スマートフォン用トラックとWear OS用トラックでURLは同一（オプトインは`applicationId`単位で
  行われ、トラック単位ではないため）。一度のオプトインで両方へ配信されることを追記した。
- STEP 1へ、参加ダイアログの設定を変更せずそのまま参加してよいこと、ダイアログの見出しに
  `Undefined parameter` と表示される場合があること（Google側の表示上の問題）、参加後に
  グループのページで「権限がありません」と表示されるのは会話を非公開にしているための正常な
  状態であることを追記した。いずれも実際の参加操作で確認した表示で、テスターが参加失敗と
  誤解するのを防ぐため。
- `docs/records/managed/BACKLOG.md` から BL-111 を削除した。コード修正を伴わないため
  `docs/records/managed/EXECUTE.md` は更新していない。

## 2026-09-13（v0.10.0のリリースタグ・GitHub Releasesを起票、BL-116）

0.10.0（デモモード、入力の半角正規化、ヘルプのメニュー化）をPlay Consoleのクローズドテスト
両トラックへアップロードし審査へ送信しましたが、リポジトリ側のリリースタグとGitHub Releasesが
未起票のままだったため、BL-116として登録しました。

- v0.9.0のBL-098と同じ扱いとし、`区分: 人手検証` / `担当: ユーザー` / `優先度: P3` で登録した。
  タグのpushはエージェントが実行できないため（`rules/guardrails-unified.v1.md` セクション12.2）。
  タグ作成とReleases本文の生成はスキル `github-release-publish` の手順に従いエージェントが行う。
- 実施の前提は、クローズドテストの両トラック（mobile: versionCode 5 / wear: versionCode 1003）が
  審査を通過し「公開中」になること。配信した成果物とタグを対応させるため。

## 2026-09-13（ドキュメントの整合性レビューと最新化、BL-117起票）

スキル `docs-consistency-review` の手順で全Markdown 31ファイルを点検し、実装・運用の実態と
乖離していた記述を更新しました。コード修正を伴わないため `docs/records/managed/EXECUTE.md` は
更新していません。

- **配布状況の記述を「内部テスト」から「クローズドテスト」へ更新**し、時点情報（「2026-09-06時点」）を
  削除した。`docs/SUPPORT.md`「現在の配布状況」を配布状況の正本と明記し、`README.md`・
  `docs/INSTALL.md` からは同節を参照する形へ変更した（時点情報を複数箇所へ持たせない）。
- **完了済みタスクを参照していた記述を修正した。** `README.md` のBL-032（Keystore生成）、
  `docs/INSTALL.md` のBL-034 / BL-038、`docs/store/STORE_LISTING.md` のBL-034、
  `docs/store/PRIVACY_POLICY.md` のBL-033、`docs/store/README.md` のBL-105は、いずれも
  `BACKLOG.md` から削除済みの項目であり、参照先に存在しない状態だった。
- **自動プッシュインストールの「未確認」表記を確認済みへ更新した**（`README.md`・`docs/INSTALL.md`・
  `docs/records/managed/DESIGN.md`）。2026-09-06にBL-097で実機確認済みで、`CHANGELOG.md` の同日の
  記録と矛盾していた。
- **利用者向けドキュメントへデモモードを反映した。** `README.md`「主な機能」と
  `docs/store/STORE_LISTING.md`「詳細な説明」に、デモ・複数台の切り替え・「全デバイス」の一括操作が
  未記載だった（`docs/USER_GUIDE.md` と `docs/CLOSED_TEST.md` は反映済み）。掲載情報の原本を更新した
  ため、Play Consoleへの転記をBL-117として起票した（審査通過後に実施）。
- `docs/RELEASE_NOTES.md` の 0.9.0 の見出しを「未リリース・内部テスト配信中」から
  リリース日（2026-09-07、v0.9.0タグとGitHub Releasesの公開日）へ変更した。本文の配布状況の説明は
  `docs/SUPPORT.md` への参照に置き換えた。
- `docs/records/managed/DESIGN.md` の「512x512 PNGは生成が困難なため未対応」を、用意済みである
  実態（`docs/store/images/play_store_icon_512.png`）へ更新した。同一文書内の別の節と矛盾していた。
- `CONTRIBUTING.md` の「`.github/workflows/` が存在しない、2026-09-05確認」から日付を削除した。
- `README.md` のプロジェクト構成へ `templates/` を追加した（`rules/` と対になる実ディレクトリ）。

検査は `npx markdownlint-cli2 "**/*.md"`（0 issues）、相対リンクとアンカーの到達性、
`BACKLOG.md` のマーカー内のYAML読み込みで確認しています。

## 2026-09-14（v0.10.0タグとGitHub Releasesの公開、BL-116）

Play Consoleのクローズドテスト両トラック（mobile: versionCode 5 / wear: versionCode 1003）が審査を
通過して「公開中」になったため、リリースタグ `v0.10.0` を作成し、GitHub Releasesを公開しました。
コード修正を伴わないため `docs/records/managed/EXECUTE.md` は更新していません。

- `docs/records/managed/BACKLOG.md` から BL-116 を削除した。タグは mainの先端ではなく、
  リリースAABのビルド元である `472c8ff`（PR #28 のマージコミット）を指している。以降のコミット
  （PR #29〜#31）はドキュメントのみの変更で、配信した成果物には含まれないため。
- Releasesの本文は `docs/RELEASE_NOTES.md` の 0.10.0 の内容（新機能・改善）に、入手方法
  （クローズドテストで配信中）、secretKeyが端末外へ出ないことの説明、クローズドテスト参加手順を
  含む利用者向けドキュメントへのリンクを加えたものとした。一般公開前かつ0.x系であるため
  v0.9.0と同じくPre-releaseとして公開している。「ストア掲載用の要約」は転記していない。
- `docs/RELEASE_NOTES.md` の 0.10.0 の見出しを「未リリース」からリリース日（2026-09-14、
  v0.10.0タグとGitHub Releasesの公開日）へ変更した。0.9.0と同じ扱い。

## 2026-09-15（アプリ名「Sesami」を造語として位置づけ）

アプリ名「Sesami Wear」の「Sesami」は、当初は「Sesame」の綴りの誤りでしたが、名称を変更せず
公式製品「Sesame」をもじった造語として据え置くと決定し、その由来をドキュメントへ明記しました。
コード修正を伴わないため `docs/records/managed/EXECUTE.md` は更新していません。

- 据え置いた理由は2点。`applicationId`（`com.sesamiwear.mobile`）はGoogle Playで変更できず、
  変更するとクローズドテスト（BL-106）を含めてやり直しになること。また、商標「Sesame」をアプリ名へ
  そのまま含めると、公式アプリとの誤認につながりGoogle Playのなりすまし・知的財産ポリシー上の
  リスクがあること（審査での扱いは未確認）。
- 由来は「Sesameの日本語読み『セサミ』のローマ字表記」と「イタリア語でsesamo（ゴマ）の複数形が
  sesamiであり、複数台対応にかけたもの」とし、非公式アプリであることを前面に置いて、公式製品と
  取り違えないよう綴りを変えているという位置づけにした。
- `README.md` 冒頭の非公式プロジェクトの注記と、`docs/store/STORE_LISTING.md`「非公式アプリについて」へ
  由来を追記した。「詳細な説明」の文字数を再計測し 1186→1356 に更新した（上限4000）。
- `docs/records/managed/DESIGN.md` の「GitHub公開対応」へ命名の経緯を、「運用制約」へ「Sesamiを
  Sesameの誤記として修正しない（CANDY HOUSE社の製品・APIを指す箇所はSesameと表記する）」を追記した。
- ストア掲載情報の原本を変更したため、`docs/records/managed/BACKLOG.md` の BL-117（Play Consoleへの
  転記）の対象へ由来の追記分を加え、文字数を更新した。

## 2026-09-15（ストア掲載情報の転記完了とテスター募集開始、BL-117・BL-106）

`docs/store/STORE_LISTING.md` の「詳細な説明」をGoogle Play Consoleのストア掲載情報へ転記し、
審査を通過して公開されたため、`docs/records/managed/BACKLOG.md` から BL-117 を削除しました。
あわせて、テスター募集を開始した BL-106 の状態を更新しました。コード修正を伴わないため
`docs/records/managed/EXECUTE.md` は更新していません。

- BL-117: 転記したのは、2026-09-13に追記した機能3行（複数台の切り替え、「全デバイス」での一括操作、
  Sesame未登録時のデモ）と、2026-09-15に追記したアプリ名「Sesami」の由来を含む「詳細な説明」全体。
  Play Consoleの入力欄はMarkdownを解釈しないため、見出しを「■」、箇条書きを「・」へ置き換え、
  段落途中の改行を詰め、プライバシーポリシーへの相対リンクをGitHubの絶対URLへ変換した（1379文字）。
  審査へ送った変更は「ストアの掲載情報 / 日本語 ja-JP / 詳しい説明を変更」の1件のみ。
- BL-106: `状態` を `未着手` から `進行中` へ更新し、0.10.0がクローズドテスト両トラックで公開中と
  なったこと（2026-09-14）と、Qiita記事とXでテスター募集を開始したこと（2026-09-15）を追記した。
  参照先の節名を、`docs/store/PLAY_CONSOLE_STEPS.local.md` の実際の見出しに合わせて修正した。

## 2026-09-16（スマートフォン用ホーム画面ウィジェットのタスク分解、BL-118〜BL-129起票）

ウォッチを持たない利用者向けに、mobile側のホーム画面ウィジェットからSesameを施錠・解錠できるようにする
機能を段階的に実装するため、タスクを分解して `docs/records/managed/BACKLOG.md` へ起票しました。
コード修正を伴わないため `docs/records/managed/EXECUTE.md` は更新していません。

- 方針は「主はwear。ウィジェットで実現できる機能はTileと大きく変えず、第1段階はシンプルにする」。
  文言・色・操作の判定をcoreへ集約し（BL-119）、ウィジェットとTileが同じロジックを参照する構成にした。
- 前提の不具合候補としてBL-118を起票した。mobile側のData Layer呼び出し（`SesameDeviceListSyncer` /
  `SesameStatusSyncer`）が例外処理なしで、Wear OSのコンパニオンアプリが無い端末ではクラッシュする
  可能性がある（再現は未確認）。
- 第1段階: BL-120（Data Layerを経由しない実行口の切り出し）→ BL-121（表示と設定）→ BL-122（タップ操作）
  → BL-123（デモモード）→ BL-124（ヘルプ・利用者向けドキュメント）→ BL-125（DESIGN.md統合）→
  BL-126（実機検証）→ BL-127（クローズドテストへの配信）。
- 第2段階の候補: BL-128（サイズ別レイアウト）、BL-129（結果フィードバックと状態の鮮度）。

## 2026-09-16（androidx.fragment の古いSDKバージョン警告への対応を起票、BL-130）

Google Play Console の「次のリリースに向けて」で、`androidx.fragment:fragment` 1.1.0 が古く、次の変更を
公開する前に 1.2.1 以降へ更新するよう案内されたため、BL-130 を起票しました。コード修正を伴わないため
`docs/records/managed/EXECUTE.md` は更新していません。

- fragment は直接使っておらず推移的依存。経路は mobile が `play-services-basement`（`play-services-wearable`
  経由）、wear が `androidx.preference` → `androidx.appcompat`（`watchface-complications-data` 経由）。
  `play-services-basement` は最新の 18.11.0 でも 1.1.0 を指定しているため、明示的な依存追加で引き上げる。
- 次の配信（BL-127）の前提になり、ウィジェットのコードと独立した小さな変更のため、BL-118〜BL-129 の
  順序へ割り込ませて先頭（P1）に置いた。BL-126（実機検証）と BL-127（配信）の依存へ BL-130 を追加し、
  BL-126 へ fragment 引き上げ後のリグレッション確認、BL-127 へ Play Console の警告解消の確認を加えた。

## 2026-09-16（Tile判定ロジックのcore移設に伴うCLAUDE.mdの追随、BL-119）

BL-119 で `wear.tile.SesameTileActions` / `SesameTileContent` を `core.display` へ移し、対象デバイスの
解決規則を `core.display.SesameDeviceTargets` へ集めたため、`CLAUDE.md` の記述を実装へ追随させました
（コード修正そのものは `docs/records/managed/EXECUTE.md` に記録）。

- 「主要な処理フロー」表の施錠/解錠コマンド送信の起点を、`SesameTileService` → `SesameActionActivity`
  （提示コマンドは `core.display.SesameTileActions`）へ修正。
- 全デバイス選択時のuuid展開の所在を `core.display.SesameDeviceTargets.targetUuids` へ修正。
- 単一テスト実行例とテスト対象の例を、移設で wear に存在しなくなった `SesameTileActionsTest` /
  `SesameTileContent` から `wear.complication.SesameComplicationContent(Test)` へ差し替え。

## 2026-09-16（ホーム画面ウィジェットの処理フローをCLAUDE.mdへ反映、BL-125）

BL-120〜BL-124 でスマートフォンのホーム画面ウィジェットと、Data Layer から切り離した mobile のコマンド実行口を
追加したため、ユーザー承認のうえ `CLAUDE.md`「主要な処理フロー」表を実装へ追随させました
（実装の詳細は `docs/records/managed/DESIGN.md`「mobileホーム画面ウィジェット」「mobile側コマンド処理」が正本）。

- 「コマンド実行（mobile）」行へ、`SesameMessageListenerService` と `SesameCommandHandler` の間に入った
  `mobile.command.SesameDeviceCommandExecutor` を追加。
- 「ホーム画面ウィジェット操作（mobile内、Data Layerを経由しない）」行を追加。
