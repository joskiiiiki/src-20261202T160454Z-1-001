import sys; sys.path.insert(0, "../src")
import numpy as np, pandas as pd
import sessions
d = sessions.get_ins_data()
c = np.stack(d["close"].to_numpy()); y = d["returns"].to_numpy()
last = c[:, 49]
# check: does returns = close59/close49 - 1 ?
fb = sessions.get_ins_full_bars().pivot(index="session", columns="bar_ix", values="close")
print("ret def err", np.abs(fb[59].values/fb[49].values-1 - y).max(), np.abs(np.log(fb[59].values/fb[49].values) - y).max())
def ic(x): return np.corrcoef(x, y)[0,1]
for k in (1,3,5,10,25,49):
    print("mom", k, round(ic(last/c[:,49-k]-1),4))
print("ret std", y.std(), "first-half ret std", (c[:,49]/c[:,0]-1).std())
print("n headlines/session", d.headlines.map(len).describe())
print(d.headlines.iloc[0][:5])
