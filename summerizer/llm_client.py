import os
from openai import OpenAI


class LLMClient:
    def __init__(self, provider, model):
        self.provider = provider
        self.model = model
        self.llm = self._create_client()

    def _create_client(self):
        PROVIDERS = {
                'Ollama': {
                    'base_url': os.getenv('OLLAMA_BASE_URL'),
                    'api_key' : os.getenv('OLLAMA_API_KEY')
                },
                'OpenAI': {
                    'base_url': os.getenv('OPENAI_BASE_URL'),
                    'api_key' : os.getenv('OPENAI_API_KEY')
                },
                'Gemini': {
                    'base_url': os.getenv('GEMINI_BASE_URL'),
                    'api_key' : os.getenv('GEMINI_API_KEY')
                }
            }

        config = PROVIDERS[self.provider]
            
        client = OpenAI(base_url=config['base_url'], api_key=config['api_key'])
    
        return client

    def generate(self, messages):
        response = self.llm.chat.completions.create(messages=messages, model=self.model)
        return response.choices[0].message.content
