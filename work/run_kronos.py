import sys; sys.path.insert(0, "../src")
import numpy as np, pandas as pd, torch
import sessions
from kronos import Kronos, KronosTokenizer, KronosPredictor

which, n, scale_name = sys.argv[1], int(sys.argv[2]), "NeoQuasar/Kronos-small"
tok = KronosTokenizer.from_pretrained("NeoQuasar/Kronos-Tokenizer-base")
model = Kronos.from_pretrained(scale_name)
dev = "mps" if torch.backends.mps.is_available() else "cuda:0" if torch.cuda.is_available() else "cpu"
pred = KronosPredictor(model, tok, device=dev, max_context=512)

d = sessions.get_ins_data() if which == "ins" else sessions.get_oos_data()
d = d.iloc[:n] if n > 0 else d
ts = pd.date_range("2024-01-01 09:30", periods=60, freq="5min")
B = 64
out = []
for i in range(0, len(d), B):
    ch = d.iloc[i:i+B]
    dfs = [pd.DataFrame({k: r[k] for k in ("open","high","low","close")}).assign(volume=0.0) for _, r in ch.iterrows()]
    xs = [pd.Series(ts[:50]) for _ in dfs]; ys = [pd.Series(ts[50:]) for _ in dfs]
    res = pred.predict_batch(dfs, xs, ys, pred_len=10, T=1.0, top_p=0.9, sample_count=8, verbose=False)
    out += [float(r["close"].iloc[-1] / df["close"].iloc[-1] - 1) for r, df in zip(res, dfs)]
    print(i, flush=True)
d = d.assign(pred=out)
if which == "ins":
    print("corr", np.corrcoef(d.pred, d.returns)[0,1])
else:
    sessions.write_submission(prediction_df=d, path="predictions.csv")
