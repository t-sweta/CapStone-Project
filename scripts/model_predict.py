
import pickle

def predict_model(sample_data, features):
    # model = get_model()
    with open("model/churn_model.pkl", "rb") as f:
      model = pickle.load(f)


    #for same order of columns in sample data
    sample_data = sample_data[features]

    predictions =  model.predict(sample_data)

    for i, pred in enumerate(predictions):
        if pred == 1:
            print(f"Customer {i + 1} is churned.")
        else:
            print(f"Customer {i + 1} is not churned.")

