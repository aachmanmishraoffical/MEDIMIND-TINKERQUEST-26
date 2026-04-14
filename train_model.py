from model import train_model, save_model, FEATURE_NAMES


if __name__ == "__main__":
    model, importance = train_model()
    save_model(model)
    print("Model saved to models/diabetes_rf.pkl")
    if importance is not None:
        print("Top features:")
        for name, value in sorted(
            zip(FEATURE_NAMES, importance), key=lambda item: item[1], reverse=True
        )[:5]:
            print(f"  {name}: {value:.3f}")
