from doc_processor.graph import graph
from doc_processor.documents import documents
import json


def main():
    print("Welcome to the Document Processor Agent")
    print("Let's run some tests:")
    print()

    print("Graph:")
    print(graph.get_graph().draw_ascii())
    print()
    
    for i, document in enumerate(documents):
        pos = i + 1

        print(f"Doc #{pos}: {document[:20]}...")
        print(f"Processing doc #{pos}")

        config = {
            "configurable": {
                "detailed": True if pos == 5 else False
            }
        }

        result = graph.invoke({"document": document}, config)

        print(json.dumps(result, indent=2))
        print()

    print("All done!")


if __name__ == "__main__":
    main()
