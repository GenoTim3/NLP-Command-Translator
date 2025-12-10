from .llm_client import LLMClient
from .prompts import BASE_PROMPT, EXPLAIN_PROMPT
from .categories import detect_category
from .safety import is_unsafe, block_message

class Translator:
    def __init__(self, model="llama3"):
        self.client = LLMClient(model)

    def translate(self, text: str) -> str:
        # Explain mode detection
        explain_mode = text.lower().startswith("explain:")
        request_text = text[len("explain:"):].strip() if explain_mode else text

        # Category detection
        category = detect_category(request_text)

        # Build prompt
        if explain_mode:
            prompt = EXPLAIN_PROMPT.format(
                user_input=request_text,
                category=category
            )
        else:
            prompt = BASE_PROMPT.format(
                user_input=request_text,
                category=category
            )

        response = self.client.generate(prompt)

        # Safety check (for the command, not the explanation)
        # When in explanation mode, extract command from "COMMAND:" section
        if explain_mode:
            if "COMMAND:" in response:
                command_block = response.split("COMMAND:")[1].split("EXPLANATION:")[0].strip()
                if is_unsafe(command_block):
                    return block_message()
            return response  # explanation mode returns full output

        # normal mode
        if is_unsafe(response):
            return block_message()

        return response
