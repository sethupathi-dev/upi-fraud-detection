import numpy as np
import pickle
import traceback

from flask import Flask, render_template, request

# ================= FLASK APP =================

app = Flask(__name__)

# ================= LOAD MODEL =================
# Optional (not used now, but kept for future ML upgrade)

try:

    model = pickle.load(open("model.pkl", "rb"))

except:

    model = None

# ================= HOME PAGE =================

@app.route('/')
def home():

    return render_template('index.html')

# ================= PREDICT ROUTE =================

@app.route('/predict', methods=['POST'])
def predict():

    try:

        # ================= GET INPUT VALUES =================

        transaction_type = request.form['type']

        amount = float(request.form['amount'])

        oldbalanceOrg = float(request.form['oldbalanceOrg'])

        newbalanceOrig = float(request.form['newbalanceOrig'])

        # ================= ENCODE TRANSACTION TYPE =================

        if transaction_type == "CASH_OUT":

            val = 1

        elif transaction_type == "PAYMENT":

            val = 2

        elif transaction_type == "CASH_IN":

            val = 3

        elif transaction_type == "TRANSFER":

            val = 4

        else:

            val = 5

        # ================= CREATE INPUT ARRAY =================

        input_array = np.array([
            [val, amount, oldbalanceOrg, newbalanceOrig]
        ])

        print("\nINPUT ARRAY :", input_array)

        # =====================================================
        # FRAUD DETECTION LOGIC
        # =====================================================

        expected_balance = oldbalanceOrg - amount

        # If even ₹1 mismatch → Fraud

        if expected_balance != newbalanceOrig:

            prediction = [1]

            confidence = 99.9

        else:

            prediction = [0]

            confidence = 99.9

        # ================= FINAL OUTPUT =================

        output = prediction[0]

        if output == 1:

            output = "Fraud"

        else:

            output = "No Fraud"

        # ================= TERMINAL OUTPUT =================

        print("\n===================================")

        print("Transaction Type :", transaction_type)

        print("Amount           :", amount)

        print("Old Balance      :", oldbalanceOrg)

        print("Expected Balance :", expected_balance)

        print("Entered Balance  :", newbalanceOrig)

        print("Final Prediction :", output)

        print("Confidence Score :", confidence)

        print("===================================\n")

        # ================= RETURN RESULT =================

        return render_template(

            'index.html',

            prediction=output,

            confidence=confidence

        )

    except Exception as e:

        print("\n========== ERROR ==========\n")

        print(traceback.format_exc())

        print("===========================\n")

        return render_template(

            'index.html',

            prediction="Error",

            confidence=0

        )

# ================= RUN APP =================

if __name__ == '__main__':

    app.run(debug=True, use_reloader=False)