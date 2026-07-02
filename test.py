from graph import graph

state = {
    "sample_index": 0
}

result = graph.invoke(state)

print(result.keys())

print("\nPrediction:", result["attack_name"])

print("\nConfidence:", result["confidence"])

print("\nTop Features:")
print(result["top_features"])

print("\nReport:")
print(result["report"])