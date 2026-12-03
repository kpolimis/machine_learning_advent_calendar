# download_datasets_all.py
import os
from pathlib import Path

DATA_DIR = Path("./datasets")
DATA_DIR.mkdir(exist_ok=True)

# Week 2 House Prices
os.system(
    "kaggle competitions download -c house-prices-advanced-regression-techniques -p ./datasets/week2_house_prices"
)

# Week 3 Disaster Tweets (Kaggle)
os.system(
    "kaggle datasets download -d paultimothymooney/disaster-tweets -p ./datasets/week3_cifar_disaster"
)

# Week 4 Titanic
os.system("kaggle competitions download -c titanic -p ./datasets/week4_titanic")

# Week 5 Credit Card Fraud
os.system("kaggle datasets download -d mlg-ulb/creditcardfraud -p ./datasets/week5_creditcard")

# Week 6 Jigsaw Unintended Bias
os.system(
    "kaggle competitions download -c jigsaw-unintended-bias-in-toxicity-classification -p ./datasets/week6_jigsaw"
)
