import os

import openai


class Wrapper:
    def __init__(self):
        openai.api_key = os.environ.get("OPENAI_AUTH_KEY")
        openai.organization = "org-sl8GjT5UZHEGYLrFbo70A83d"

        self.engine = 'ada'
        self.max_tokens = 128
        self.temperature = 0.5
        self.top_p = 1.0
        self.n = 1
        self.echo = False
        # self.stop = ['\n']
        # self.stop = []
        self.presence_penalty = 0.0
        self.frequency_penalty = 0.0

        self.num_requests = 0
        self.max_requests = 25


    def request(self, text):
        text = text.strip()
        if self.num_requests < self.max_requests:
            response = openai.Completion.create(
                engine=self.engine,
                prompt=text,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                top_p=self.top_p,
                n=self.n,
                echo=self.echo,
                # stop=self.stop,
                presence_penalty=self.presence_penalty,
                frequency_penalty=self.frequency_penalty
            )
            self.num_requests += 1
            response = response['choices'][0]['text'] \
                + f"\n(responses left: {self.max_requests - self.num_requests})"
        else:
            response = "The maximum number of requests for today has been reached."

        return response
