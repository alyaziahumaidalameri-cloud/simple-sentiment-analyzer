# Simple Sentiment Analyzer
# Author: Alyazia Alameri

positive_words = ["good", "happy", "great", "excellent", "love", "amazing"]
negative_words = ["bad", "sad", "terrible", "hate", "awful", "poor"]

text = input("Enter a sentence: ").lower()

positive_count = 0
negative_count = 0

for word in positive_words:
    if word in text:
        positive_count += 1

for word in negative_words:
    if word in text:
        negative_count += 1

print("\n--- Analysis ---")
print("Positive words:", positive_count)
print("Negative words:", negative_count)

if positive_count > negative_count:
    print("Sentiment: Positive 😊")
elif negative_count > positive_count:
    print("Sentiment: Negative 😞")
else:
    print("Sentiment: Neutral 😐")
