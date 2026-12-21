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

---

EC2にデプロイして常時稼働にしました。

### AWS EC2インスタンスの作成

1. EC2コンソールで「インスタンスを起動」を押す
2. AMI: Amazon Linux 2023（ユーザー名は ec2-user）
3. インスタンスタイプ: 無料利用枠の対象になっているもの
4. キーペア: 新規作成して .pem をダウンロードする
   .sshファイルへ格納
   ```
   mv ~/Downloads/<キー名>.pem ~/.ssh/
   ```
   権限付与
   ```
   chmod 400 ~/.ssh/<キー名>.pem
   ```
5. セキュリティグループ: SSH（TCP 22）、ソースは「カスタム」で <自分のIPv4>/32
   （自分のIPv4は curl -4 ifconfig.me で確認できる）
6. 起動したら、状態が「実行中」でステータスチェックが緑になるまで待つ
7. 接続: ssh -i ~/.ssh/<キー名>.pem ec2-user@<パブリックIPv4>

### デプロイ（AWS EC2 / Amazon Linux 2023）

- サーバー起動してgit install,リポジトリ取得
```
ssh -i ~/.ssh/キーの名前.pem ec2-user@<パブリックIP>
sudo dnf install -y git python3-pip
```
- リポ取得
```
git clone repourl
cd reponame
```
- Pythonライブラリインストール
```
pip3 install　ライブラリ名(slack_bolt,matplotlib,nano,,)
```
- 環境変数ファイル作成
```
nano .env   # SLACK_BOT_TOKEN と SLACK_APP_TOKEN を書く
```
- サービスファイル作成
```
sudo nano /etc/systemd/system/サービスファイル名.service
sudo systemctl daemon-reload
```
- 常時稼働
```
sudo systemctl enable サービスファイル名
```
```
sudo systemctl start サービスファイル名
```

>[!note]
> **コードを修正したら**
> 1. github リポジトリ更新：git push
> 2. SSH接続：ssh -i ~/.ssh/キーの名前.pem ec2-user@<パブリックIP>
> 3. リポジトリに移動して最新コード取得：cd repo、git pull
> 4. ifライブラリ追加：pip3 install ライブラリ名
> 5. bot再起動：sudo systemctl restart サービスファイル名
> 6. ログ：journalctl -u サービスファイル名 -f
> 7. SSH切断：exit