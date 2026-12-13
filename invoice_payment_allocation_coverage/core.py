
from collections import Counter

def run(data):
    totals={}
    for kind in ("paid","allocated"):
        rows=data[kind]
        if not isinstance(rows,list) or len(rows)>10000:
            raise ValueError("rows")
        counts=Counter()
        for row in rows:
            currency,amount=row["currency"],row["minor_units"]
            if not isinstance(currency,str) or len(currency)!=3 or type(amount) is not int or not 0<=amount<=10**12:
                raise ValueError("payment")
            counts[currency]+=amount
        totals[kind]=counts
    paid,used=totals["paid"],totals["allocated"]
    return {"currencies":[dict(currency=c,paid=paid.get(c),allocated=used.get(c,0),
                               unallocated=paid[c]-used[c] if c in paid else None)
                          for c in sorted(paid.keys()|used.keys())]}
