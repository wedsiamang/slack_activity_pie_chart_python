import os
from pprint import pprint
from db import init_db,add_user,find_id,add_posts
from graph import make_pie
import matplotlib
from slack_sdk.web import WebClient
from slack_sdk.socket_mode import SocketModeClient
from dotenv import load_dotenv
load_dotenv()
matplotlib.use("Agg")
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
import logging, os
logging.basicConfig(level=logging.DEBUG)
from slack_sdk import WebClient
from datetime import datetime, timedelta, timezone

# 日本時間（JST）で今日の日付を 'YYYY-MM-DD' 形式で取得
JST = timezone(timedelta(hours=+9), 'JST')


client = WebClient(os.environ["SLACK_BOT_TOKEN"])
# Initializes your app with your bot token and socket mode handler
app = App(token=os.environ.get("SLACK_BOT_TOKEN"))


@app.command("/w")
def handle_w(body,ack, say,command,client: WebClient):
    # Acknowledge the action
    today_str = datetime.now(JST).strftime('%Y-%m-%d')
    now_str = datetime.now(JST).strftime("%H:%M")
    ack()
    say(f"Do Python! ")
    client.views_open(
            trigger_id=body.get("trigger_id"),
            view ={
                "type": "modal",
                "callback_id": "modal-id",  # Used when calling view_closed
                "private_metadata":command["channel_id"],
                "title": {
                    "type": "plain_text",
                    "text": "My App",
                    "emoji": True
                },
                "submit": {
                    "type": "plain_text",
                    "text": "Submit",
                    "emoji": True
                },
                "close": {
                    "type": "plain_text",
                    "text": "Cancel",
                    "emoji": True
                },
                "blocks": [
                    {
                        "type": "input",
                        "block_id":"today_block",
                        "element": {
                            "type": "datepicker",
                            "initial_date":today_str,
                            "placeholder": {
                                "type": "plain_text",
                                "text": "Today",
                                "emoji": True
                            },
                            "action_id": "today"
                        },
                        "label": {
                            "type": "plain_text",
                            "text": "Today",
                            "emoji": True
                        },
                        "optional": False
                    },
                    {   "block_id":"start_block",
                        "type": "input",
                        "element": {
                            "type": "timepicker",
                            "initial_time": now_str,
                            "placeholder": {
                                "type": "plain_text",
                                "text": "Start time",
                                "emoji": True
                            },
                            "action_id": "start_time"
                        },
                        "label": {
                            "type": "plain_text",
                            "text": "Start",
                            "emoji": True
                        },
                        "optional": False
                    },
                       {
                        "type": "input",
                        "block_id":"end_block",
                        "element": {
                            "type": "timepicker",
                            "initial_time": now_str,
                            "placeholder": {
                                "type": "plain_text",
                                "text": "End time",
                                "emoji": True
                            },
                            "action_id": "end_time"
                        },
                        "label": {
                            "type": "plain_text",
                            "text": "End",
                            "emoji": True
                        },
                        "optional": False
                    },
                    {
                        "type": "input",
                        "block_id":"subject_block",
                        "element": {
                            "type": "plain_text_input",
                            "multiline": True,
                            "action_id": "subject"
                        },
                        "label": {
                            "type": "plain_text",
                            "text": "Category",
                            "emoji": True
                        },
                        "optional": False
                    },
                    {
                        "type": "section",
                        "text": {
                            "type": "mrkdwn",
                            "text": "Make today's your Pie Graph "
                        },
                        "accessory": {
                            "type": "button",
                            "text": {
                                "type": "plain_text",
                                "text": "Graphdia",
                                "emoji": True
                            },
                            "value": "click_me_123",
                            "action_id": "button-action"
                        }
                    }
                ]
            }
           )
@app.view("modal-id")
def handle_view(ack,body,client,view):
    today_str = datetime.now(JST).strftime('%Y-%m-%d')
    now_str = datetime.now(JST).strftime("%H:%M")
    values=body["view"]["state"]["values"]
    subject = values["subject_block"]["subject"]["value"]
    user_name=body["user"]["name"]
    get_user_id = body["user"]["id"]
    date = today_str
    start_time = values["start_block"]["start_time"]["selected_time"]
    end_time = values["end_block"]["end_time"]["selected_time"]
    start_dt = datetime.strptime(start_time,"%H:%M")
    end_dt = datetime.strptime(end_time,"%H:%M")

    if end_dt < start_dt:
        ack(
            response_action = "errors",
            errors = { "end_block":"終了時間は開始時間より後に設定してください。"},
            )
        return
    else:
        duration = end_dt - start_dt
        total_minutes = int(duration.total_seconds())//60
          #  hours,minutes = divmod(total_minutes)
    ack()
    print("handle_view")
    add_user(user_name,get_user_id,settings="{}")
    user_id=find_id(get_user_id)
    add_posts(user_id,date,subject,start_time,end_time,total_minutes)
    make_pie(user_id,date)
    channel = body["view"]["private_metadata"]
    new_file = client.files_upload_v2(
            channel=channel,
            title = "24hPie",
            filename = "pie.png",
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