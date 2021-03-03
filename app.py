import logging
import os

from slack_bolt import App

from openai_wrapper import Wrapper as GPT


# Variables and attributes
logging.basicConfig(level=logging.DEBUG)
slack_app = App(
    token=os.environ.get("SLACK_BOT_TOKEN"),
    signing_secret=os.environ.get("SLACK_SIGNING_SECRET")
)
gpt = GPT()
gpt.temperature=0.9
# gpt.temperature = 0.0

# Slack events
@slack_app.event("app_mention")
def event_test(body, say, logger):
    logger.info(body['event']['text'])
    text = body['event']['text'].replace("<@U01PU5NV32Q>", '')
    text = ' '.join(text.split())
    text = \
"""The following is a conversation with an AI assistant. The assistant is helpful, creative, clever, and very friendly.

Human: Hello, who are you?
AI: I am an AI created by OpenAI. How can I help you today?
Human: """ + text + "\nAI:"

    out = gpt.request(text)

    say(out)

@slack_app.command("/temp")
def change_temp(ack, say, command):
    ack()
    prev_temp = gpt.temperature
    gpt.temperature = float(command['text'])
    say(f"Temperature changed from {prev_temp} to {gpt.temperature}.")

# @slack_app.event("message")
# def event_test(body, say, logger):
#     logger.info(body)
#     print("What's up?")
#     say("What's up?")

# Flask events
# @flask_app.route("/", methods=["POST"])
# def verify_url():
#     try:
#         challenge = request.get_json().get("challenge")
#         print(request.get_json())
#         print(challenge)
#         # TODO verify: https://api.slack.com/authentication/verifying-requests-from-slack#a_recipe_for_security
#         return {"challenge": challenge}
#     except Exception:
#         return {"challenge": ""}

if __name__ == "__main__":
    slack_app.start(port=int(os.environ.get("PORT", 3000)))

# FLASK_APP=app.py FLASK_ENV=development flask run -p 3000
# https://github.com/slackapi/bolt-python
