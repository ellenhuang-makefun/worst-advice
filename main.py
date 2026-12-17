import os
entry = (
    'My accountant said, "Receipts are for people '
    'who expect audits"; the auditor '
    'brought his own chair.'
)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(entry)
print(entry)
