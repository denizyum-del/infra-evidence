from fractions import Fraction as F
def mix(s, short, long):
    return (1-s)*short+s*long

short, long = 100-F('98.6'), 100-F('88')
scenarios = [0, short, 5*short, 100, long]
print("Long share | zero | equal | x5 | maximum | observed mixture (%)")
for pct in [0, 10, 25, 30, 40, 50, 75, 100]:
    s = F(pct,100)
    vals = [mix(s,short,q) for q in scenarios]
    assert vals[0] <= vals[-1] <= vals[3]
    assert vals[-1] == 100-mix(s,100-short,100-long)
    print(f"{pct:3}% | " + " | ".join(f"{float(x):.3f}" for x in vals))
for limit in [3,5,7,10]:
    s = (limit-short)/(long-short)
    assert mix(s,short,long)==limit
    print(f"Limit {limit}% reached at {float(100*s):.2f}% long")
assert mix(F(1,2),short,long)==F('6.7')
assert mix(F(1,2),short,5*short)==F('4.2')
assert mix(F(1,2),F('1.35'),F('11.5'))>5
assert mix(F(1,2),F('1.45'),F('12.5'))<7
for m in [F('23'), F('8.7')]:
    print(f"METR: length errors {float(m)}%, without this error {float(100-m)}%")
