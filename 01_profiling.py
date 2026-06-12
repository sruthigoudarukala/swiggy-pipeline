import pandas as pd
from ydata_profiling import ProfileReport

df = pd.read_csv("swiggy_customer_data.csv")

print("Shape:", df.shape)
print(df.head(3))

profile = ProfileReport(df, title="Swiggy Customer Profile", minimal=True)
profile.to_file("swiggy_profile_report.html")

print("Done! Open swiggy_profile_report.html in your browser.")