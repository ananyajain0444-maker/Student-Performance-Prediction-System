def predict_result(model, features):
    prediction = model.predict([features])[0]
    return prediction