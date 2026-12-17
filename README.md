## slack bolt matplotlib python study

Pythonを学習しています。Slackからモーダルフォーム送信して、SQLiteに値を保存し、ファイルアップロードした円グラフをチャンネルに投稿するアプリです。
現時点では入力値と出力グラフデータに互換性はありませんが今後反映させたいです。

### できること

- `/w` コマンドでモーダルを開き、文字入力
- 入力内容を SQLite に保存
- matplotlib で円グラフを作り、Slackチャンネルに投稿

### 使用技術

- Python 3 / Slack Bolt for Python（Socket Mode）
- SQLite
- matplotlib

### 動かし方

1. 仮想環境を作って依存パッケージを入れる
   python -m venv venv
   source venv/bin/activate
   pip install slack_bolt matplotlib python-dotenv
2. `.env` に Slack のトークンを書く
   SLACK_BOT_TOKEN=xoxb-...
   SLACK_APP_TOKEN=xapp-...
3. 起動する
   python slack_app.py
4. Slackで `/w` を実行

### 学習時間と参照資料

学習時間：約2週間 (Pythonチュートリアル,アプリ実装)
Javaとの差分についてチュートリアルを読み、作ってみることにした

- [Python](https://docs.python.org/ja/3/tutorial/)
- [sqlite](https://docs.python.org/ja/3/library/sqlite3.html)
- [matplotlib](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html)
- [modal](https://docs.slack.dev/tools/bolt-python/concepts/view-submissions/)
- [action](https://docs.slack.dev/tools/bolt-python/concepts/actions/)
- [File Upload](https://docs.slack.dev/tools/python-slack-sdk/tutorial/uploading-files/)

### グラフ
![pie_graph](./images/sample_pie.png)


### 今後実装したいこと
- データベースに保存したライフログ入力値を、ユーザーID毎に集計しグラフに反映させたい
- チャートを24hスタイルにし、ログを投稿して学習仲間と共有しモチベーションを保ちたい


