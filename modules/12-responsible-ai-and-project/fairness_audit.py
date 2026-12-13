# Each applicant: (group, actually qualified?, selected by the model?)
applicants = (
    [("A", 1, 1)] * 35 + [("A", 1, 0)] * 15 +
    [("A", 0, 1)] * 5 + [("A", 0, 0)] * 45 +
    [("B", 1, 1)] * 18 + [("B", 1, 0)] * 32 +
    [("B", 0, 1)] * 2 + [("B", 0, 0)] * 48
)

def rates(group):
    rows = [a for a in applicants if a[0] == group]
    selected = [a for a in rows if a[2] == 1]
    qualified = [a for a in rows if a[1] == 1]
    tp = [a for a in qualified if a[2] == 1]
    return {"selection rate": len(selected) / len(rows),
            "true positive rate": len(tp) / len(qualified),
            "precision": len(tp) / len(selected)}

A, B = rates("A"), rates("B")
for name in A:
    print(f"{name:<20} A: {A[name]:.0%}   B: {B[name]:.0%}")
ratio = B["selection rate"] / A["selection rate"]
print(f"\nselection-rate ratio B/A = {ratio:.2f}")
if ratio < 0.8:
    print("below 0.8: investigate possible bias against group B")
