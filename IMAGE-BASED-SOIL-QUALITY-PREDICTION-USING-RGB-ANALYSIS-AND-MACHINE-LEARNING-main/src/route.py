from flask import Flask , render_template, request
import pandas as pd

app = Flask(__name__)

csv_File = pd.read_csv(r"C:\IMAGE-BASED-SOIL-QUALITY-PREDICTION-USING-RGB-ANALYSIS-AND-MACHINE-LEARNING-main\src\predictions_output.csv")

df=pd.DataFrame(csv_File)

@app.route('/')

def index():
    data = df.to_dict(orient = 'records')
    columns = df.columns
    return render_template('index.html', data=data , columns = columns)

if __name__ == '__main__':
    app.run(debug=True)