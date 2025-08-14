# print("thiis is main.py",__name__)
# from flask import Flask, request, render_template, url_for
# import joblib
# model = joblib.load('model.lb')


# app = Flask(__name__) 


# #route for the home page

# @app.route('/')
# def home():
#     return render_template('index.html')

# @app.route('/about')
# def about():
#     return render_template('about.html')


# @app.route('/contact')
# def contact():
#     return render_template('contact.html')

# @app.route('/project',methods=['GET', 'POST'])
# def predict():
#     if request.method == 'POST':
     
#      brand_name = request.form['brand_name']
#      owner =  request.form['owner']
#      age = request.form['age']
#      kms_driven = request.form['kms_driven']
#      power = request.form['power']
    
#      print("input columns for mode ",brand_name, owner, age, kms_driven, power)
#     dt2 = {'TVS': 0,
#    'Royal Enfield': 1,
#    'Triumph': 2,
#    'Yamaha': 3,
#    'Honda': 4,
#    'Hero': 5,
#    'Bajaj': 6,
#    'Suzuki': 7,
#    'Benelli': 8,
#    'KTM': 9,
#    'Mahindra': 10,
#    'Kawasaki': 11,
#    'Ducati': 12,
#    'Hyosung': 13,
#    'Harley-Davidson': 14,
#    'Jawa': 15,
#    'BMW': 16,
#    'Indian': 17,
#    'Rajdoot': 18,
#    'LML': 19,
#    'Yezdi': 20,
#    'MV': 21,
#    'Ideal': 22}
   
    
#     dt2
#     brand_name = dt2[brand_name]
#     print("brand_name after encoding", brand_name,owner, age, kms_driven, power)
#     lst = [brand_name, owner, age, kms_driven, power]
#     pred = model.predict([lst])
#     print("prediction of model", pred[0])




#     return render_template('project.html',prediction=pred[0])




# if __name__ == "__main__":
#     app.run(debug=True)


print("This is main.py", __name__)

from flask import Flask, request, render_template
import joblib

# Load the trained model
model = joblib.load('model.lb')

# Initialize the Flask app
app = Flask(__name__)

# Route for the home page
@app.route('/')
def home():
    return render_template('index.html')

# Route for the about page
@app.route('/about')
def about():
    return render_template('about.html')

# Route for the contact page
@app.route('/contact')
def contact():
    return render_template('contact.html')

# Route for the project/prediction page
@app.route('/project', methods=['GET', 'POST'])
def predict():
    if request.method == 'POST':
        # Retrieve form input
        brand_name = request.form.get('brand_name')
        owner = request.form.get('owner')
        age = request.form.get('age')
        kms_driven = request.form.get('kms_driven')
        power = request.form.get('power')

        print("Input received:", brand_name, owner, age, kms_driven, power)

        # Mapping dictionary for brand names
        brand_map = {
            'TVS': 0, 'Royal Enfield': 1, 'Triumph': 2, 'Yamaha': 3, 'Honda': 4,
            'Hero': 5, 'Bajaj': 6, 'Suzuki': 7, 'Benelli': 8, 'KTM': 9,
            'Mahindra': 10, 'Kawasaki': 11, 'Ducati': 12, 'Hyosung': 13,
            'Harley-Davidson': 14, 'Jawa': 15, 'BMW': 16, 'Indian': 17,
            'Rajdoot': 18, 'LML': 19, 'Yezdi': 20, 'MV': 21, 'Ideal': 22
        }

        # Convert brand name to numerical code
        brand_code = brand_map.get(brand_name)
        if brand_code is None:
            return render_template('project.html', prediction="❌ Unknown brand selected.")

        try:
            # Prepare input for prediction (convert to correct types)
            input_features = [
                int(brand_code),
                int(owner),
                int(age),
                float(kms_driven),
                float(power)
            ]

            # Make prediction
            prediction = model.predict([input_features])[0]
            print("Prediction result:", prediction)

            return render_template('project.html', prediction=prediction)

        except ValueError:
            return render_template('project.html', prediction="❌ Invalid input values.")

    # GET request: just render the form
    return render_template('project.html', prediction=None)

# Run the app
if __name__ == "__main__":
    app.run(debug=True)
