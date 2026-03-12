import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.agent import create_agent

agent = create_agent()

question = "Explain vector databases"

response = agent.run(question)

print("\nAgent Response:\n")
print(response)