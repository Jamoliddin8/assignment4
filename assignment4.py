def read_amount(text):
    text=text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    rain=int(text)
    if rain<1 or rain>4:
        raise ValueError("amount must be from 1 to 4")
    return rain
def sell(stock, part, amount):
    an=stock[part]
    if amount>an:
        raise ValueError(f"only {an} left")
    else:
        an=an-amount
        stock[part]=an
def handle_line(stock, line):
    part=line.split(":")
    if ":" not in line or len(part)!=2:
        raise ValueError("use the format 'part: amount'")
    name=part[0].lower().strip()
    amount=part[1]
    reverse=read_amount(amount)
    sell(stock, name, reverse)
    return (name, reverse)
stock = {"filter": 3, "bulb": 3, "wiper": 2, "mirror": 2}
sold={}
accepted=0
rejected=0
while True:
    sale=input("Enter a sale: ")
    salenew=sale.strip().lower()
    if salenew=="done":
        break
    try:
        part, amount=handle_line(stock, sale)
        sold[part]=sold.get(part, 0)+amount
        accepted+=1
        print(f"{sale} -> sold")
    except ValueError as error:
        rejected+=1
        print(f"{sale} -> {error}")
    except KeyError as error:
        rejected+=1
        b=salenew.split(":")[0].strip().lower()
        print(f"{sale} -> unknown part '{b}'")
print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")
best=0
better=None
if len(sold)==0:
    print("Sold: None")
else:
    print("Sold: ")
    for part, amount in sold.items():
        print(f"  {part}: {amount}")
        if amount>best:
            best=amount
            better=part
    print(f"Best seller: {better} ({best} pieces)")  
out=[]
for part, amount in stock.items():
    if amount==0:
        out.append(part)

if len(out)==0:
    print("Out of stock: None")
else:
    result=", ".join(out)
    print(f"Out of stock: {result}")

          

