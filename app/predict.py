from app.load_model import load_model, predict

# Change these values to predict for another person
SAMPLE = {
    "Age": 45,
    "Diabetes": 0,
    "BloodPressureProblems": 0,
    "AnyTransplants": 0,
    "AnyChronicDiseases": 0,
    "Height": 170,
    "Weight": 70,
    "KnownAllergies": 0,
    "HistoryOfCancerInFamily": 0,
    "NumberOfMajorSurgeries": 0,
}

if __name__ == "__main__":
    model = load_model()
    print(model)
    print(f"Predicted premium: {predict(model, SAMPLE):.2f}")