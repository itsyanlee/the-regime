import numpy as np
from flask import Flask, request, jsonify
import pickle


app = Flask(__name__)
# Initialization from Firestore DB
cred = credentials.Certificate('key.json')
default_app = initialize_app(cred)
db = firestore.client()
product_ref = db.collection('products')
# We will need to add a pickle file containing the model


model = pickle.load(open('product.pkl','rb'))

def predict(input):
    # The completed model can be loaded here.
    prediction = model.predict(input)
    output = prediction[0]
    return jsonify(output)

@app.route('/product',methods=['POST'])
def products ():

# Data from the endpoint goes here:

    data = request.get_json(force=True)
    # gets JSON data from Api endpoint and calls the predict function
    output = predict(data)
    return output

@app.route('/update', methods=['POST', 'PUT'])
def update():

    try:
        id = request.json['id']
        product_ref.document(id).update(request.json)
        return jsonify({"success": True}), 200
    except Exception as e:
        return f"An Error Occured: {e}"
@app.route('/delete', methods=['GET', 'DELETE'])
def delete():

    try:
        # Check for ID in URL query
        product_id = request.args.get('id')
        product_ref.document(product_id).delete()
        return jsonify({"success": True}), 200
    except Exception as e:
        return f"An Error Occured: {e}"




port = int(os.environ.get('PORT', 8080))
if __name__ == '__main__':
    app.run(threaded=True, host='0.0.0.0', port=port)

