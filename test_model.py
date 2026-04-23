from model import train_model

def test_model():
    model = train_model()
    pred = model.predict([[5]])
    assert int(pred[0]) == 10