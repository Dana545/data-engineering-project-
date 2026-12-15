#!/usr/bin/env python
# coding: utf-8

# In[1]:


#Milestone 2
import pandas as pd

df = pd.read_csv("countries_cleaned.csv")

df["area"] = pd.to_numeric(df["area"], errors="coerce")
df["area"] = df["area"].fillna(1.0)
for i in range(len(df)):
  if df.loc[i, "area"] <= 0:
    df.loc[i, "area"] = 1.0

num_borders = []
for i in range(len(df)):
  if "borders" in df.columns:
    val = str(df.loc[i, "borders"]).strip()
    if val == "" or val.lower() == "none" or val.lower() == "nan":
      num_borders.append(0)
    else:
      parts = val.split(",")
      count = 0
      for p in parts:
        if p.strip() != "":
          count = count + 1
      num_borders.append(count)
  else:
    num_borders.append(0)

df["num_borders"] = num_borders

num_currencies = []
for i in range(len(df)):
  if "currencies" in df.columns:
    val = str(df.loc[i, "currencies"]).strip()
    if val == "" or val.lower() == "none" or val.lower() == "nan":
      num_currencies.append(0)
    else:
      parts = val.split(",")
      count = 0
      for p in parts:
        if p.strip() != "":
          count = count + 1
      num_currencies.append(count)
  else:
    num_currencies.append(0)

df["num_currencies"] = num_currencies

num_languages = []
for i in range(len(df)):
  if "languages" in df.columns:
    val = str(df.loc[i, "languages"]).strip()
    if val == "" or val.lower() == "none" or val.lower() == "nan":
      num_languages.append(0)
    else:
      parts = val.split(",")
      count = 0
      for p in parts:
        if p.strip() != "":
          count = count + 1
      num_languages.append(count)
  else:
    num_languages.append(0)

df["num_languages"] = num_languages

is_landlocked = []
for i in range(len(df)):
  if df.loc[i, "num_borders"] == 0:
    is_landlocked.append(1)
  else:
    is_landlocked.append(0)

df["is_landlocked"] = is_landlocked

population_density = []
for i in range(len(df)):
  if "population" in df.columns:
    pop = pd.to_numeric(df.loc[i, "population"], errors="coerce")
    if pd.isna(pop):
      pop = 0.0
    density = pop / df.loc[i, "area"]
    population_density.append(density)
  else:
    population_density.append(0.0)

df["population_density"] = population_density

new_cols = [
    "num_borders",
    "num_currencies",
    "num_languages",
    "is_landlocked",
    "population_density",
]
for col in new_cols:
  df[col] = df[col].fillna(0)

df.to_csv("final_dataset.csv", index=False)
print("Saved final_dataset.csv! Total rows:", len(df))


# In[ ]:




