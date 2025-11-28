from semantic_kernel import Kernel
from semantic_kernel.contents import ChatHistory
from utils.prompts import DATA_ANALYST_SYSTEM_PROMPT
from plugins.database_plugin import DatabasePlugin

class DataAnalyst:
    def __init__(self, kernel: Kernel):
        self.kernel = kernel
        if not self.kernel.get_plugin("Database"):
            self.kernel.add_plugin(DatabasePlugin(), plugin_name="Database")

    async def execute_and_answer(self, sql_query: str, original_question: str) -> str:
        """Executes the SQL and generates a natural language response."""
        
        # Execute Query
        db_plugin = self.kernel.get_plugin("Database")
        
        try:
            # Invoke the execute_query function
            data_result = await db_plugin["execute_query"].invoke(self.kernel, query=sql_query)
            data_str = str(data_result)
        except Exception as e:
            return f"I encountered an error running the database query: {e}"

        # Generate Analysis
        history = ChatHistory()
        
        # System Message
        history.add_system_message(DATA_ANALYST_SYSTEM_PROMPT.format(
            user_input="", 
            data_output=""
        ))
        
        # User Message
        user_prompt = (
            f"Original Question: {original_question}\n\n"
            f"Database Result: {data_str}\n\n"
            "Please provide the answer based on this result."
        )
        history.add_user_message(user_prompt)
        
        # Get Settings
        chat_service = self.kernel.get_service(service_id="default")
        settings = self.kernel.get_prompt_execution_settings_from_service_id(service_id="default")

        # Execute
        response = await chat_service.get_chat_message_content(
            chat_history=history,
            settings=settings
        )
        
        return str(response)