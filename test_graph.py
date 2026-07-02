from graph import graph

state = {
    "sample_index": 0
}

result = graph.invoke(state)

print("=" * 80)
print("ATTACK:", result["attack_name"])
print("CONFIDENCE:", result["confidence"])

print("\nTop Features")
print(result["top_features"])

print("\nAI REPORT\n")
print(result["report"])