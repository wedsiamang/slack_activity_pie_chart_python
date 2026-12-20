## slack bolt matplotlib python study

Pythonを学習しています。Slackからモーダルフォーム送信して、SQliteに値を保存し、ファイルアップロードした円グラフをチャンネルに投稿するアプリです。  
ユーザー毎に1日の複数回の学習ログ投稿を、1つの円グラフに集約記録します。  
24時間メモリに沿った学習時刻と時間を表示することができます。

### できること

- `/w` コマンドでモーダルを開き、文字入力
- 入力内容を SQLite に保存
- matplotlib で円グラフを作り、Slackチャンネルに投稿

### 使用技術

- Python 3 / Slack Bolt for Python（Socket Mode）
- SQLite
- matplotlib

### グラフ

[![pie_graph](./images/sample_pie.png)]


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

学習時間：約3週間 (Pythonチュートリアル,アプリ実装)
Javaとの差分についてチュートリアルを読み、作ってみることにした

- [Python](https://docs.python.org/ja/3/tutorial/)
- [sqlite](https://docs.python.org/ja/3/library/sqlite3.html)
- [matplotlib](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html)
- [modal](https://docs.slack.dev/tools/bolt-python/concepts/view-submissions/)
- [action](https://docs.slack.dev/tools/bolt-python/concepts/actions/)
- [File Upload](https://docs.slack.dev/tools/python-slack-sdk/tutorialuploading-files/)
- [block kit builder](https://docs.slack.dev/block-kit/)
- [colors](https://matplotlib.org/2.0.2/examples/color/named_colors.html)
- [ax.text](https://matplotlib.org/stable/gallery/text_labels_and_annotations/text_alignment.html)
- [math.radians](https://anagraft.com/column/articleID=638/)



