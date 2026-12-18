"""What if 1% fails? TD Canada mobile support-demand simulator.
Public base: 8.8M active mobile users in Canada (FY2025).
"""
USERS=8_800_000
def simulate(failure_pct, repeat_pct=25):
    affected=USERS*failure_pct/100
    contacts=affected*(1+repeat_pct/100)
    return round(affected), round(contacts)
if __name__=="__main__":
    for p in [0.1,0.5,1,2,5]:
        a,c=simulate(p)
        print(f"{p}% failure -> {a:,} people affected, ~{c:,} support contacts (25% repeat)")
