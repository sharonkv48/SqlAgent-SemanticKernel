from semantic_kernel.functions import kernel_function
import pandas as pd
import json
import io

class ReportingPlugin:
    @kernel_function(description="Formats JSON data into a markdown table.")
    def format_as_markdown(self, json_data: str) -> str:
        try:
            data = json.loads(json_data)
            if not data:
                return "No data found."
            
            # Handle error messages passed as data
            if isinstance(data, dict) and "error" in data:
                return f"Error: {data['error']}"
                
            df = pd.DataFrame(data)
            return df.to_markdown(index=False)
        except Exception as e:
            return f"Error formatting data: {str(e)}"