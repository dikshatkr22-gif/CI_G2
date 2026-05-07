import numpy as numpy
import pandas as pd 
from sklearn.linear_model import LinearRegression
import joblib

X=np.random.rand(100,1)
y2*X+1

model=LinearRegression()
model.fit(X,y)
joblib.dump(model,'src/model.pk1')

print("model trained successfully")