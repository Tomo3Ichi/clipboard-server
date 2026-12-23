# clipboard server

よく使う文字列を5つ保存しておいて、ボタンやショートカットキーでコピー・貼り付けできるツールです。Python(tkinter)で作っています。

ブラウザで試せるWeb版: https://tomo3ichi.github.io/clipboard-server/

## ダウンロード

[Releases](https://github.com/Tomo3Ichi/clipboard-server/releases) から `clipboard-server-v1.0.0.zip` をダウンロードしてください。

## 使う前に読んでください

- **パスワードなどの大事な情報は入れないでください。** 入力した内容は、終了時に同じフォルダの `data.json` へ暗号化せずに保存されます。
- **ウイルス対策ソフトが警告を出すことがあります。** ショートカットキーを使うために、`keyboard` ライブラリがパソコン全体のキー入力を監視するためです。押したキーを記録したり、外部へ送信したりする処理はありません。コードは `clipboard_server.pyw` で確認できます。

## 必要なもの

- Windows のパソコン(Macでは正常に動作しません)
- Python 3([python.org](https://www.python.org/) からインストール。「Add Python to PATH」に必ずチェックを入れてください)

## 準備(初回のみ)

1. zipを展開する
2. コマンドプロンプトを開く(スタートメニューで「cmd」と検索)
3. 次のコマンドを実行する

```
pip install pyperclip keyboard
```

## 使い方

`clipboard_server.pyw` をダブルクリックすると起動します。

| 操作 | 動き |
|---|---|
| 「copy」ボタン | その欄の文字をコピーする |
| 「paste」ボタン | クリップボードの内容をその欄に入れる |
| Shift + F1 → 1〜5 | その番号の内容をコピーする |
| Shift + F2 → 1〜5 | その番号の欄に、クリップボードの内容を入れる |
| Ctrl + Alt + K | 保存して終了する |

入力内容とウィンドウの位置は、終了時に `data.json` へ保存され、次に起動したときに復元されます。`data.json` は自動で作られます。保存した内容を消したいときは、ツールを終了してから `data.json` を削除してください。
