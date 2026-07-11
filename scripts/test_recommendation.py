from recommendation import get_recommendation

result = get_recommendation(
    prediction=1,
    glucose=170,
    bmi=31
)

print()

print("Prediction :", result["prediction"])

print("Risk :", result["risk"])

print("Exercise :", result["exercise"])

print("Water :", result["water"])

print()

print("Foods To Avoid")

for i in result["avoid"]:
    print("-", i)

print()

print("Recommended Foods")

print(
    result["foods"][
        [
            "Food Name",
            "Calories",
            "Protein",
            "Fiber Content",
            "Glycemic Index"
        ]
    ]
)