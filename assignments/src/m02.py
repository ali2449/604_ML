SPEC = dict(
    num=2,
    file="Module3.html",
    nb_name="Module02_Assignment.ipynb",
    title="Analyze an E-commerce A/B Test",
    points=100,
    est_time="4 to 5 hours",
    datasets=[("data/m02_ab_test_ecommerce.csv",
               "10,000 synthetic visitors to an online store, randomly shown page version A or B, with device, visits, time on site, add-to-cart, conversion and revenue.")],
    overview="An online store tested a new product page (version B) against the current one (version A). "
             "You will describe the data, handle outliers, compare sampling methods, run the hypothesis tests, "
             "and write a recommendation the product manager can act on.",
    objectives=[
        "Summarize data with measures of center, spread and shape, and explain when the median tells a better story than the mean.",
        "Detect outliers with the z-score and IQR rules and justify what to do with them.",
        "Compare simple random and stratified sampling by their variability.",
        "Run and interpret a two-proportion z-test, a confidence interval and a power calculation.",
    ],
    setup_code='''import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m02_ab_test_ecommerce.csv")
print(df.shape)
df.head()''',
    tasks=[
        dict(title="Describe the experiment", points=15,
             text="Summarize the two groups before testing anything.",
             items=["Count visitors per group and check that the split is close to 50/50.",
                    "For each group, report the conversion rate, add-to-cart rate, mean and median revenue, and mean time on site.",
                    "Report the share of visitors with zero revenue, and explain why mean revenue and median revenue differ so much.",
                    "Plot the distribution of <code>time_on_site_min</code> for each group on one labeled chart."],
             code='''# 1.1 Visitors per group
# TODO

# 1.2 Summary table by group (conversion, add-to-cart, mean/median revenue, mean time on site)
summary = None  # TODO: df.groupby("group").agg(...)
print(summary)

# 1.3 Share of zero-revenue visitors
# TODO

# 1.4 Overlaid histograms of time on site, one per group
# TODO''',
             questions=["Is the split balanced enough to trust the comparison? What would worry you if it were 60/40?"]),
        dict(title="Find and handle outliers", points=15,
             text="Look for unusual values in <code>time_on_site_min</code>.",
             items=["Flag outliers with the z-score rule (|z| &gt; 3) and with the 1.5 &times; IQR rule. Report how many each rule flags and the cut-off values.",
                    "Show a box plot of time on site by device.",
                    "Decide whether to keep, cap or remove the flagged visits for the analysis in Task 4, and apply your choice to a new DataFrame <code>df_clean</code>."],
             code='''x = df["time_on_site_min"]

# 2.1 z-score rule and IQR rule
z_outliers = None    # TODO: boolean Series
iqr_outliers = None  # TODO: boolean Series

# 2.2 Box plot by device
# TODO

# 2.3 Your decision: keep, cap (winsorize) or remove
df_clean = df.copy()  # TODO: apply your choice''',
             questions=["Which rule is more suitable for this variable, and why? Justify your keep/cap/remove decision in two or three sentences."]),
        dict(title="Compare sampling methods", points=15,
             text="Suppose the analytics team can only afford to review 2% of visitors.",
             items=["Draw 300 simple random samples of 200 visitors each and record the conversion rate of each sample.",
                    "Draw 300 stratified samples (2% from each device) and record the conversion rate of each.",
                    "Report the mean and standard deviation of the 300 estimates for each method, and plot both sets of estimates on one chart."],
             code='''true_rate = df["converted"].mean()

# 3.1 Simple random samples
srs_rates = []  # TODO: loop 300 times with random_state=i

# 3.2 Stratified samples by device
strat_rates = []  # TODO: df.groupby("device").sample(frac=0.02, random_state=i)

# 3.3 Compare the spread, then plot both distributions
# TODO''',
             questions=["Which method gives a more precise estimate here, and why does stratifying by device help (or not)?"]),
        dict(title="Test the hypotheses", points=30,
             text="Decide whether version B changed the conversion rate.",
             items=["Write the null and alternative hypotheses for conversion in words and in symbols.",
                    "Run a two-proportion z-test. Report z, the p-value, the absolute and relative lift, and a 95% confidence interval for the difference (B &minus; A).",
                    "Repeat the conversion comparison within each device. Is the direction of the effect the same everywhere?",
                    "Test whether mean revenue per visitor differs between groups with Welch's t-test, and also with a bootstrap 95% CI (2,000 resamples). Compare the two conclusions."],
             code='''# 4.1 Hypotheses: write them in the markdown cell below

# 4.2 Two-proportion z-test and 95% CI for (B - A)
z_stat, p_value = None, None  # TODO: proportions_ztest(...)
ci_low, ci_high = None, None  # TODO: confint_proportions_2indep(...)

# 4.3 Conversion by device and group
by_device = None  # TODO
print(by_device)

# 4.4 Revenue: Welch's t-test and bootstrap CI
# TODO: stats.ttest_ind(a, b, equal_var=False)
# TODO: bootstrap the difference in means''',
             questions=["State your hypotheses (4.1).",
                        "Interpret the p-value and the confidence interval in plain language for a manager who has never taken statistics.",
                        "Why can the revenue test and the conversion test reach different conclusions?"]),
        dict(title="Power and recommendation", points=25,
             text="Plan the next test and advise the business.",
             items=["Using the observed conversion rates, compute how many visitors per group a new test would need to detect the same lift with 80% power at &alpha; = 0.05.",
                    "Compute the same for a lift half as large, and explain the difference.",
                    "Write a recommendation memo (150 to 250 words): ship B, keep A, or run another test. Include the evidence, the uncertainty and one risk."],
             code='''rate_a = None  # TODO: observed conversion rate of A
rate_b = None  # TODO: observed conversion rate of B

# 5.1 Visitors per group for the observed lift
n_needed = None  # TODO: NormalIndPower().solve_power(effect_size=proportion_effectsize(rate_b, rate_a), alpha=0.05, power=0.8)

# 5.2 Visitors per group for half the lift
n_needed_half = None  # TODO
print(n_needed, n_needed_half)''',
             questions=["Write your recommendation memo."]),
    ],
    deliverables=[
        "Your completed <code>Module02_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "Answers in the <b>Your answer</b> cells, including the memo in Task 5.",
        "All charts with titles, axis labels and legends where groups are compared.",
    ],
    rubric=[
        ("1. Describe the experiment", 15, "Correct group summary and zero-revenue share; clear chart; sensible answer about balance."),
        ("2. Outliers", 15, "Both rules applied with correct cut-offs; box plot; a justified decision applied to <code>df_clean</code>."),
        ("3. Sampling", 15, "Both sampling loops correct; spreads compared numerically and visually; correct explanation."),
        ("4. Hypothesis tests", 30, "Correct hypotheses, z-test, CI, device breakdown and revenue tests; plain-language interpretation."),
        ("5. Power and memo", 25, "Correct sample sizes and explanation; memo makes a clear, evidence-based recommendation with uncertainty and a risk."),
    ],
)
