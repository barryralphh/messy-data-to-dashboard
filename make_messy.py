import random, csv, datetime as dt, os
random.seed(7)
os.makedirs("data", exist_ok=True)
prods={"Chai Latte":5.5,"Drip Coffee":3.25,"Cold Brew":5.0,"Brownie":3.75,"Breakfast Sandwich":7.5,"Cappuccino":4.75}
stores=["Austin","Denver","Portland","Raleigh"]
rows=[]
d0=dt.date(2026,1,1)
for i in range(2400):
    d=d0+dt.timedelta(days=random.randint(0,300))
    p=random.choice(list(prods))
    q=random.randint(1,6)
    s=random.choice(stores)
    fmt=random.choice(["%Y-%m-%d","%d/%m/%Y","%d-%b-%y"])
    rows.append({"order_id":1000+i,"date":d.strftime(fmt),"store":random.choice([s,s.lower(),s.upper()," "+s]),
      "product":random.choice([p,p.lower(),p+" "]),"qty":random.choices([q,str(q),"",-q],weights=[70,24,3,3])[0],
      "price":random.choice([prods[p],prods[p],f"${prods[p]}",float(prods[p])]),"payment":random.choice(["Apple Pay","apple pay","Cash","card","Card","N/A",""])})
rows+=random.sample(rows,90)  # duplicates
random.shuffle(rows)
w=csv.DictWriter(open("data/sales_raw.csv","w",newline=""),fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
print(len(rows))
