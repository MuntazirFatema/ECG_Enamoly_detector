from flask import Flask ,render_template,request 
import pickle
import pandas as pd
import numpy as np
app=Flask(__name__)
##load model and pca
model=pickle.load(open('ecg_model.pkl' ,'rb'))
pca=pickle.load(open('pca.pkl' ,'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    file=request.files['file']
    df = pd.read_csv(file, header=None)  # add header=None too!
    df = df.iloc[:, :-1]  
    df_pca=pca.transform(df)
    predictions=model.predict(df_pca)
    class_names = {
        0: 'Normal',
        1: 'Supraventricular Ectopy',
        2: 'Ventricular Ectopy',
        3: 'Fusion Beat',
        4: 'Unclassified'
    }
    from collections import Counter
    counts=Counter(predictions)
    summary={}
    for class_num,count in counts.items():
     class_label=class_names[class_num]
     percentage = round((count / len(predictions)) * 100, 2)
     summary[class_label] = f"{count} ({percentage}%)"
    total = len(predictions)

    return render_template('index.html', 
                      summary=summary, 
                      total=total)

if __name__ == '__main__':
    app.run(debug=True)
