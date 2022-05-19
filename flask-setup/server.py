import numpy as np
from flask import Flask, request, jsonify
import pickle


app = Flask(__name__)

# We will need to add a pickle file containing the model here :

model = pickle.load(open('product.pkl','rb'))


@app.route('/product',methods=['POST'])

#Comparison function for products  goes here: 

def products ():

# Data from the POST request goes here: 

    data = request.get_json(force=True)
    # there will be a function called predict that takes in the data an returns an accuracy score :
    output = predict(data)





   

