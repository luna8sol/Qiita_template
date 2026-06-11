# このテンプレートの使い方

Qiita 記事の執筆用テンプレート。「セクション分割 + `build.py` で結合」のワークフローを提供する。

## 想定する利用シナリオ

### A: ローカルでコピーして使う

このディレクトリを直接コピーして新記事を作成:

```bash
# Qiita/ ディレクトリで実行
cp -r Qiita_template/ my-new-article/
cd my-new-article/
```

### B: GitHub Template Repository として使う

1. このディレクトリの内容を独立した GitHub リポジトリに push する
2. GitHub の Settings → 「Template repository」にチェックを入れる
3. 新記事のたびに「Use this template」ボタンで新リポジトリを生成 → clone

---

## 初期設定（コピー or 新規 clone 後にやること）

順番:

1. **記事タイトルを決める**
2. **`README.md`** の `[TODO: ...]` を実際の値に置換
3. **`CLAUDE.md`** の `[TODO: ...]` を記事用に書き換え:
   - プロジェクト概要（ターゲット読者、到達点、スコープ外）
   - Qiita タグ
   - コードの整合性ルール（記事内コードと scripts/ の対応）
   - 真値リファレンス（ハッシュ値、出力サンプルなど）
4. **`build.py`** の `OUTPUT_FILENAME` を記事用のファイル名に変更
5. **`article/sections/00_title.md`** に記事タイトル（H1）を記入
6. **本文をセクションごとに書く**:
   - `01_intro.md`（はじめに）
   - `02_section.md` 〜 `05_section.md`（本文、自由にリネーム・追加・削除）
   - `06_summary.md`（まとめ）
7. **`scripts/`** にデモコードを追加（必要な場合）
8. **`python build.py`** で結合できることを確認
9. **README.md** 末尾の「このテンプレートから始める場合のチェックリスト」セクションを削除

## TODO マーカーの一括検索

エディタで `[TODO:` を検索すると、置換が必要な箇所を網羅できます。
CLI なら:

```bash
grep -rn "\[TODO:" . --include="*.md" --include="*.py"
```

## ファイル別の主な編集ポイント

| ファイル | 編集する `[TODO:]` の数 | 内容 |
|---|---|---|
| `README.md` | 5箇所 | 記事タイトル ×3、出力ファイル名 ×2、スクリプト例 |
| `CLAUDE.md` | 8箇所程度 | プロジェクト概要、タグ、出力ファイル名、コード規約、真値、図の方針、コマンド、出力ファイル名 |
| `build.py` | 1箇所 | `OUTPUT_FILENAME` |
| `article/sections/00_title.md` | 1箇所 | 記事タイトル |
| `article/sections/01_intro.md` 〜 | 各セクション | 本文を書く |

## 参考実装

`Qiita/blockchain_hash/` に、このテンプレートから派生した完成例があります。
迷ったらそちらを参照してください。
