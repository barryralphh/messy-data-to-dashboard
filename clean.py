import pandas as pd, json
raw=pd.read_csv("data/sales_raw.csv",dtype=str)
log={"raw_rows":len(raw)}
df=raw.drop_duplicates(); log["duplicates_removed"]=len(raw)-len(df)
def pdate(s):
    for f in ("%Y-%m-%d","%d/%m/%Y","%d-%b-%y"):
        try: return pd.to_datetime(s,format=f)
        except: pass
    return pd.NaT
df["date"]=df["date"].map(pdate)
df["store"]=df["store"].str.strip().str.title()
df["product"]=df["product"].str.strip().str.title()
df["price"]=pd.to_numeric(df["price"].str.replace("$","",regex=False),errors="coerce")
df["qty"]=pd.to_numeric(df["qty"],errors="coerce")
log["missing_qty_dropped"]=int(df.qty.isna().sum())
log["returns_kept_as_refunds"]=int((df.qty<0).sum())
df=df.dropna(subset=["qty","date","price"])
df["payment"]=df["payment"].replace({"":"Unknown","N/A":"Unknown"}).fillna("Unknown").str.title()
df["revenue"]=df.qty*df.price
log["clean_rows"]=len(df)
df.to_csv("data/sales_clean.csv",index=False)
m=df.groupby(df.date.dt.to_period("M"))["revenue"].sum()
out={"log":log,"total":float(df.revenue.sum()),
 "monthly":{str(k):float(v) for k,v in m.items()},
 "by_product":df.groupby("product").revenue.sum().sort_values(ascending=False).round(0).to_dict(),
 "by_store":df.groupby("store").revenue.sum().sort_values(ascending=False).round(0).to_dict(),
 "by_payment":df.groupby("payment").revenue.sum().sort_values(ascending=False).round(0).to_dict(),
 "aov":float(df.revenue.mean())}
json.dump(out,open("data/metrics.json","w"),indent=1)
print(json.dumps(out,indent=1))
