from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from SplitData import createmodel
from urllib.parse import urlparse
from django.contrib.auth.models import User
import numpy as np
from test import FEATURE_COLUMNS, featureExtraction, feature_report
import pandas as pd
from joblib import load
model = load('./model.joblib')

# Create your views here.

def predict(request):
    if request.method=="POST":
        input_url=request.POST['url1']
        features=[featureExtraction(input_url)]
        df = pd.DataFrame(features, columns=FEATURE_COLUMNS)
        detect_url=model.predictURL(df)
        prediction = model._most_common_label(detect_url[0])
        if prediction==0:
            predictions = 'Legitimate URL'
        else:
            predictions = 'Phishing URL'
        accuracy=model.accuracyURL(detect_url)
        return render(request,'index.html',{'output1':predictions,'accuracy':accuracy})
    return render(request, 'index.html')


def login_view(request1):
    if request1.method=="POST":
        username = request1.POST['username']
        password = request1.POST['password']
        errormsg="Invalid usernaem and password"
        user = User.objects.filter(username=username).first()
        if user is not None and user.check_password(password):
            print('User exists and password is correct')
            return render(request1, 'adminpanel.html')
        else:
            print('Invalid username or password') 
            return render(request1, 'admin.html',{'errmsg':errormsg})

    return render(request1, 'admin.html')



def adminpanel(request):
    if request.method=="POST":
        n_trees=int(request.POST['n_trees'])
        n_feat=int(request.POST['n_feat'])
        max_depth=int(request.POST['max_depth'])
        model="Model created successfully"
        createmodel(n_trees,n_feat,2,max_depth)
        return render(request,'adminpanel.html',{'out':model})
    
def extractfeat(request):
    if request.method=="POST":
        input_url=request.POST['url1']
        input_url1=urlparse(input_url).netloc
        features=featureExtraction(input_url)
        readable_features=feature_report(input_url)

        return render(request,'adminpanel.html',{
            'feature_vector': features,
            'feature_report': readable_features,
            'url':input_url1
        })
    return render(request, 'adminpanel.html')

def predictURL(request):
    if request.method=="POST":
        input_url=request.POST['url1']
        features=[featureExtraction(input_url)]
        df = pd.DataFrame(features, columns=FEATURE_COLUMNS)
        detect_url=model.predictURL(df)
        prediction = model._most_common_label(detect_url[0])
        if prediction==0:
            predictions = 'Legitimate URL'
        else:
            predictions = 'Phishing URL'
        confidence = model.accuracyURL(detect_url)
        return render(request,'adminpanel.html',{'output1':predictions, 'confidence': confidence})
    return render(request, 'adminpanel.html')