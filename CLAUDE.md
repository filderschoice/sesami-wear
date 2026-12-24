# CLAUDE.md

Claude Code 固有の差分と、本リポジトリ固有の情報（アーキテクチャ概要・品質ゲート定義）です。
全エージェント共通規約の正本（[`.github/copilot-instructions.md`](.github/copilot-instructions.md)）と
ガードレールは下記の `@import` で同時に読み込まれます。共通規約と矛盾する場合は本ファイルを優先します。
その他の参照先と読むタイミングは、共通規約「参照するドキュメント」を参照してください。

@rules/guardrails-unified.v1.md
@.github/copilot-instructions.md

## 共通規約に対する Claude Code 固有の差分（MUST）

| 項目 | Claude Code での差分 |
| --- | --- |
| git操作 | 自律ループ実行モード中（同一セッション内の継続を含む。後述「自律ループ実行モード」）の作業ブランチへの `git add` / `git commit` のみ実行してよい。`git push` はモードを問わず常にユーザーが実行する |
| PR説明文・コードレビュー・PR作成 | `.github/instructions/pr.instructions.md` を自動適用する機構が無いため、Skill `pr-create` の手順で同ファイルを**明示的に読んでから**従う |

## リポジトリの現状とアーキテクチャ概要

### 現状

Pixel WatchからCANDY HOUSE Sesame 5（+ Hub 3）を操作するAndroid/Wear OSアプリの実装が進行中です
（`core` / `mobile` / `wear` の3モジュールGradleプロジェクトが存在し、主要機能は実装済み）。
実装済み内容・設計意図・制約は [docs/records/managed/DESIGN.md](docs/records/managed/DESIGN.md) に、
セットアップ・ビルド・実行手順は [README.md](README.md) にまとまっています。未対応事項・人手検証待ち項目は
[docs/records/managed/BACKLOG.md](docs/records/managed/BACKLOG.md) を参照してください。

実装作業を依頼された場合は、まず上記3ファイル（DESIGN.md / BACKLOG.md / README.md）で現在の実装状況を
確認してから着手してください。要件・API仕様の背景（元の依頼内容）は `PLAN.md` に残っていますが、
実装済み内容の最新版は DESIGN.md が優先します。

### モジュール構成

- `core`: `mobile` / `wear` 双方から参照する非機密の純Kotlin/JVMロジック（AES-CMAC実装、
  Sesame APIクライアント、Data Layer APIのメッセージパス定数、状態解決ロジック等）。
  Android依存コードは置かない。
- `mobile`: apikey / secretKey / uuidを保持し、AES-CMAC署名生成とSesame APIへのHTTP通信を担当する
  スマートフォン用Androidアプリ（`com.android.application`）。
- `wear`: Tile / Complicationの表示と、施錠/解錠の意図（コマンド種別のみ）をWearable Data Layer API
  （`MessageClient`）でスマホ側へ送信するWear OS用アプリ（`com.android.application`）。
  secretKeyは保持しない。

`mobile` と `wear` は同一の `applicationId`（`com.sesamiwear.mobile`）を共有する独立した2つの
applicationモジュールで、それぞれ別のAABとしてビルドします。Google Playでは1つのストア掲載
ページの中で、電話・タブレット系トラックとWear OS専用トラックへ別々に配信します（BL-090。
Googleは単一AABへWear OSをdynamic featureとして同梱する構成をサポートしていません。
詳細は DESIGN.md「Google Play配布方式」参照）。

secretKeyは機密性が高いためWatch単体には保持させず、施錠/解錠の実行は常にスマホ側で行う方針です
（詳細は DESIGN.md「アーキテクチャ方針」参照）。

### 主要な処理フロー（Wearable Data Layer API経由）

`core.SesameWearProtocol` が定義するメッセージパス定数を軸に、`mobile`/`wear`間は
`MessageClient`（コマンド送受信）と`DataClient`（状態同期）の2系統で通信します。各経路の起点・終点は
以下のとおりです。処理の詳細（引数・エラー時の挙動・画面仕様）は DESIGN.md の該当節が正本です。

| 経路 | 起点 → 終点 | DESIGN.md の該当節 |
| --- | --- | --- |
| 施錠/解錠コマンド送信（wear → mobile） | `wear.tile.SesameTileService` → `wear.action.SesameActionActivity`（提示コマンドは `core.display.SesameTileActions`）→ `wear.messaging.SesameCommandSender` → `PATH_LOCK_REQUEST` / `PATH_UNLOCK_REQUEST` | wear側コマンド送信・結果受信 |
| コマンド実行（mobile） | `mobile.messaging.SesameMessageListenerService` → `mobile.command.SesameDeviceCommandExecutor` → `SesameCommandHandler` → `core.api.SesameApiClient`（AES-CMAC署名付きPOST） | mobile側コマンド処理 |
| ホーム画面ウィジェット操作（mobile内、Data Layerを経由しない） | `mobile.widget.SesameWidget` → `WidgetCommandReceiver` → `WidgetCommandRunner` → `mobile.command.SesameDeviceCommandExecutor`（状態変化は `SesameWidgetUpdater` の再描画と DataItem 同期へ通知） | mobileホーム画面ウィジェット |
| 状態同期（mobile → wear） | `mobile.messaging.SesameStatusSyncer` → `STATUS_DATA_ITEM_PATH` の DataItem | Data Layer APIプロトコル定義 |
| 結果返送（mobile → wear） | `PATH_COMMAND_RESULT` → `wear.messaging.SesameResultListenerService` → `SesameResultHandler` → `wear.haptics.SesameHapticPlayer` | wear側コマンド送信・結果受信 |
| 状態表示（Tile/Complication） | `wear.messaging.SesameStatusSnapshotReader` → `core.SesameStatusSnapshotFactory` → Tile/Complication | Tile / Complication |

着手前に知っておく必要がある制約（詳細は DESIGN.md「複数Sesameデバイス対応方針」）:

- 本アプリは複数のSesameデバイスを扱うため、各メッセージは対象デバイスの`uuid`をペイロードへ載せる
  （`core.SesameWearProtocol.encodeDeviceUuid` / `decodeDeviceUuid`）。`ALL_DEVICES_TARGET_UUID`
  （`"__all_devices__"`）は「登録済み全デバイス」を表す特別値で、`core.display.SesameDeviceTargets.targetUuids`
  が展開した全uuidへwear側が個別に送る（mobile側は単一デバイス処理をN回受けるだけ）。
- 状態取得（`PATH_STATUS_REQUEST`）はFire-and-forget送信で結果が返らない。`STATUS_DATA_ITEM_PATH`の
  DataItem変更として非同期に届く（`wear.messaging.SesameStatusListenerService`が受けて再描画を要求する）。
- 他経路（Sesame純正アプリでの操作等）による状態変化は検知されない
  （README.md「既知の未確認事項・制約」参照）。
- mobile側は`mobile.messaging.CommandDebouncer`が同一uuidへの2秒以内の重複コマンドを無視する
  （Tile連打による多重送信・多重ハプティクスの防止）。
- Tile / Complicationの対象デバイスは、インスタンス固有のID（`tileId` / `complicationInstanceId`）ごとに
  非暗号化の`SharedPreferences`へ永続化する（機密情報を含まないため）。

### 参照先マップ

個別ファイルの内容は各正本が持ちます。ここでは「知りたいこと → 参照先」だけを示します。

| 知りたいこと | 参照先 |
| --- | --- |
| 実装済み内容・設計意図・制約（実装の正本） | `docs/records/managed/DESIGN.md` |
| 未対応事項・人手検証待ち項目 | `docs/records/managed/BACKLOG.md` |
| セットアップ・ビルド・実行・リリース手順、既知の未確認事項・制約 | `README.md` |
| 実機へのインストール手順（Wi-Fi経由のADBペア設定、`ANDROID_SERIAL`） | `docs/INSTALL.md` |
| 利用者向けの操作説明（UIの表示文言を変えたら追随させる） | `docs/USER_GUIDE.md` |
| 利用者向けの変更点・問い合わせ窓口・クローズドテストの募集終了と登録解除 | `docs/RELEASE_NOTES.md` / `docs/SUPPORT.md` / `docs/CLOSED_TEST.md` |
| Google Play掲載情報・プライバシーポリシー・アイコン | `docs/store/`（索引は `docs/store/README.md`） |
| アプリ紹介ポートフォリオ（静的な1ページ。機能・版・配信状況を変えたら追随させる） | `site/`（構成と更新方針は `site/README.md`） |
| 脆弱性報告の受付方針 | `SECURITY.md`（GitHubがSecurity policyとして参照するためルートから移動しない） |
| 開発プロセス・ブランチ規約・レビュー要件（共通規約） | `CONTRIBUTING.md` |
| 本リポジトリ固有の開発プロセス・レビュー責任者・Issue受付方針 | `CONTRIBUTING.local.md` |
| 運用ルール・ドキュメントの変更履歴 | `CHANGELOG.md` |
| 要件・API仕様の背景（原初の依頼内容） | `PLAN.md`（実装済み内容は DESIGN.md を優先する） |
| 記録ファイルの記述仕様（唯一の参照元） | `docs/records/spec/FORMAT.md` |
| 他リポジトリへの配布・導入手順 | `docs/guidelines/`、`templates/` |

設定ファイルの所在（変更時に片方だけ直す事故が起きやすい箇所）:

- detekt: `config/detekt/detekt.yml`（`MagicNumber`無効、`LongMethod`閾値60、`maxIssues: 0`）と、
  ルート `build.gradle.kts` の `subprojects` ブロック（`buildUponDefaultConfig = true`）の2箇所。
- markdownlint: `.markdownlint-cli2.yaml`（行長120、コードブロック/テーブルは対象外、MD060無効、
  MD024は`siblings_only`、`docs/**/*.local.md` は検査対象外）。
- リリースビルド: `scripts/release-build.bat` / `.ps1` と `scripts/version.properties`。
- GitHub: `.github/ISSUE_TEMPLATE/`（Issueフォームと空Issueの無効化）、
  `.github/PULL_REQUEST_TEMPLATE.md`（品質ゲート実行・資格情報混入確認のチェックリスト）。
  外部からのPull Requestは受け付けていない（`CONTRIBUTING.local.md` 参照）。

### よく使うコマンド

Gradle Wrapper経由ですべてリポジトリルートから実行します（`gradlew.bat` はWindows用）。
品質ゲートのコマンドは後述「本リポジトリの品質ゲート定義」、ビルド・実行手順の詳細は `README.md`、
実機インストール手順は `docs/INSTALL.md` が正本です。ここには、そちらに無い操作と制約だけを置きます。

単一テストクラス・メソッドのみ実行する場合は `--tests` を使います（`core` は素の `test`
タスク、`mobile`/`wear` は `testDebugUnitTest` タスクです）。

```bash
./gradlew :core:test --tests "com.sesamiwear.core.crypto.AesCmacTest"
./gradlew :mobile:testDebugUnitTest --tests "com.sesamiwear.mobile.credentials.CredentialsInputValidatorTest"
./gradlew :wear:testDebugUnitTest --tests "com.sesamiwear.wear.complication.SesameComplicationContentTest"
```

単体テストはAndroid非依存のクラス（`core`全般、`mobile.messaging.SesameCommandHandler`、
`wear.complication.SesameComplicationContent`等）に集中しており、Android依存クラス（`*Service` / `*Activity` /
Compose画面）はテスト対象外です。ロジックを追加する際は、Android依存部から切り離した純Kotlinの
クラス・objectへ置くと検証可能になります（detektの`LongMethod`/`TooManyFunctions`回避にもなります。
DESIGN.md「実装制約 > 技術制約」参照）。

`mobile` と `wear` は同一の `applicationId`（`com.sesamiwear.mobile`）を共有します（BL-090）。
**インストール先のデバイス種別に応じて実行するタスクが異なり、1台のデバイスに両方は入りません**
（後から入れた方が前のものを置き換えます）。同時接続時は `ANDROID_SERIAL` でインストール先を1台へ
固定します。リリースAABも同じ理由で2つ生成が必要です（`versionCode` は `mobile` が1始まり、
`wear` が1001始まりの独立系列。`scripts
elease-build.bat` は1回の実行で両方をビルドします）。

```bash
ANDROID_SERIAL=<スマホのデバイスID>    ./gradlew :mobile:installDebug
ANDROID_SERIAL=<ウォッチのデバイスID>  ./gradlew :wear:installDebug

./gradlew :mobile:bundleRelease   # → Play Consoleの電話・タブレット系トラックへ
./gradlew :wear:bundleRelease     # → Play ConsoleのWear OS専用トラックへ
```

## 本リポジトリの品質ゲート定義（MUST）

共通規約「品質ゲート」を本リポジトリでの具体的なコマンドと合否基準へ落とし込みます。Copilot・Claude Code など
全エージェント共通で使用する正本です。

| ゲート | 段階 | コマンド | 合否基準 |
| --- | --- | --- | --- |
| コードスタイル（ktlint） | コード | `./gradlew ktlintCheck` | 終了コード0 |
| 静的解析（detekt） | コード | `./gradlew detekt` | 終了コード0（`maxIssues: 0`） |
| Android Lint | コード | `./gradlew lintDebug` | 終了コード0 |
| 単体テスト | コード | `./gradlew testDebugUnitTest test` | 終了コード0（`core` / `mobile` / `wear` 全モジュール） |
| ビルド | コード | `./gradlew assembleDebug` | 終了コード0 |
| Markdown静的解析 | 毎回 | `npx markdownlint-cli2 "**/*.md"` | `Summary: 0 issues`、かつ出力の `Linting: N files` が `git ls-files --cached --others --exclude-standard "*.md"` の件数と一致（対象漏れの検出。`.claude/` `.github/` などドット配下も走査される） |
| 記録ファイルのYAML検証 | 毎回 | `python scripts/validate-records.py`（PyYAMLが必要） | 終了コード0（検査内容はスクリプトのdocstring、体裁の正本は `docs/records/spec/FORMAT.md`） |
| 秘密情報スキャン | 毎回 | ステージ済みの変更がある場面（コミット前）は `git add` の後に `python scripts/scan-secrets.py --require-changes`、ステージしない場面（対話実行・Copilot など）は `python scripts/scan-secrets.py --include-unstaged`、PR作成前・ループの最後は `python scripts/scan-secrets.py --range main...HEAD --require-changes`（標準ライブラリのみ。未コミットの変更とコミット範囲の両方を確かめるときは2回に分けて実行する。ファイルの削除だけをコミットする場面は検査対象が空になるため `--require-changes` を外す） | 終了コード0（検出時は値を出さずにファイル・行・規則名を表示し1。`--require-changes` 付きで検査対象が空のとき、git の実行に失敗したときは2） |
| 脆弱性チェック | - | (未導入) | Gradleの依存脆弱性スキャン（`dependencyCheck` 等）は未導入。導入した場合は本節を更新する。GitHubのDependabot（脆弱性アラート・セキュリティ更新）は有効だが、依存関係グラフがGradleの依存を読めておらず（SBOMにリポジトリ自身の1件のみ。2026-11-15確認）、アラートもPRも発生しない。アラート0件を「脆弱性なし」と読まない。dependency submission のワークフローを足す場合はCI/CD定義の追加として人が判断する |

- 上記コマンドを変更・追加した場合は本セクションを更新する（`CONTRIBUTING.local.md`「品質ゲート」と
  `README.md` は本節を参照しており、コマンドを複製しない。複製を見つけたら本節へ寄せる）
- 段階: `毎回` は自律ループの全イテレーションで実行する。`コード` は `core` / `mobile` / `wear` 配下または
  Gradle設定を変更したイテレーションで追加して実行する。自律ループの最後とPR作成前は、段階によらず
  最後のコミットの状態で全ゲートを実行する（Skill `autonomous-loop`・`pr-create`）
- 対話実行での変更の種類ごとの適用（PRのチェックリストで実行済みとしてよい範囲）: `コード` 段階の5ゲートは
  上記の変更をした場合、Markdown静的解析は `.md` を変更した場合、記録ファイルのYAML検証は
  `docs/records/managed/` を変更した場合に実行する。秘密情報スキャンは変更の種類によらず実行する
- 秘密情報スキャンは差分の追加行だけを見る。テストのダミー値やヘッダ名の定数でも資格情報らしいキーへの
  リテラル代入は検出されるため、検出されたら値を定数・外部から読む形へ書き換えて通す（スクリプトへ
  除外指定を足すことは統制の緩和として扱い、独断で行わない）
- ktlintの違反は `./gradlew ktlintFormat` で自動修正できる（品質ゲートには含めない）
- 本リポジトリにCIはなく、上記コマンドのローカル実行が唯一の品質ゲート
  （補足は `CONTRIBUTING.local.md`「品質ゲート」参照）
- Wear OS実機（Pixel Watch）およびSesame実機を伴う検証、実資格情報（apikey / secretKey）を用いる
  疎通確認は自動実行の対象外とし、`BACKLOG.md` へ `区分: 人手検証` として記録する。自動品質ゲートの
  合否判定からは除外する
- 人手検証は、**実機へのデバッグ版インストールと検証手順書の作成までを Claude Code が行い、検証の操作は
  ユーザーが行う**（Skill `release-verification-prep`）。手順書は次のリリースごとの
  `docs/verification/VERIFICATION-<バージョン>.local.md`（Git管理外）へBLごとの節として集め、
  そのリリースがGoogle Playの両トラックで公開中になった時点で削除する。
  実機がつながらないときも、エミュレータの用意より先に adb での実機接続を試す
- Claude Code が adb 経由でUIを操作して検証するのは、ユーザーが明示的に求めた場合だけ
  （手順は Skill `realmachine-verification`、接続そのものの定石は Skill `adb-device-connection`）。
  そのときは、デモモード・ダミー資格情報・モックAPI（`-PsesameApiBaseUrl`）で代替できる範囲を検証し、
  実資格情報と実Sesameデバイスを要する範囲だけを人手検証として残す

## 検証コストの抑制（MUST）

実機・エミュレータでの検証は、エージェントの利用量（トークン）を最も消費する作業です。
**スクリーンショットは会話の履歴に残り、以降のすべてのやり取りで再送される**ため、1枚の重さが
後続のターンぶん積み上がります。次の3点を守ってください。

- スクリーンショットは**切り出し・縮小してから読む**（フル解像度のまま読まない）
- 保存値・ログ・`dumpsys`で確認できることは**テキストで確認する**（画像の1/10以下で済む）
- `logcat` は**必ず `-s <TAG>` で絞る**。`dumpsys` は `grep` のうえ `cut -c1-200` で桁を切る
  （`dumpsys connectivity` は1行で1,000トークンを超える）
- スマートフォンは**USB接続を最初に依頼する**。Wi-Fiデバッグの切断1回は、再接続ではなく
  ユーザーとの往復1回ぶんのコストになる
- 実装と検証は**セッションを分ける**（検証を始める前に `/clear`）

手順の正本は Skill `verification-cost-control`（対象プロジェクトを問わない汎用）で、
本リポジトリ固有の要点は Skill `realmachine-verification` 第8節にあります。
**検証に着手する前に前者を読んでください。**

## 記録ファイルの権限設定（MUST）

`docs/records/managed/` 配下の3ファイルは、`.claude/settings.json` の `permissions.allow` により権限プロンプト
なしで編集できます（人手編集を前提とせず、妥当性はコミット前の差分確認と `FORMAT.md` 準拠で担保するため）。
ルールファイル（`CLAUDE.md` / `rules/` / `CONTRIBUTING.md` / `CONTRIBUTING.local.md`）・`.github/` 配下・
`docs/records/spec/FORMAT.md` の編集は確認を挟みます。

3ファイルを編集すると、`.claude/settings.json` の `hooks` に登録した PostToolUse フック
（`.claude/hooks/validate-records-after-edit.py`）が `scripts/validate-records.py` を実行します。検証に失敗したと
伝えられたら、一連の編集を終えた時点で `FORMAT.md` に沿って直します（フックは編集を取り消しません）。
`permissions.allow` には記録ファイルのほか `core/` `mobile/` `wear/` `scripts/` 配下と `CHANGELOG.md` /
`README.md` の編集も含めています。配布元はフックが実行するスクリプトを確認なしで書き換えられないよう
`scripts/` の許可を外していますが、本リポジトリはユーザー判断で残しています（2026-11-14）。

## 自律ループ実行モード（Loop Engineering）

人の応答を待たずに複数イテレーションを連続実行する、Claude Code 固有の運用モードです（Copilot は対象外）。

- **適用条件（MUST）**: ユーザーが開始を明示的に指示していること。指示されたスコープ内でのみ有効で、
  ループ終了と同時に通常の対話モードへ戻る。満たさない場合は `git add` / `git commit` を実行してはならない
- **継続の扱い（MUST）**: ループで始めた作業の**同一セッション内の追加依頼**（実機検証結果の反映・補正・
  関連する追加対応・BACKLOGの起票など）は、ループの継続とみなす。作業ブランチへの `git add` / `git commit` を
  実行してよい（品質ゲート・記録更新・秘密情報の確認は従来どおり）。**新しいセッションでは継続とみなさない**
  （改めて開始の指示が要る）。`git push` とPRの作成・更新・マージは継続中でも行わない（禁止範囲は変わらない）
- **起動方法（MUST）**: Skill `autonomous-loop` を起動し、その手順に従う。手順を記憶や推測で代用しない
- 統制要件（禁止操作・停止条件・秘密情報の取り扱い。サブエージェントへの委任時は 12.7）は常時読み込みの
  `rules/guardrails-unified.v1.md` セクション12、ブランチ・コミット規約は `CONTRIBUTING.md` の同名節が正本

## 保守

共通規約の変更は `.github/copilot-instructions.md` へ、Claude Code 固有の変更と本リポジトリ固有の情報は
本ファイルへ反映します（役割分担の正本は `CONTRIBUTING.md`「エージェント指示ファイルの構成規約」）。
ガードレール一式の配布元は `C:\Dev\repo\play\copilot-rules` で、追従判断は同リポジトリの `CHANGELOG.md` を
参照します。
