from semantic_kernel import Kernel
from semantic_kernel.contents import ChatHistory
from semantic_kernel.functions import KernelArguments
from utils.prompts import SQL_SPECIALIST_SYSTEM_PROMPT
from plugins.database_plugin import DatabasePlugin

class SqlSpecialist:
    def __init__(self, kernel: Kernel):
        self.kernel = kernel
        self.kernel.add_plugin(DatabasePlugin(), plugin_name="Database")

    async def generate_query(self, user_input: str) -> str:
        """Generates SQL based on user input and schema."""
        
        # Fetch Schema first
        
        db_plugin = self.kernel.get_plugin("Database")
        schema_info = await db_plugin["get_table_schemas"].invoke(self.kernel)
        
        full_prompt = f"{SQL_SPECIALIST_SYSTEM_PROMPT}\n\nDatabase Schema:\n{schema_info}"
        
        history = ChatHistory()
        history.add_system_message(full_prompt)
        history.add_user_message(user_input)

        # Chat Completion Service
        chat_service = self.kernel.get_service(service_id="default") # Or specific ID
        
        result = await chat_service.get_chat_message_content(
            chat_history=history,
            settings=self.kernel.get_prompt_execution_settings_from_service_id(service_id="default")
        )
        
        # Clean markdown if present 
        sql = str(result).replace("```sql", "").replace("```", "").strip()
        return sql