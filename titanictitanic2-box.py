import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Titanic Dataset.csv")
print(df.head(10))
print(df.info())

print(df.isnull().sum())

sns.set_style("whitegrid")

sns.countplot(x = "Survived", data=df)
plt.show()

sns.countplot(x="Gender", data=df, palette="winter")
plt.show()

sns.countplot(x="Survived", data=df, palette="winter")
plt.show()

sns.countplot(x="Gender", data=df, hue="Survived",palette="winter")
plt.show()


sns.countplot(x="Embarked", data=df)
plt.show()

sns.countplot(x="Embarked", data=df)
plt.xticks(rotation = 30, fontsize =20)
plt.show()