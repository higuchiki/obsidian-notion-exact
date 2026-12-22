# Notion Exact（Obsidian テーマ）

Obsidian の文書を、Notion とほぼ同じ見た目で表示するテーマです。ダークとライトの両方に対応しています。

*An Obsidian theme that matches Notion's typography, spacing and colors using values measured from Notion itself (dark and light). Built on top of [Obsidianotion](https://github.com/diegoeis/obsidianotion). Unofficial; not affiliated with Notion Labs, Inc. or Obsidian.*

![ライト表示の比較](docs/images/light-1.png)

![ダーク表示の比較](docs/images/dark-2.png)

左が Notion、右が Obsidian です。同じ文章を両方に入れて撮りました（[docs/sample.md](docs/sample.md)）。

## 何をそろえたか

Notion の画面から数値を読み取り、Obsidian の編集画面（ライブプレビュー）と閲覧画面の両方に当てています。

- 色：文字、背景、サイドバー、リンク、コード、表、コールアウト
- 文字：フォント、大きさ、太さ、行の高さ
- 余白：段落の間、見出しの上下、本文の幅
- 字下げ：箇条書き、番号、チェックリスト

見本の文書では、Notion との横のずれは 0px、縦のずれは 2.4px 以内でした。コールアウトから下だけは、Obsidian の題名の行の分（約22px）ずれます。

計測日は 2026-12-22 です。Notion や Obsidian の見た目が変わると、ずれることがあります。

## 入れ方

1. このページの緑のボタン「Code」→「Download ZIP」で保存して、開く
2. 自分の保管庫（Vault）のフォルダにある `.obsidian/themes/` の中に、`Notion Exact` という名前のフォルダを作る
   - Mac で `.obsidian` が見えないときは、Finder で `Command + Shift + .` を押すと表示されます
   - Obsidian の「設定 → 外観 → テーマ」の横にあるフォルダのマークを押しても、`themes` フォルダを開けます
3. そのフォルダに `theme.css` と `manifest.json` の2つを入れる
4. Obsidian の「設定 → 外観 → テーマ」で「Notion Exact」を選ぶ（一覧に出ないときは Obsidian を開き直す）

ダークとライトは「設定 → 外観 → ベーステーマ」で切り替えられます。やめるときは、テーマを元のものに戻すだけです。文書の中身は変わりません。

## Notion と違うところ

- 番号リストの2段目以降は、Notion の `a.` `i.` ではなく `1.` のまま
- コールアウトには、Obsidian の題名の行が付く
- 編集画面では、完了したタスクの取り消し線が文字の少し手前から始まる
- 編集画面では、コードの括弧の色が Notion より少し濃い
- 表の列の幅は、文章の量によって Notion と違うことがある
- 狭い窓の閲覧画面では、とても深い（10段）箇条書きが 2px ほど右にはみ出す

## 確認した環境

Mac の Obsidian 1.15.1 で確認しました。Windows とスマホでは試していません。Windows では入っているフォントが違うため、文字の形が変わります。

## 直したいとき

`src/notion-exact.css` を直してから、次を実行すると `theme.css` ができます。

```bash
python3 scripts/build.py
```

- `src/obsidianotion-2.0.4.css`：土台のテーマ（変更なし）
- `src/notion-exact.css`：このテーマで足した部分

## 土台とライセンス

土台は Diego Eis さんの [Obsidianotion](https://github.com/diegoeis/obsidianotion) 2.0.4 です（Unlicense）。すばらしいテーマを自由に使える形で公開してくださって、ありがとうございます。

足した部分は MIT License です（[LICENSE](LICENSE)）。

Notion と Obsidian は各社の商標です。このテーマは非公式で、両社とは関係ありません。
