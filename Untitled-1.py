word=["苹果", "香蕉", "苹果", "橙子", "香蕉", "苹果", "葡萄"]
def counts(word):
    counts_key={}
    for n in word:
        counts_key[n]=counts_key.get(n,1) + 1
    return counts_key
print(counts(word))
conscuense=counts(word)
def top(conscuense,n):
    cons=sorted(conscuense.items(),key=lambda x:x[1],reverse=True)
    for i in range(n):{
        print(cons[i])
    }
top(conscuense,2)
for k,v in conscuense.items():
    print(f"{k}有{v}个  {'#'*v}")

def top11(conscuense,n):
    cons=sorted(conscuense.items(),key=lambda x:x[1],reverse=True)
    for i in range(n):{
        print(cons[i])
    }