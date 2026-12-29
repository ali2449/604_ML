# title: 6. How many visitors does an A/B test need? (power analysis)
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

baseline = 0.11          # current conversion rate
analysis = NormalIndPower()

print("Visitors needed PER GROUP (alpha = 0.05, power = 0.80):")
for lift in [0.005, 0.01, 0.015, 0.02, 0.03]:
    effect = proportion_effectsize(baseline + lift, baseline)   # Cohen's h
    n = analysis.solve_power(effect_size=effect, alpha=0.05, power=0.80, alternative="two-sided")
    print(f"  detect {baseline:.0%} -> {baseline + lift:.1%}:  {n:>8,.0f}")

# Smaller effects need far more data: halving the lift roughly quadruples n.
