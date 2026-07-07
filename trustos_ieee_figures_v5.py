"""
TrustOS IEEE Camera Ready Figure Generator

Input:
- trustos_all_runs_results.csv
- trustos_trust_evolution_final.csv
- trustos_governance_distribution_final.csv

Output:
Fig1 Trust Evolution
Fig2 Statistical Benchmark Comparison
Fig3 Runtime Governance Distribution
Fig4 Trust Recovery Curve
"""


import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os



# ==================================================
# IEEE Style
# ==================================================

plt.rcParams.update({

    "font.family":"Times New Roman",

    "font.size":8,

    "axes.labelsize":8,

    "axes.titlesize":9,

    "legend.fontsize":7,

    "xtick.labelsize":7,

    "ytick.labelsize":7

})


OUTPUT="figures"

os.makedirs(
    OUTPUT,
    exist_ok=True
)


SIZE=(3.5,2.4)



# ==================================================
# Load Data
# ==================================================

raw=pd.read_csv(
    "trustos_all_runs_results.csv"
)


trust=pd.read_csv(
    "trustos_trust_evolution_final.csv"
)


gov=pd.read_csv(
    "trustos_governance_distribution_final.csv"
)





# ==================================================
# Fig 1
# Trust Evolution
# ==================================================


plt.figure(
    figsize=SIZE
)


plt.plot(

    trust["Episode"],

    trust["TrustScore"],

    linewidth=1

)


plt.xlabel(
    "Episode"
)


plt.ylabel(
    "Trust Score"
)


plt.title(
    "Trust Score Evolution During Runtime Execution"
)


plt.grid(True)


plt.tight_layout()



plt.savefig(

    f"{OUTPUT}/Fig1_trust_evolution.pdf",

    bbox_inches="tight"

)


plt.savefig(

    f"{OUTPUT}/Fig1_trust_evolution.png",

    dpi=300,

    bbox_inches="tight"

)


plt.close()







# ==================================================
# Fig 2
# Statistical Benchmark Comparison
# ==================================================


summary=(

raw.groupby("Method")

[
"Accuracy",
"PolicyViolation",
"ConflictResolution"
]

.mean()

)



methods=summary.index


x=np.arange(
    len(methods)
)


width=0.25



plt.figure(
    figsize=SIZE
)



plt.bar(

x-width,

summary["Accuracy"],

width,

label="Accuracy"

)


plt.bar(

x,

summary["ConflictResolution"],

width,

label="Conflict Resolution"

)



plt.bar(

x+width,

summary["PolicyViolation"],

width,

label="Violation Rate"

)




plt.xticks(

x,

methods,

rotation=20

)


plt.ylabel(
"Percentage (%)"
)


plt.title(
"Performance Comparison Across Methods"
)


plt.legend(
frameon=False
)


plt.grid(
axis="y"
)


plt.tight_layout()



plt.savefig(

f"{OUTPUT}/Fig2_comparison.pdf",

bbox_inches="tight"

)


plt.savefig(

f"{OUTPUT}/Fig2_comparison.png",

dpi=300,

bbox_inches="tight"

)


plt.close()







# ==================================================
# Fig 3
# Runtime Governance Distribution
# ==================================================


labels=[

"ALLOW",

"REVIEW",

"BLOCK"

]


values=[

gov.loc[
"ALLOW",
"Average Decision Count"
],

gov.loc[
"REVIEW",
"Average Decision Count"
],

gov.loc[
"BLOCK",
"Average Decision Count"
]

]



plt.figure(
figsize=SIZE
)



plt.bar(

labels,

values

)



plt.xlabel(
"Governance Decision"
)


plt.ylabel(
"Average Count"
)


plt.title(
"Runtime Governance Decision Distribution"
)


plt.grid(
axis="y"
)


plt.tight_layout()



plt.savefig(

f"{OUTPUT}/Fig3_governance_distribution.pdf",

bbox_inches="tight"

)


plt.savefig(

f"{OUTPUT}/Fig3_governance_distribution.png",

dpi=300,

bbox_inches="tight"

)


plt.close()






# ==================================================
# Fig 4
# Trust Recovery
# ==================================================


window=20


rolling=(

trust["TrustScore"]

.rolling(

window,

min_periods=1

)

.mean()

)



plt.figure(
figsize=SIZE
)



plt.plot(

trust["Episode"],

rolling,

linewidth=1

)



plt.xlabel(
"Episode"
)


plt.ylabel(
"Moving Average Trust"
)


plt.title(
"Adaptive Trust Recovery Curve"
)


plt.grid(True)



plt.tight_layout()



plt.savefig(

f"{OUTPUT}/Fig4_recovery_curve.pdf",

bbox_inches="tight"

)


plt.savefig(

f"{OUTPUT}/Fig4_recovery_curve.png",

dpi=300,

bbox_inches="tight"

)


plt.close()





print()
print("==============================")
print("TrustOS IEEE Figures Generated")
print("==============================")


for f in sorted(
os.listdir(OUTPUT)
):

    print(f)