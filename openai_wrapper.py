import os

import openai


class Wrapper:
    def __init__(self):
        openai.api_key = os.environ.get("OPENAI_AUTH_KEY")
        openai.organization = "org-sl8GjT5UZHEGYLrFbo70A83d"

        self.max_tokens = 64
        self.temperature = 0.5
        self.top_p = 1.0
        self.n = 1
        self.echo = False
        self.stop = ['\n']
        self.presence_penalty = 0.0
        self.frequency_penalty = 0.0

        self.num_


    def request(self, text):
        response = openai.Completion.create(
            engine="ada",
            prompt=text,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            top_p=self.top_p,
            n=self.n,
            echo=self.echo,
            stop=self.stop,
            presence_penalty=self.presence_penalty,
            frequency_penalty=self.frequency_penalty
        )
        return response