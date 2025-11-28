import asyncio
import logging
from core.kernel_builder import build_kernel
from agents.orchestrator import Orchestrator
logging.basicConfig(level=logging.WARNING)

async def main():
    print("Initializing SqlAgent System...")
    
    try:
        # Build Kernel
        kernel = build_kernel()
        
        # 2. Initialize Orchestrator
        orchestrator = Orchestrator(kernel)
        
        print("WOORKINGGGG\n")
        
        while True:
            user_input = input("You: ")
            if user_input.lower() in ["exit", "quit"]:
                break
                
            if not user_input.strip():
                continue
                
            print("Thinking...")
            response = await orchestrator.process_request(user_input)
            print(f"\nAgent: {response}\n" + "-"*50)
            
    except Exception as e:
        print(f"Critical Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())