from langgraph.graph import StateGraph, START, END
from doc_processor.state import OverallState, InputState, OutputState
from doc_processor.nodes import analyze_document, extract_metadata, extract_keywords, \
    document_classification, process_invoice, process_resume, process_unknown, check_document_type, generate_final_report


builder = StateGraph(OverallState, input_schema=InputState, output_schema=OutputState)

# Add nodes
builder.add_node("analyze_document", analyze_document)
builder.add_node("extract_metadata", extract_metadata)
builder.add_node("extract_keywords", extract_keywords)
builder.add_node("document_classification", document_classification)
builder.add_node("process_resume", process_resume)
builder.add_node("process_invoice", process_invoice)
builder.add_node("process_unknown", process_unknown)
builder.add_node("generate_final_report", generate_final_report)

# Add edges
builder.add_edge(START, "analyze_document")

builder.add_edge("analyze_document", "extract_metadata")
builder.add_edge("analyze_document", "extract_keywords")

builder.add_edge("extract_metadata", "document_classification")
builder.add_edge("extract_keywords", "document_classification")

builder.add_edge(["extract_metadata", "extract_keywords"], "document_classification")

builder.add_conditional_edges("document_classification", check_document_type, ["process_resume", "process_invoice", "process_unknown"])

builder.add_edge(["process_resume", "process_invoice", "process_unknown"], "generate_final_report")
builder.add_edge("generate_final_report", END)

# Compile the graph
graph = builder.compile()

