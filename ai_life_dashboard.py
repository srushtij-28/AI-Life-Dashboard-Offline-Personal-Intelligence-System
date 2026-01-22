positive = ["learn", "improve", "focus", "progress", "happy", "confident"]
negative = ["stress", "tired", "sad", "fear", "anxious", "frustrated"]
career = ["python", "ai", "project", "skill", "career", "job"]

print("🏆 AI Life Dashboard \n")

text = input("Write your thoughts today:\n").lower()

pos = sum(word in text for word in positive)
neg = sum(word in text for word in negative)
car = sum(word in text for word in career)

print("\n📊 DASHBOARD RESULT\n")

# Mood
if pos > neg:
    print("😊 Mood: Positive")
elif neg > pos:
    print("😔 Mood: Negative")
else:
    print("😐 Mood: Neutral")

# Growth
print("🌱 Growth Level:", "High" if pos >= 2 else "Moderate")

# Career
if car >= 2:
    print("💼 Career Focus: Strong")
elif car == 1:
    print("💼 Career Focus: Moderate")
else:
    print("💼 Career Focus: Low")

# Suggestions
print("\n🧭 AI Suggestions:")
if neg > pos:
    print("• Reduce stress and rest well")
    print("• Focus on one goal at a time")
if pos > 0:
    print("• Keep learning and building projects")
if car == 0:
    print("• Spend time improving career skills")
