#!/usr/bin/env python3
"""
article/sections/*.md を結合して、Qiita 投稿用の
article/<出力ファイル名>.md を生成する。

使い方:
    python build.py
"""
from pathlib import Path

ROOT = Path(__file__).parent
SECTIONS_DIR = ROOT / "article" / "sections"

# [TODO: 記事ごとに変更する] 出力ファイル名（拡張子 .md を含めない、Qiita に貼り付け用）
OUTPUT_FILENAME = "article.md"

OUTPUT = ROOT / "article" / OUTPUT_FILENAME


def main() -> None:
    files = sorted(SECTIONS_DIR.glob("*.md"))

    if not files:
        raise SystemExit(f"❌ {SECTIONS_DIR} にセクションファイルが見つかりません")

    # 結合
    merged = "".join(f.read_text(encoding="utf-8") for f in files)
    OUTPUT.write_text(merged, encoding="utf-8")

    # サマリ
    char_count = len(merged)
    line_count = merged.count("\n")
    print(f"✅ Built: {OUTPUT.relative_to(ROOT)}")
    print(f"   セクション数: {len(files)}")
    print(f"   文字数: {char_count:,} 字 (Mermaid・コードブロック込み)")
    print(f"   行数:   {line_count:,} 行")

    # セクションごとの内訳
    print("\n   セクション内訳:")
    for f in files:
        content = f.read_text(encoding="utf-8")
        first_line = content.split("\n", 1)[0]
        print(f"     {f.name:30} {len(content):>5} 字  | {first_line}")


if __name__ == "__main__":
    main()
