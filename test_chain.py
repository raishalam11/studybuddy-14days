from studybuddy.chains import explain_chain, study_chain

# Test Explain Chain
print("\n========== EXPLAIN CHAIN ==========\n")

result = explain_chain.invoke({
    "topic": "Machine Learning",
    "level": "College"
})

print(result)


# Test Study Chain
print("\n========== STUDY CHAIN ==========\n")

result = study_chain.invoke({
    "topic": "Machine Learning",
    "level": "College"
})

print(result)
# Batch Processing: Three Topics

print("\n========== BATCH PROCESSING ==========\n")

topics = [
    {"topic": "Artificial Intelligence", "level": "College"},
    {"topic": "Deep Learning", "level": "College"},
    {"topic": "Natural Language Processing", "level": "College"}
]

results = study_chain.batch(topics)

for topic, result in zip(topics, results):
    print(f"\nTOPIC: {topic['topic']}")
    print(result)
    print("-" * 60) 