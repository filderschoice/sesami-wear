# Sesami Wear

Pixel WatchなどのWear OSスマートウォッチから、CANDY HOUSEのSesameシリーズのスマートロックを操作するAndroid /
Wear OSアプリです（機種別の動作確認状況は[USER_GUIDE.md](docs/USER_GUIDE.md)「動作確認の状況」参照）。タイルから施錠・解錠でき、ウォッチフェイスのコンプリケーションに
施錠状態を表示できます。0.11.0以降は、スマートフォンのホーム画面ウィジェットからも施錠・解錠できます。

> **本アプリは個人による非公式プロジェクトです。** CANDY HOUSE株式会社とは提携・協力関係にありません。
> 「CANDY HOUSE」「Sesame」は同社の商標または登録商標です。公開されているSesame APIを利用して
> 実装していますが、CANDY HOUSE社による動作保証・サポート対象外です。
>
> アプリ名の「Sesami」は、公式製品の「Sesame」をもじった造語です。公式製品と取り違えないよう、
> 綴りをあえて変えています。Sesameの日本語読み「セサミ」をローマ字にしたもので、イタリア語で
> sesamo（ゴマ）の複数形が sesami であることから、複数台のSesameをまとめて扱えるアプリという
> 意味も込めています。

## 主な機能

- タイルから施錠・解錠を実行。0.17.0以降はタップすると施錠・解錠を選ぶ画面が開き、解錠はその画面で「解錠」を
  押したときだけ実行（0.16.0以前は、施錠はワンタップ、解錠は誤操作防止の確認画面付き）
- 操作専用タイル「Sesami 操作パネル」で、全台と台ごとの施錠・解錠（0.17.0以降）
- 成功／失敗を振動パターンで区別して通知（ホーム画面ウィジェットからの操作は0.12.0以降）
- ウォッチフェイスのコンプリケーションへ施錠状態を表示
- 複数台のSesameを登録し、タイル・コンプリケーションごとに対象を切り替え
- 2台以上を登録している場合、「全デバイス」での一括操作
- スマートフォン未接続時はタイル上に明示して誤操作を防止
- Sesameを登録していない状態では、実際の鍵を操作しない「デモ」で操作感を確認可能
- スマートフォンのホーム画面ウィジェットから、タイルと同じ表示・操作で施錠・解錠（0.11.0以降。
  ウォッチが無くても利用可能）。ホーム画面の1マスまで縮小可能（0.12.0以降。0.13.0〜0.14.1は横2マスまで）
- 状態を最後に取得した時刻を「3分前」「9/17」「未取得」のように表示（0.12.0以降。ホーム画面ウィジェットは
  「9/18 12:05」のような日時、0.14.3以降）。状態の自動取得は
  行わず、施錠/解錠の成功時と、「更新」をタップしたときだけ更新する（0.13.0以前はデバイス名のタップ）
- 取得・操作に失敗した理由を「認証エラー」「通信エラー」として表示（0.12.0以降）。失敗しても
  それまでに分かっていた施錠状態は残す
- スマートフォンアプリの資格情報設定画面に、今月のAPI呼び出し回数の目安を表示（0.12.0以降）
- スマートフォンのクイック設定パネルの「Sesame」タイルと、アプリアイコンの長押しメニュー（全施錠・状態を更新）
  から操作（0.14.3以降）
- 電池残量が20%を下回ったとき、および解錠したまま設定時間がたったとき（既定オフ）にスマートフォンへ通知
  （0.14.3以降）
- Bluetoothで直接回す「ダイヤル操作」（スマートフォンのみ。Bluetoothで届かないときは操作しない、0.14.3以降）
- Bluetoothで届いているかをレーダー表示で確かめる「接続確認」（スマートフォンとウォッチ、0.16.0以降）
- スマートフォンアプリの主画面のカードから施錠・解錠（「鍵を操作」）と、ダイヤル操作・接続確認（「Bluetooth」）（0.17.0以降）
- インターネット経由の施錠・解錠が実際に届いたかを、送信の数秒後に1回確かめる「送信後の状態確認」（既定オフ、0.17.0以降）
- 施錠・解錠・状態取得の直近50件を「操作履歴（診断ログ）」で確認・共有（0.13.0以降。0.17.0以降は通信の詳細も含む）

secretKeyは機密性が高いためウォッチ単体には保持させず、施錠/解錠の実行は常にスマートフォン側で
行う設計です。

## アプリを使う方へ

**Google Play で公開中です。** [Google Play の掲載ページ](https://play.google.com/store/apps/details?id=com.sesamiwear.mobile)
からインストールできます（ウォッチ側にも別途インストールが必要です）。最新の配布状況は
[docs/SUPPORT.md](docs/SUPPORT.md)「現在の配布状況」が正本です。

| 目的 | 参照先 |
| --- | --- |
| 使い方を知りたい（初期設定・タイル・操作） | [docs/USER_GUIDE.md](docs/USER_GUIDE.md) |
| インストールしたい | [docs/INSTALL.md](docs/INSTALL.md) |
| 更新内容を確認したい | [docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md) |
| 不具合を報告したい・質問したい | [docs/SUPPORT.md](docs/SUPPORT.md) |
| 収集する情報を知りたい | [docs/store/PRIVACY_POLICY.md](docs/store/PRIVACY_POLICY.md) |
| アプリの紹介ページを見たい | <https://filderschoice.github.io/sesami-wear/>（原本は [site/](site/)） |
| 脆弱性を報告したい | [SECURITY.md](SECURITY.md) |

---

以降は開発者向けの情報です。

## アーキテクチャ概要

スマートフォン向けAndroid application（`mobile`）、Wear OS向けAndroid application（`wear`）、
両者が参照する純Kotlin/JVMライブラリ（`core`）の3モジュール構成です。`mobile`と`wear`は同一の
`applicationId`（`com.sesamiwear.mobile`）を共有しつつ、**それぞれ独立したAndroid App Bundle**
としてビルドされ、Google Playでは1つのストア掲載ページの中で別々のトラックへ配信されます
（[docs/records/managed/DESIGN.md](docs/records/managed/DESIGN.md) 参照）。

- `mobile`: apikey / secretKey / uuidを保持し、AES-CMAC署名生成とSesame APIへのHTTP通信を担当する。
- `wear`: Tile / Complicationの表示と、施錠/解錠の意図（コマンド種別のみ）をWearable Data Layer API
  （`MessageClient`）でスマホ側へ送信する。secretKeyは保持しない。
- `core`: `mobile` / `wear` 双方から参照する非機密のロジック（AES-CMAC実装、APIクライアント、
  Data Layer APIのメッセージパス定数、状態解決ロジック等）を配置する。Android依存コードは置かない。

## 前提環境

- JDK 17
- Android SDK（compileSdk / targetSdk 36、build-tools 36.0.0）
- Gradle 8.13（リポジトリ同梱のGradle Wrapperを使用するため別途インストール不要）

## セットアップ手順

### 1. Sesame APIの資格情報を取得する

施錠/解錠・状態取得には次の3点が必要です。いずれも biz.candyhouse.co（SESAME Biz 開発者ページ）
で確認・発行できます（[PLAN.md](PLAN.md) の「API仕様」にも記述がありますが、同ファイルは初回依頼時点の
メモであり取得元の記載が古いため、本セクションが最新です）。

- `uuid`（sesame2_uuid）: 対象Sesameデバイスの識別子
- `apikey`: x-api-key
- `secretKey`: 施錠/解錠コマンドの署名（AES-CMAC）に使う16進数32文字（16バイト）の鍵

### 2. アプリへ資格情報を設定する

`mobile` アプリを起動すると設定画面（`CredentialsSettingsScreen`）が表示されるので、上記3点を入力して
保存してください。資格情報は `androidx.security.crypto` の `EncryptedSharedPreferences` で暗号化保存され、
ログへは出力されません。利用者向けの詳細な操作手順は [docs/USER_GUIDE.md](docs/USER_GUIDE.md) に
記載しています。

## ビルド・実行・テスト

すべてリポジトリルートでGradle Wrapper経由で実行します（`gradlew.bat` はWindows用）。

```bash
# プロジェクト構成の確認
./gradlew tasks

# コードスタイル（ktlint）
./gradlew ktlintCheck
# 違反を自動修正する場合
./gradlew ktlintFormat

# 静的解析（detekt）
./gradlew detekt

# Android Lint
./gradlew lintDebug

# 単体テスト（core / mobile / wear 全モジュール）
./gradlew testDebugUnitTest test

# デバッグAPKのビルド
./gradlew assembleDebug
```

上記のうち `ktlintCheck` / `detekt` / `lintDebug` / `testDebugUnitTest test` / `assembleDebug` と、
次のコマンドを合わせたものが本リポジトリの品質ゲートです。コマンドと合否基準の正本は
[CLAUDE.md](CLAUDE.md)「本リポジトリの品質ゲート定義」で、ローカル実行の補足は
[CONTRIBUTING.local.md](CONTRIBUTING.local.md) を参照してください。

```bash
npx markdownlint-cli2 "**/*.md"
python scripts/validate-records.py
python scripts/scan-secrets.py --include-unstaged
```

`validate-records.py` は `docs/records/managed/` 配下の記録ファイルがYAMLとして読み込めることを
確認します（PyYAMLが必要）。`scan-secrets.py` は差分の追加行に資格情報らしい値が混入していないかを
検査します（標準ライブラリのみ。コミット前・PR作成前の使い分けは CLAUDE.md の同節を参照）。

### 撮影モード（デバッグ版のみ）

掲載スクリーンショットを撮るために、ウォッチ・ホーム画面ウィジェット・カード一覧へ撮影用のデバイスと
状態を出すモードです。デバッグ版（`Sesami Wear (debug)`）のスマートフォンアプリの設定画面
（歯車「⚙」）の「撮影モード」から開きます。リリース版には含まれません。

1. 撮影モードの画面で「見本の3台に置き換える」を押し、スイッチをオンにする
2. デバイスごとに施錠状態・電池残量・経路・直近の失敗・最終取得時刻を選ぶ（ウォッチとウィジェットへすぐ反映される）
3. ウォッチのTileは撮影用デバイス（または「全デバイス」）へ設定し直す
   - アプリ内の画面（主画面・設定画面等）を撮るときは「目印を10分隠す」を押す。主画面の「📷 撮影モード」と
     設定画面の「撮影モード」が10分間出なくなり、10分たつと自動で戻る（撮影モードはオンのまま）
4. 撮り終えたらスイッチをオフにする（実物の一覧と状態がウォッチへ同期し直される）

オンの間は施錠/解錠してもSesame Web APIもBluetoothも使わず、実物のセサミは動きません。
登録済みの資格情報と実物の状態は読み書きしません。撮影用デバイスはオンの間にカード一覧から
追加・編集・削除でき、APIキー・秘密鍵はダミー値に置き換えて保存されます。
設計は [DESIGN.md](docs/records/managed/DESIGN.md)「撮影モード（デバッグ版限定）」を参照してください。

## リリースビルド・Google Play公開

Google Play（限定公開含む）へ提出する署名付きビルドの署名情報は、リポジトリ外の
`%USERPROFILE%\.secrets\android\sesami-wear.xml` に暗号化して保存します。初回に一度だけ登録します。

```powershell
pwsh -NoProfile -File scripts/register-signing-secrets.ps1
```

- `local.properties` に `RELEASE_STORE_FILE` / `RELEASE_STORE_PASSWORD` / `RELEASE_KEY_ALIAS` /
  `RELEASE_KEY_PASSWORD` があれば取り込み、無ければ入力を求めます。上書きは `-Force` を付けます。
- 暗号化はWindowsのDPAPIで、復号できるのは同じPCの同じユーザーだけです。同じユーザーで動くプログラムは
  復号できます。PCの再セットアップに備え、原本はパスワードマネージャーにも保管します。
- 署名付きビルドを確認したら、`local.properties` の上記4項目を削除します（登録スクリプトは削除しません）。
- `scripts\release-build.bat` は、登録した値をGradleの実行中だけ環境変数
  `ORG_GRADLE_PROJECT_RELEASE_*` で渡します。どちらにも署名情報が無いときは失敗します。

Keystore自体は以下のコマンドで生成できます（秘密鍵の生成のため、自律ループ実行モードの対象外・
人手作業です。本リポジトリで使用するKeystoreは作成済みです）。

```bash
keytool -genkeypair -v -keystore release-keystore.jks -alias <key aliasの名前> \
  -keyalg RSA -keysize 2048 -validity 10000
```

生成したKeystoreファイルは、パスワードマネージャー等の安全な場所に保管し、**絶対にリポジトリへ
コミットしないでください**。署名情報が未登録でも、`assembleDebug`等の通常のビルドには影響しません。

署名済みのAAB（Android App Bundle、Google Play提出用）は以下でビルドします。スマートフォン用と
ウォッチ用で別々のAABが必要です。署名付きでビルドするには後述の`scripts\release-build.bat`を使います。
次のタスクを直接実行した場合、署名情報が渡らないためAABは署名されません。

```bash
./gradlew :mobile:bundleRelease   # スマートフォン用
./gradlew :wear:bundleRelease     # Wear OS用
```

| 成果物 | 出力先 | Play Consoleでのアップロード先 |
| --- | --- | --- |
| スマートフォン用 | `mobile/build/outputs/bundle/release/mobile-release.aab` | 電話・タブレット系のトラック |
| Wear OS用 | `wear/build/outputs/bundle/release/wear-release.aab` | **Wear OS専用トラック** |

### バージョン管理付きの簡易リリースビルド（`scripts/release-build.bat`）

`versionCode`/`versionName`の管理を含めてリリースビルドを簡易に行うバッチファイルを用意しています。
現在のバージョンは`scripts/version.properties`に記録され、ビルド成功時のみ更新されます。

```bat
rem versionCodeを1インクリメントしてビルドする（versionNameは維持）
scripts\release-build.bat

rem versionCode/versionNameを固定値で指定してビルドする（インクリメントしない）
scripts\release-build.bat -VersionCode 10 -VersionName 1.1.0
```

`pwsh`（PowerShell 7）が利用可能な場合はそちらを優先して実行します（無い場合はWindows PowerShellへ
フォールバックします）。ビルドが失敗した場合、`scripts/version.properties`は更新されません。
`-PappVersionCode`/`-PappVersionName`のGradleプロパティで`mobile`の`versionCode`/`versionName`を
上書きしており（`wear`は`mobile`から継承するため個別指定不要）、通常の`./gradlew assembleDebug`等
には影響しません。

**ビルドが「システム リソースが不足しているため、要求されたサービスを完了できません」
（`java.io.IOException`、`Gradle build daemon disappeared unexpectedly`）で失敗する場合**は、
PCの空きメモリ不足でR8（`minifyReleaseWithR8`）の並列実行中にGradleデーモンが落ちています
（空きメモリ約1.7GB／搭載8GBで再現。`mobile`と`wear`のR8が同時に走ると足りなくなります）。
並列実行を止めて再実行してください。失敗時は`scripts/version.properties`が更新されないため、
同じコマンドをそのまま再実行できます。

```bat
set GRADLE_OPTS=-Dorg.gradle.parallel=false -Dorg.gradle.workers.max=1
scripts\release-build.bat -VersionName 0.14.1
```

ほかのアプリを閉じて空きメモリを増やすと、並列のままでも通ることがあります。
ビルドは数分かかるため、エージェントから実行するときはバックグラウンド実行にします
（フォアグラウンドの120秒制限に当たります）。成功後は`version.properties`の更新と、
両AABの署名（`keytool -printcert -jarfile <aab>`のSHA256が一致すること）を確認します。

リリース時は、利用者向けの変更点を [docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md) へ追記してください
（Google Play Consoleの「このリリースの新機能」欄への転記元になります）。

`mobile`と`wear`は同一の`applicationId`を共有し、Google Playでは1つのストア掲載ページの中で
別々のトラック（電話・タブレット系トラックとWear OS専用トラック）へ配信します。Googleは
単一のApp BundleへWear OSアプリをdynamic featureとして同梱する構成をサポートしておらず、
Wear OS向けリリースは専用トラックでの公開が必須です（詳細は
[docs/records/managed/DESIGN.md](docs/records/managed/DESIGN.md) の「Google Play配布方式」を参照）。
`versionCode`は全フォームファクタで一意である必要があるため、`mobile`は1始まり、`wear`は
1001始まりの独立した系列で管理します（`scripts/version.properties`）。

Play Console提出用のストア掲載情報・プライバシーポリシーのドラフトは
[docs/store/](docs/store/) 配下で管理しています。

リリースで機能・版・画面が変わった場合は、アプリ紹介ページ（[site/](site/)）も更新し、`main` へマージした後に
`git subtree push --prefix site origin gh-pages` でGitHub Pagesへ反映してください（手順の詳細は
[site/README.md](site/README.md)「GitHub Pages での公開」）。

## プロジェクト構成

```text
sesami-wear/
├── core/    # 純Kotlin/JVMライブラリ（AES-CMAC、APIクライアント、Data Layerプロトコル定義等）
├── mobile/  # スマートフォン用アプリ（資格情報保存、Sesame API通信、Data Layer受信）
├── wear/    # Wear OS用アプリ（Tile、Complication、施錠/解錠アクション、ハプティクス）。
│            # mobileと同一のapplicationIdを持つ独立したapplicationモジュール
├── scripts/ # リリースビルド（release-build.bat / .ps1）、記録ファイル検証、検証用モックAPI、ウィジェットのプレビュー画像生成
├── config/  # detekt設定
├── rules/   # 統合ガードレール（セキュリティ・プライバシー・自律ループ実行モード統制）
├── templates/ # ガードレールのプロジェクト別設定・モデルリスク台帳のテンプレート
├── site/    # アプリ紹介ポートフォリオ（静的な1ページ。使い方は site/README.md）
├── PLAN.md  # 要件・API仕様メモ・アーキテクチャ方針（初回依頼時点のメモ）
└── docs/
    ├── USER_GUIDE.md     # 利用ガイド（アプリ利用者向け）
    ├── CLOSED_TEST.md    # クローズドテストの募集終了の案内
    ├── SUPPORT.md        # アップデート確認先・問い合わせ窓口
    ├── RELEASE_NOTES.md  # バージョンごとの変更点（アプリ利用者向け）
    ├── INSTALL.md        # 実機へのインストール手順
    ├── BLE_KEY_VERIFICATION.md # BLE鍵の同一性確認手順（開発者向け、BL-150）
    ├── store/            # Google Play提出用のストア掲載情報・プライバシーポリシー
    ├── guidelines/       # ガードレール一式を他リポジトリへ導入するための汎用ガイド
    └── records/
        ├── managed/DESIGN.md    # 実装済み内容を統合した設計書（最新版）
        ├── managed/BACKLOG.md   # 未対応事項・課題・次ステップ
        ├── managed/EXECUTE.md   # 実施記録
        └── spec/FORMAT.md       # records配下の記述仕様
```

## 既知の未確認事項・制約

- Sesame APIのレスポンス構造（`SesameStatus`）と施錠/解錠コマンドの署名・ペイロード仕様は、
  参考実装 [pysesame3](https://github.com/mochipon/pysesame3) のソースコードを読んで実装しました。
  後日、公式ドキュメント（[RESTful API](https://candy-house.github.io/API_document/ja/SesameOS3/webapi.html)）の
  エンドポイント・ヘッダ・コマンド番号・署名方式と一致することを確認しています（2026-11-21）。
  実機（Sesame 5 + Hub 3）での状態取得・施錠/解錠の疎通確認も完了しています。
- 開発者が実機で確認しているのはSesame 5 + Hub 3です。クローズドテストのテスターから、Sesame 6 Pro mini + Hub 3、
  Sesame 3 + Wi-Fiモジュール2でも動作したとの報告があります（2026-10-03、開発者による再現確認はしていません）。
  これらはHub 3 / Wi-Fiモジュール2を使うインターネット経由の報告で、Bluetoothでの確認の有無は含まれていません。
  Bluetoothでの直接操作の検証はSesame 5で行っており（Sesame 5系のモデルを想定した実装）、ほかの機種では未確認です。
- Sesame Web API には1か月あたりのリクエスト回数の上限があります。上限に達すると、状態取得も
  施錠/解錠も HTTP 403 で失敗し、アプリ全体が機能停止します（2026-09-18 に実際に発生。応答は
  APIキーが無効な場合と同一で、アプリからは区別できません）。**上限の具体的な回数は利用者の環境での
  実測値（1000回）であり、公式ドキュメント上の記載は未確認です。** 当月の利用状況と上限は
  SESAME Biz（<https://biz.candyhouse.co>）で確認できます。Web APIのリファレンスは、
  GitHub Pages（<https://candy-house.github.io/API_document/>）で認証なしで参照できます
  （旧URLの `doc.candyhouse.co/ja/SesameAPI/` は 2026-11-21 時点で名前解決できません）。
- 状態の自動取得は行いません。Sesame Web API には月間リクエスト上限があり、以前の「表示のたびに
  古ければ取得する」動作では上限を大きく超過して API キーが拒否され、アプリ全体が「状態不明」に
  なる事象が発生したためです（0.12.0 で廃止）。状態が更新されるのは、施錠/解錠が成功したときと、
  Tile・ウィジェットの「更新」をタップして明示的に更新したときだけです（0.13.0以前はデバイス名のタップ）。表示にはあわせて
  「3分前」「9/17」「未取得」のように最後に取得した時刻を表示します（ホーム画面ウィジェットは0.14.3以降「9/18 12:05」の日時）。
- そのため、Sesame純正アプリでの操作など他経路による状態変化は、利用者が明示的に状態を取得するまで
  反映されません。定期ポーリングも行いません。
- 同一のTileを2つ以上追加することが、Wear OS側のタイル管理UIの制約でできません（コード側の
  多重インスタンス対応は実装済み）。実運用では単一Tileでのデバイス切り替えが主な使い方になります。
  Complicationは枠ごとに別デバイスを割り当てられることを実機確認済みです。
- `mobile` / `wear` の実アイコンはVectorDrawableベースのAdaptive Icon（簡易的な図案）です。
  Google Play提出用の高解像度アイコン画像（512x512 PNG）は
  [docs/store/images/play_store_icon_512.png](docs/store/images/play_store_icon_512.png) に用意済みです。
- 実機（Pixel Watch + Sesame 5 + Hub 3）を用いる動作確認は自動実行できないため、
  [docs/records/managed/BACKLOG.md](docs/records/managed/BACKLOG.md) に人手検証タスクとして記録しています。
- `wear`の`minSdk`は26（`mobile`と統一。旧30）です。minSdk26のビルドでもPixel Watch実機で
  Tileの表示・施錠/解錠が動作することは確認済みです。
- Google Playの自動プッシュインストール（スマホへのインストールだけでWatch側にもウォッチ用アプリが
  導入される）は、2成果物・2トラック構成で動作した実績がある（2026-09-06）一方、Issue #90では
  Play上にウォッチへの案内が出ず、利用者がウォッチ側の導入に気づけませんでした。確実な動作とは扱わず、
  ストア掲載・利用ガイドで「ウォッチにも別途インストール」と案内しています。
  ローカルビルドを両デバイスへ直接インストールする手順は
  [docs/INSTALL.md](docs/INSTALL.md) を参照してください。
- `wear`は当初`mobile`のdynamic featureとして単一AABへ統合していましたが、Googleがこの構成を
  Wear OSアプリの配布方式としてサポートしていないため、独立したapplicationモジュールへ変更しました
  （BL-090）。旧構成では`wear`の`uses-feature android.hardware.type.watch`が`mobile`側の
  マニフェストへマージされ、アプリ全体が腕時計必須と判定されてスマートフォンが配信対象から
  除外される状態でした。

## 関連ドキュメント

### 利用者向け

- [docs/USER_GUIDE.md](docs/USER_GUIDE.md): 初期設定・タイル・コンプリケーション・操作方法
- [docs/CLOSED_TEST.md](docs/CLOSED_TEST.md): クローズドテストの募集終了と登録解除の案内
- [docs/INSTALL.md](docs/INSTALL.md): スマホ・スマートウォッチへのアプリインストール方法
- [docs/SUPPORT.md](docs/SUPPORT.md): アップデート内容の確認先・問い合わせ窓口
- [docs/RELEASE_NOTES.md](docs/RELEASE_NOTES.md): バージョンごとの変更点
- [docs/store/PRIVACY_POLICY.md](docs/store/PRIVACY_POLICY.md): プライバシーポリシー
- [site/index.html](site/index.html): アプリ紹介ページ（GitHub Pages で <https://filderschoice.github.io/sesami-wear/> に公開。
  構成と公開手順は [site/README.md](site/README.md)）

### 開発者向け

- [PLAN.md](PLAN.md): 要件・API仕様メモ・アーキテクチャ方針
- [docs/records/managed/DESIGN.md](docs/records/managed/DESIGN.md): 実装済み内容の統合設計書
- [docs/records/managed/BACKLOG.md](docs/records/managed/BACKLOG.md): 未対応事項・課題・次ステップ
- [docs/BLE_KEY_VERIFICATION.md](docs/BLE_KEY_VERIFICATION.md): 保持中のsecretKeyでSesame 5へ
  BLE接続できるかをPCから確認する手順（BL-150）
- [CONTRIBUTING.local.md](CONTRIBUTING.local.md): 報告の受け付け方針（Issueは受付、外部Pull Requestは非受付）・
  本リポジトリ固有の開発プロセス（共通規約は [CONTRIBUTING.md](CONTRIBUTING.md)）
- [SECURITY.md](SECURITY.md): 脆弱性の報告方法・対象範囲・サポート対象バージョン
- [CHANGELOG.md](CHANGELOG.md): リポジトリの運用ルール・ドキュメントの変更履歴
- [.github/copilot-instructions.md](.github/copilot-instructions.md): AIエージェント共通の実行ルール（正本）
- [CLAUDE.md](CLAUDE.md): Claude Code 固有の差分・アーキテクチャ概要・品質ゲート定義

## ライセンス

[MIT License](LICENSE)。Sesame APIレスポンス構造・コマンド署名アルゴリズムの実装にあたり
参考にした [pysesame3](https://github.com/mochipon/pysesame3)（MIT License）に感謝します。

経路表示のアイコン（`mobile/src/main/res/drawable/ic_route_bluetooth.xml` /
`ic_route_internet.xml`）は [Google Material Icons](https://github.com/google/material-design-icons)
（Apache License 2.0）の `bluetooth` / `public` をベクタードローアブルへ書き起こしたものです。
Google は表示義務を課していませんが、出典として記載します。
