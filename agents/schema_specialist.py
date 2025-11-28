from semantic_kernel import Kernel
from semantic_kernel.contents import ChatHistory
from utils.prompts import SCHEMA_SPECIALIST_SYSTEM_PROMPT
from plugins.database_plugin import DatabasePlugin
from semantic_kernel.connectors.ai.function_choice_behavior import FunctionChoiceBehavior

class SchemaSpecialist:
    def __init__(self, kernel: Kernel):
        self.kernel = kernel
        if not self.kernel.get_plugin("Database"):
            self.kernel.add_plugin(DatabasePlugin(), plugin_name="Database")

    async def explain_schema(self, user_input: str) -> str:
        chat_service = self.kernel.get_service(service_id="default")
        

        settings = self.kernel.get_prompt_execution_settings_from_service_id(service_id="default")
        
        settings.function_choice_behavior = FunctionChoiceBehavior.Auto()

        history = ChatHistory()
        history.add_system_message(SCHEMA_SPECIALIST_SYSTEM_PROMPT)
        history.add_user_message(user_input)
        
        # Get the response
        result = await chat_service.get_chat_message_content(
            chat_history=history,
            settings=settings,
            kernel=self.kernel
        )
        
        return str(result)