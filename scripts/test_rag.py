import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.rag_chain import create_rag_chain

qa = create_rag_chain()

question = "What is Generative AI?"

result = qa.run(question)

print("\nQuestion:", question)
print("\nAnswer:", result)