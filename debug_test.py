from test import featureExtraction
import pandas as pd
from joblib import load

# Test with legitimate domains
test_urls = [
    'https://www.google.com',
    'https://www.facebook.com',
    'https://www.youtube.com',
    'https://github.com'
]

model = load('./model.joblib')

for url in test_urls:
    print(f"\n\nTesting: {url}")
    print("=" * 60)
    features = featureExtraction(url)
    print(f"Extracted Features: {features}")
    
    df = pd.DataFrame([features], columns=['Have_IP', 'Have_At', 'URL_Length', 'URL_Depth','Redirection', 
                  'https_Domain', 'TinyURL', 'Prefix/Suffix', 'DNS_Record', 'Web_Traffic', 
                  'Domain_Age', 'Domain_End', 'iFrame', 'Mouse_Over','Right_Click', 'Web_Forwards'])
    
    detect_url = model.predictURL(df)
    predictions = [model._most_common_label(pred) for pred in detect_url]
    
    result = 'Legitimate' if predictions[0] == 0 else 'Phishing'
    print(f"Prediction: {result}")
    print(f"All tree votes: {detect_url}")
