import pandas as pd

FOOD_DATASET = "dataset/pred_food.csv"

food_df = pd.read_csv(FOOD_DATASET)

food_df.columns = food_df.columns.str.strip()

food_df["Suitable for Diabetes"] = (
    food_df["Suitable for Diabetes"]
    .astype(str)
    .str.strip()
    .str.lower()
)


def get_recommendation(prediction, glucose, bmi):

    result = {}

    diabetes_food = food_df[
        food_df["Suitable for Diabetes"].isin(
            ["1", "yes", "true", "y"]
        )
    ].copy()

    diabetes_food = diabetes_food.sort_values(
        by=["Fiber Content", "Glycemic Index"],
        ascending=[False, True]
    )

    healthy_food = food_df.sort_values(
        by=["Fiber Content", "Calories"],
        ascending=[False, True]
    )

    if prediction == 1:

        if glucose >= 180 or bmi >= 35:
            risk = "High"

        elif glucose >= 140 or bmi >= 30:
            risk = "Medium"

        else:
            risk = "Low"

        result = {
            "prediction": "Diabetic",
            "risk": risk,
            "exercise": "Walk 45 minutes daily",
            "water": "3 Litres/day",
            "avoid": [
                "Sugar",
                "Soft Drinks",
                "White Bread",
                "Cake",
                "Pastries",
                "Candy"
            ],
            "foods": diabetes_food.head(10)
        }

    else:

        if glucose >= 140 or bmi >= 30:
            risk = "Medium"

        else:
            risk = "Low"

        result = {
            "prediction": "Not Diabetic",
            "risk": risk,
            "exercise": "Walk 30 minutes daily",
            "water": "2.5 Litres/day",
            "avoid": [
                "Excess Sugar",
                "Cold Drinks",
                "Fast Food"
            ],
            "foods": healthy_food.head(10)
        }

    return result


if __name__ == "__main__":

    recommendation = get_recommendation(
        prediction=1,
        glucose=170,
        bmi=31
    )

    print("\nPrediction :", recommendation["prediction"])
    print("Risk :", recommendation["risk"])
    print("Exercise :", recommendation["exercise"])
    print("Water :", recommendation["water"])

    print("\nFoods To Avoid")
    for item in recommendation["avoid"]:
        print("-", item)

    print("\nRecommended Foods\n")

    print(
        recommendation["foods"][
            [
                "Food Name",
                "Calories",
                "Protein",
                "Fiber Content",
                "Glycemic Index"
            ]
        ]
    )