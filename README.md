# [TODO: 記事タイトル]

Qiita 記事「**[TODO: 記事タイトル]**」のソース一式。

## ディレクトリ構成

```
.
├── README.md              ← このファイル
├── CLAUDE.md              ← Claude Code 用のプロジェクト固有メモ
├── .gitignore
├── build.py               ← article/sections/*.md を結合して最終 md を生成
├── article/
│   ├── sections/          ← 編集はここで行う（章ごとに分割）
│   │   ├── 00_title.md
│   │   ├── 01_intro.md            (はじめに)
│   │   ├── 02_section.md          (本文)
│   │   ├── 03_section.md
│   │   ├── 04_section.md
│   │   ├── 05_section.md
│   │   └── 06_summary.md          (まとめ)
│   └── [TODO: 出力ファイル名].md   ← build.py が自動生成（Qiita 貼り付け用）
├── scripts/               ← 記事内で使う Python スクリプト
└── images/                ← 画像置き場（Mermaid 運用なら空でOK）
```

## 編集フロー

1. `article/sections/*.md` を編集する
2. リポジトリのルートで `python build.py` を実行する
3. `article/[TODO: 出力ファイル名].md` が再生成される
4. それを Qiita にコピペする

## セクションファイルのお作法

- 各ファイルは `## セクションタイトル` から始める
- 章末に `---` の水平線を入れる（最終章 `06_summary.md` を除く）
- タイトルファイル `00_title.md` は `# 記事タイトル` のみ。`---` は不要
- セクション数の増減は自由。番号プレフィックスで結合順を制御

## スクリプトの実行

```bash
# [TODO: 必要に応じて記載]
# 例: python scripts/demo.py
```

## 図について

本文中の図は [Mermaid](https://mermaid.js.org/) 記法で記述し、Qiita のネイティブ機能でレンダリングします。
画像ファイルとしてエクスポートする場合は `images/` に配置してください。

---

## このテンプレートから始める場合のチェックリスト

新規記事として使う場合、以下を実施してください（完了後にこのセクション自体を削除）:

- [ ] README.md 内の `[TODO: ...]` を実際の値に置き換える
- [ ] `build.py` の `OUTPUT_FILENAME` を記事のファイル名に変更
- [ ] `CLAUDE.md` の `[TODO: ...]` を記事用に書き換え（プロジェクト概要・タグ・コード規約・真値リファレンスなど）
- [ ] `article/sections/00_title.md` に記事タイトルを記入
- [ ] 必要に応じて `article/sections/` のセクション数・名前を調整
- [ ] `scripts/` にデモコードを追加（あれば）
- [ ] `python build.py` で結合できることを確認
- [ ] このチェックリスト自体を削除
