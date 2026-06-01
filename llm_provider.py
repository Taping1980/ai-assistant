import os
from dotenv import load_dotenv
load_dotenv()

class LLMFactory:
    def __init__(self):
        self.providers = {
            'qwen': self._init_qwen,
            'openai': self._init_openai,
            'claude': self._init_claude,
            'local': self._init_local
        }
        self.active_provider = None
        self.client = None

    def _init_qwen(self):
        try:
            from openai import OpenAI
            self.client = OpenAI(
                api_key=os.getenv('DASHSCOPE_API_KEY'),
                base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
            )
            return True
        except:
            return False

    def _init_openai(self):
        try:
            from openai import OpenAI
            self.client = OpenAI(
                api_key=os.getenv('OPENAI_API_KEY')
            )
            return True
        except:
            return False

    def _init_claude(self):
        try:
            import anthropic
            self.client = anthropic.Anthropic(
                api_key=os.getenv('ANTHROPIC_API_KEY')
            )
            return True
        except:
            return False

    def _init_local(self):
        try:
            from openai import OpenAI
            self.client = OpenAI(
                api_key="local",
                base_url=os.getenv('LOCAL_MODEL_URL', 'http://localhost:8000/v1')
            )
            return True
        except:
            return False

    def set_provider(self, provider_name):
        if provider_name not in self.providers:
            raise ValueError(f"Unknown provider: {provider_name}")
        
        if not self.providers[provider_name]():
            raise RuntimeError(f"Failed to initialize {provider_name}")
        
        self.active_provider = provider_name
        return True

    def chat(self, messages, model_name=None):
        if not self.client:
            raise RuntimeError("No provider initialized")
        
        if self.active_provider == 'qwen':
            return self._chat_qwen(messages, model_name)
        elif self.active_provider == 'openai':
            return self._chat_openai(messages, model_name)
        elif self.active_provider == 'claude':
            return self._chat_claude(messages, model_name)
        elif self.active_provider == 'local':
            return self._chat_local(messages, model_name)

    def _chat_qwen(self, messages, model_name):
        response = self.client.chat.completions.create(
            model=model_name or os.getenv('QWEN_MODEL', 'qwen-plus'),
            messages=messages,
            stream=False
        )
        return response.choices[0].message.content

    def _chat_openai(self, messages, model_name):
        response = self.client.chat.completions.create(
            model=model_name or os.getenv('OPENAI_MODEL', 'gpt-4'),
            messages=messages,
            stream=False
        )
        return response.choices[0].message.content

    def _chat_claude(self, messages, model_name):
        response = self.client.messages.create(
            model=model_name or os.getenv('CLAUDE_MODEL', 'claude-3-sonnet-20240229'),
            max_tokens=4096,
            messages=messages
        )
        return response.content[0].text

    def _chat_local(self, messages, model_name):
        response = self.client.chat.completions.create(
            model=model_name or os.getenv('LOCAL_MODEL_NAME', 'local-model'),
            messages=messages,
            stream=False
        )
        return response.choices[0].message.content
