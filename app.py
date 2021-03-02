import logging
import os

from flask import Flask, request
from slack_bolt import App
from slack_bolt.adapter.flask import SlackRequestHandler

from openai_wrapper import Wrapper as GPT


logging.basicConfig(level=logging.DEBUG)

slack_app = App(
    token=os.environ.get("SLACK_BOT_TOKEN"),
    signing_secret=os.environ.get("SLACK_SIGNING_SECRET")
)
flask_app = Flask(__name__)
handler = SlackRequestHandler(slack_app)
gpt = GPT()

@slack_app.event("app_mention")
def event_test(body, say, logger):
    logger.info(body)
    text = body['text']

    out = gpt.request()
    say(out)

# @slack_app.event("message")
# def event_test(body, say, logger):
#     logger.info(body)
#     print("What's up?")
#     say("What's up?")

@flask_app.route("/", methods=["POST"])
def verify_url():
    try:
        challenge = request.get_json().get("challenge")
        print(request.get_json())
        print(challenge)
        # TODO verify: https://api.slack.com/authentication/verifying-requests-from-slack#a_recipe_for_security
        return {"challenge": challenge}
    except Exception:
        return {"challenge": ""}

@flask_app.route("/slack/events", methods=["POST"])
def slack_events():
    return handler.handle(request)

# if __name__ == "__main__":
#     app.start(port=int(os.environ.get("PORT", 3000)))

# FLASK_APP=app.py FLASK_ENV=development flask run -p 3000
# https://github.com/slackapi/bolt-python
