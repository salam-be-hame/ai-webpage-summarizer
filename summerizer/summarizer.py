from extractor import WebContentExtractor
from prompts import message_for_llm
from llm_client import LLMClient

class Summarizer:
    def __init__(self, min_words=50):
        self.extractor = WebContentExtractor(min_words)

    def summarize_website(self, url, language, length, providers, model) -> str:
        content = self.extractor.get_content(url)
        messages = message_for_llm(content, language, length)
        llm = LLMClient(providers, model)
        response = llm.generate(messages=messages)
        return response

