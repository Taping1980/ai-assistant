import os
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

class LLMFactory:
    def __init__(self):
        self.providers = {
            'qwen': self._init_qwen,
            'openai': self._init_openai
        }
        self.active_provider = None
        self.client = None
        self.last_error = None

    def _init_qwen(self):
        try:
            api_key = os.getenv('DASHSCOPE_API_KEY')
            if not api_key:
                self.last_error = "DASHSCOPE_API_KEY not set"
                return False
            
            from openai import OpenAI
            self.client = OpenAI(
                api_key=api_key,
                base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
            )
            return True
        except Exception as e:
            self.last_error = str(e)
            print(f"Qwen init error: {e}")
            return False

    def _init_openai(self):
        try:
            from openai import OpenAI
            self.client = OpenAI(
                api_key=os.getenv('OPENAI_API_KEY')
            )
            return True
        except Exception as e:
            self.last_error = str(e)
            print(f"OpenAI init error: {e}")
            return False

    def set_provider(self, provider_name):
        if provider_name not in self.providers:
            raise ValueError(f"Unknown provider: {provider_name}")
        
        if not self.providers[provider_name]():
            error_msg = self.last_error or f"Failed to initialize {provider_name}"
            raise RuntimeError(error_msg)
        
        self.active_provider = provider_name
        return True

    def chat(self, messages, model_name=None):
        if not self.client:
            raise RuntimeError("No provider initialized")
        
        try:
            response = self.client.chat.completions.create(
                model=model_name or os.getenv('QWEN_MODEL', 'qwen-plus'),
                messages=messages,
                stream=False
            )
            return response.choices[0].message.content
        except Exception as e:
            self.last_error = str(e)
            raise RuntimeError(f"Chat error: {str(e)}")
