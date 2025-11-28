from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.google.google_ai import GoogleAIChatCompletion
from config.settings import settings

def build_kernel() -> Kernel:
    """Configures and returns a Semantic Kernel instance with Gemini."""
    kernel = Kernel()


    gemini_service = GoogleAIChatCompletion(
        gemini_model_id=settings.GEMINI_MODEL_ID,
        api_key=settings.GOOGLE_API_KEY,
        service_id="default"
    )
    
    kernel.add_service(gemini_service)
    
    return kernel