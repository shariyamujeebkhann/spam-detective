# Spam Detective 💌

A web app that predicts whether a message is spam, using Machine Learning.

**Live app:** https://spam-detective-b6c6jssdzkcajhjw52jjmg.streamlit.app/

## How it works
1. CountVectorizer turns words into numbers
2. A Naive Bayes model predicts spam or ham
3. The app shows the result and spam probability

## Tools
Python, pandas, scikit-learn, Streamlit

## Result
98.57% accuracy in an 80/20 train-test split

## Dataset
SMS Spam Collection (UCI Machine Learning Repository)

## Limitation
Trained on older English SMS, so it may miss Hinglish or UPI scams.
