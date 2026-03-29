from agent import Agent
from tool_registry import ToolRegistry

from tools.calculator_tool import CalculatorTool
from tools.time_tool import TimeTool
from tools.translator_tool import TranslatorTool
from tools.file_reader_tool import FileReaderTool

def main():
    registry = ToolRegistry()
    registry.register(CalculatorTool())
    registry.register(TimeTool())
    registry.register(TranslatorTool())
    registry.register(FileReaderTool())

    agent = Agent(registry)

    print("🤖 Personal AI Assistant (type 'exit')")
    while True:
        user = input("You: ")
        if user.lower() == "exit":
            break
        reply = agent.run(user)
        print("Agent:", reply)

if __name__ == "__main__":
    main()