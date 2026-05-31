transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "
transaction = transaction.strip()
transaction = transaction.split("|")
name = transaction[0]
id = transaction[1]
price = int(transaction[2])
status = transaction[3]

name = name.title()
status = status.upper()
price = f"{price:,}"   

print(price)



