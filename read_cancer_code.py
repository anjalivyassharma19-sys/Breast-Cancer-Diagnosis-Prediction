#!/usr/bin/env python
# coding: utf-8

# In[8]:


import pandas as pd

df=pd.read_csv("data-cancer.csv")

print(df)


# In[ ]:





# In[9]:


print(df.isnull().sum())


# In[13]:


print("duplicates:",df["id"].duplicated().sum())


# In[15]:


data=df.drop(columns=["id"])
print(data)


# In[28]:


from sklearn.preprocessing import LabelEncoder

LE=LabelEncoder()
data["diagnosis"] =LE.fit_transform(data["diagnosis"])
print(data)


# In[29]:


print(LE.classes_)
print(data.head)


# In[32]:


data=data.drop(columns=["data"])
print(data)


# In[33]:


print(data)


# In[46]:


Features= ["Radius_mean","Texture_mean","perimeter_mean","area_mean","smoothness_mean",
           "compactness_mean","concavity_mean","concave points_mean","symmetry_mean","radius_worst",
           "texture_worst","perimeter_worst","area_worst","smoothness_worst",
           "compactness_worst","concavity_worst","concave points_worst", "symmetry_worst","fractal_dimension_worst"]


# In[1]:


print(Features)


# In[48]:


print(data.columns)


# In[49]:


X= data[Features]


# In[50]:


print(X.isna().sum())


# In[54]:


Y= data["diagnosis"]
print(Y)


# In[55]:


print(Y.isna().sum())


# In[66]:


from sklearn.model_selection import train_test_split

X_train,X_test,Y_train,Y_test= train_test_split(X,Y,test_size=0.2,random_state=42)

from sklearn.linear_model import LogisticRegression

LR=LogisticRegression(max_iter=2000)
Model=LR.fit(X_train,Y_train)
prediction=Model.predict(X_test)
print(prediction)


# In[67]:


# import numpy as np

# from sklearn.metrics import mean_squared_error

# RMSE=np.sqrt(mean_squared_error(Y_test,prediction))
# print(RMSE)
             


# In[69]:


# RMSE_percent=(RMSE/Y_test.mean())*100

# print(RMSE_percent)


# In[72]:


# For CLassification 

from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,confusion_matrix

print("Accuracy:", accuracy_score(Y_test,prediction))
print("precision:", precision_score(Y_test,prediction))
print("Recall Score:",recall_score(Y_test,prediction))
print("F1_score:", f1_score(Y_test,prediction))
print("Confusion Metrix:", confusion_matrix(Y_test,prediction))

