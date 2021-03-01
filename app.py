import logging
import os

# import flask
from slack_bolt import App
from slack_bolt.adapter.flask import SlackRequestHandler


logging.basicConfig(level=logging.DEBUG)

# Initializes your app with your bot token and signing secret
app = App(
    token=os.environ.get("SLACK_BOT_TOKEN"),
    signing_secret=os.environ.get("SLACK_SIGNING_SECRET")
)


@app.event("app_mention")
def event_test(body, say, logger):
    logger.info(body)
    say("What's up?")


# # Start your app
# if __name__ == "__main__":
#     app.start(port=int(os.environ.get("PORT", 3000)))


from flask import Flask, request

flask_app = Flask(__name__)
handler = SlackRequestHandler(app)


@flask_app.route("/", methods=["POST"])
def verify_url():
    challenge = request.get_json().get("challenge")
    print(request.get_json())
    print(challenge)
    # TODO verify: https://api.slack.com/authentication/verifying-requests-from-slack#a_recipe_for_security
    return {"challenge": challenge}

@flask_app.route("/slack/events", methods=["POST"])
def slack_events():
    return handler.handle(request)