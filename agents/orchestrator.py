from semantic_kernel import Kernel
from semantic_kernel.contents import ChatHistory
from utils.prompts import ORCHESTRATOR_SYSTEM_PROMPT
from .sql_specialist import SqlSpecialist
from .data_analyst import DataAnalyst
from .schema_specialist import SchemaSpecialist

class Orchestrator:
    def __init__(self, kernel: Kernel):
        self.kernel = kernel
        self.sql_agent = SqlSpecialist(kernel)
        self.data_agent = DataAnalyst(kernel)
        self.schema_agent = SchemaSpecialist(kernel)
        self.chat_history = ChatHistory()

    async def process_request(self, user_input: str) -> str:
        # Determine Intent
        intent = await self._get_intent(user_input)
        
        print(f"   [Orchestrator] Routing to: {intent}")

        response = ""
        
        if "SQL_SPECIALIST" in intent:
            # SQL Workflow
            print("   [Orchestrator] Generating SQL...")
            sql_query = await self.sql_agent.generate_query(user_input)
            print(f"   [Orchestrator] Generated SQL: {sql_query}")
            
            print("   [Orchestrator] Executing and Analyzing...")
            response = await self.data_agent.execute_and_answer(sql_query, user_input)
            
        elif "SCHEMA_SPECIALIST" in intent:
            # Schema Workflow
            response = await self.schema_agent.explain_schema(user_input)
            
        else:
            # General Chat Fallback
            response = "I can help you query your database. Ask me about your database"

        # Update history
        self.chat_history.add_user_message(user_input)
        self.chat_history.add_assistant_message(str(response))
        
        return str(response)

    async def _get_intent(self, user_input: str) -> str:
        """Asks the LLM to classify the intent."""
        prompt = ORCHESTRATOR_SYSTEM_PROMPT.format(
            history="", 
            input=user_input
        )
        
        chat_service = self.kernel.get_service(service_id="default")
        result = await chat_service.get_chat_message_content(
            chat_history=ChatHistory(messages=[{"role": "user", "content": prompt}]),
            settings=self.kernel.get_prompt_execution_settings_from_service_id(service_id="default")
        )
        return str(result).strip().upper()