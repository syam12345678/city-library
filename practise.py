import pandas as pd
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Syam@95810",
    database="passports"
)

df = pd.read_sql("SELECT * FROM passport_applicants" , conn)
print(df.shape)
print("\n")
print(df.head())
print("\n")

print(df.columns,"  is the column names")
print("\n")

print(df.dtypes," is datatypes of columns")
print("\n")

print(df.describe()," is the statistical summary of the data")
print("\n")

print(df.info()," is the concise summary of the DataFrame")
print("\n")

print(df.isnull().sum()," is the count of missing values in each column")

print("\n")

print(df["gender"].value_counts(),"is gender count")
print("\n")
print(df["spouse_name"].isnull().sum()," is the count of missing values in spouse_name column")
print("\n")
print(df["spouse_name"].fillna("No Spouse", inplace=False)," is the spouse_name column with missing values filled with 'No Spouse'")
print("\n")
print(df[df["gender"]=="M"]," is the rows where gender is Male")
print("\n")
print(df[df["gender"]=="F"]," is the rows where gender is Female")

print("\n")
df["full_name"] = df["fname"]+" "+df["lname"]
print(df["full_name"].head().str.title()," is the full_name column created by concatenating fname and lname")
print("\n")
print(df.dtypes," is the schema of the DataFrame")
print("\n")
print(df[["city","state"]].head().apply(lambda i: i.str.upper())," is the city and state columns converted to uppercase")
print("\n")
df["spouse_name"] = df["spouse_name"].fillna("no spouse")
print(df["spouse_name"].head()," is the spouse_name column with missing values filled with 'no spouse'")
print("\n")
print(df.head(20)," is the first 20 rows of the DataFrame")
print("\n")
print(df["spouse_name"].isnull().sum()," is the count of missing values in spouse_name column after filling missing values" )
print("\n")
print(df["spouse_age"].isnull().sum()," is the count of missing values in spouse_age column")
print("\n")
print(df["spouse_age"].fillna(1.1, inplace=True)," is the spouse_age column with missing values filled with 0")
print("\n")
print(df["spouse_age"].isnull().sum()," is the count of missing values in spouse_age column after filling missing values")
print("\n")
print(df.head(20)," is the first 20 rows of the DataFrame after filling missing values in spouse_name and spouse_age columns")  
print("\n")
print(df.dtypes," is the datatypes of columns after filling missing values")
print(df[df["state"]=="Andhra Pradesh"].head(20)," is the rows where state is Andhra Pradesh")

print("\n")
print(df[df["id"].isin([30,62,95,107])]," is the rows where id is in the list [30,62,95,107]")
print("\n")

print(df[df["spouse_age"]>30].head(20)," is the rows where age is greater than 30")
print("\n")

print(df[df["married"]==True].head(20)," is the rows where married is True")
print("\n")
print(df[ (df["married"] ==False) & (df["gender"] == "F")].head(20)," is the rows where married is False and gender is female ")
print("\n")

print(df[ (df["married"] ==False) & (df["gender"] == "M")].head(20)," is the rows where married is False and gender is male ")
print("\n")

df[["date_of_last_passport","dob"]] = df[["date_of_last_passport","dob"]].apply(pd.to_datetime)
print(df[df["date_of_last_passport"] >= pd.to_datetime("2020-01-01")].head(20)," is the rows where date_of_last_passport_issue is on or after 2020-01-01")
print(df[df["date_of_last_passport"] >= pd.to_datetime("2020-01-01")].head(20)," is the rows where date_of_last_passport_issue is on or after 2020-01-01")
print(df.dtypes)
print("\n")
print(df["date_of_last_passport"].sort_values(ascending=False).head(20)," is the date_of_last_passport column sorted in ascending order")

print("\n")
print(df.sort_values(by = "date_of_last_passport", ascending=False).head(200)," is the DataFrame sorted by date_of_last_passport in descending order")
print("\n")
print(df.sort_values(by=["state","city"],ascending=[True,True]).head(20)," is the DataFrame sorted by state and city in ascending order")
print("\n")
print(df.sort_values(by=["created_at"], ascending=False).head(10)," is the DataFrame sorted by created_at in descending order means top 10 most recently created records")
print("\n")
print(df.groupby("state").count()," is the count of records for each state")
print("\n")
print(df.groupby("state")[["id","fname"]].count()," is the count of records for each state using id column")
print("\n")
print(df.groupby("state")["id"].count().sort_values(ascending=False)," is the count of records for each state sorted in descending order")
print("\n")

print(df.groupby("state")["spouse_age"].mean()," is the average spouse_age for each state")
print("\n")
print(df.groupby(["state","married","gender"]).size().unstack(fill_value=0)," is the count of records for each state and married status")
print("\n")

passport_issued_before_2015 = df[df["date_of_last_passport"] < pd.to_datetime("2015-01-01")]
print(passport_issued_before_2015.head(20)," is the rows where date_of_last_passport_issue is before 2015-01-01")
print("\n")
states_renewal = passport_issued_before_2015.groupby(["state"]).size().reset_index(name="renewal_count")
print(states_renewal," is the count of records for each state where date_of_last_passport_issue is before 2015-01-01 means need renewal")
print("\n")
five_most_need_renewal = states_renewal.sort_values(by="renewal_count", ascending=False).head(5).reset_index(drop=True)
print(five_most_need_renewal)
five_most_need_renewal.to_csv("five_most_need_renewal.csv", index=False)
print("\n")
print(df.columns," is the column names of the DataFrame")
def get_initials(name):
    words = name.split()
    intials = ""
    for word in words:
        intials += word[0].upper()
    return intials
df["spouse_initials"] = df["spouse_name"].apply(get_initials)
print(df[["spouse_name","spouse_initials"]])

df["passport_validity_years"] = pd.merge(df["date_of_last_passport"], df["dob"], how="left", left_index=True, right_index=True).apply(lambda x: (x["date_of_last_passport"] - x["dob"]).days / 365, axis=1)
print(df[["date_of_last_passport","dob","passport_validity_years"]].head(20)," is the passport_validity_years column calculated as the difference between date_of_last_passport and dob in years")
print(df["date_of_last_passport"].isnull().sum()," is the count of missing values in date_of_last_passport column"  )