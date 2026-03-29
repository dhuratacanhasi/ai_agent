import os
import google.generativeai as genai
from memory import MemoryManager
from tool_registry import ToolRegistry

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

class Agent:
    def __init__(self, registry: ToolRegistry):
        self.memory = MemoryManager()
        self.registry = registry

        self.model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            tools=self.registry.get_declarations()
        )

    def run(self, user_input: str):
        self.memory.add("user", user_input)

        try:
            response = self.model.generate_content(self.memory.get())

            tool_call = None
            try:
                tool_call = response.candidates[0].content.parts[0].function_call
            except:
                tool_call = None

            if tool_call:
                tool = self.registry.get_tool(tool_call.name)

                if not tool:
                    return "Unknown tool requested."

                result = tool.execute(tool_call.args)

                self.memory.add("model", f"Tool result: {result}")
                final = self.model.generate_content(self.memory.get())
                answer = final.text
            else:
                answer = response.text

            self.memory.add("model", answer)
            return answer

        except Exception as e:
            return f"Agent error: {e}"