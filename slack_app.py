import os
from db import init_db,add_user,find_id,add_posts
import matplotlib
from slack_sdk.web import WebClient
from slack_sdk.socket_mode import SocketModeClient
from dotenv import load_dotenv
load_dotenv()
matplotlib.use("Agg")
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
import datetime
import logging, os
logging.basicConfig(level=logging.DEBUG)
from slack_sdk import WebClient
client = WebClient(os.environ["SLACK_BOT_TOKEN"])
# Initializes your app with your bot token and socket mode handler
app = App(token=os.environ.get("SLACK_BOT_TOKEN"))
@app.command("/w")
def handle_w(body,ack, say,command,client: WebClient):
    # Acknowledge the action
    ack()
    say(f"Do Python! ")
    client.views_open(
            trigger_id=body.get("trigger_id"),
            view={
                "type": "modal",
                "callback_id": "modal-id",  # Used when calling view_closed
                "title": {
                    "type": "plain_text",
                    "text": "Modal title"
                },
                "private_metadata":command["channel_id"]
                ,
                "blocks": [
                    {
                        "type":"input",
                        "block_id":"activity_block",
                        "element":{"type":"plain_text_input","action_id": "activity_input"},
                        "label":{"type":"plain_text","text":"行動ジャンル"},
                    },
                ],
                "submit":{"type":"plain_text","text":"送信"},
                "close": {
                    "type": "plain_text",
                    "text": "Cancel"
                },
                "notify_on_close": True,  # This attribute is required
            }
        )
@app.view("modal-id")
def handle_view(ack,body,client,view,today,activity):
    ack()
    values=body["view"]["state"]["values"]
    activity = values["activity_block"]["activity_input"]["value"]
    user_name=body["user"]["name"]
    get_user_id = body["user"]["id"]
    user_id = find_id(get_user_id)
    today = datetime.date.today().isoformat()
    add_user(user_name,get_user_id,settings="{}")
    find_id(get_user_id)
    add_posts(user_id,today,activity)
    channel = body["view"]["private_metadata"]
    new_file = client.files_upload_v2(
            channel=channel,
            title = "24hPie",
            filename = "pie_chart.png",
            file = "pie.png")
# Handle a view_closed request
@app.view_closed("modal-id")
def handle_view_closed(ack, body, logger):
    ack()
    logger.info(body)
# Start your app
if __name__ == "__main__":
    init_db()
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()    