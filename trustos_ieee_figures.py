"""
TrustOS IEEE Figure Generator

Generates:

Fig.1 Trust Score Evolution
Fig.2 Benchmark Performance Comparison
Fig.3 Runtime Governance Decision Distribution
Fig.4 Adaptive Trust Recovery Curve

IEEE Single Column Format
Vector PDF + 300 dpi PNG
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



FIG_SIZE=(3.5,2.4)



# ==================================================
# Load Data
# ==================================================

trust_file="trustos_trust_evolution.csv"

result_file="trustos_benchmark_results.csv"

gov_file="trustos_governance_distribution.csv"



for f in [
    trust_file,
    result_file,
    gov_file
]:

    if not os.path.exists(f):

        raise FileNotFoundError(
            f"{f} missing"
        )



trust_df=pd.read_csv(
    trust_file
)


result_df=pd.read_csv(
    result_file
)


gov_df=pd.read_csv(
    gov_file
)




# ==================================================
# FIG 1
# Trust Evolution
# ==================================================


plt.figure(
    figsize=FIG_SIZE
)


plt.plot(

    trust_df["Episode"],

    trust_df["TrustScore"],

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



plt.grid(
    True
)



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
# FIG 2
# Performance Comparison
# ==================================================


metrics=[

"Accuracy (%)",

"Policy Violation Rate (%)",

"Conflict Resolution Efficiency (%)"

]



x=np.arange(
    len(result_df)
)



width=0.25



plt.figure(
    figsize=FIG_SIZE
)



for i,m in enumerate(metrics):


    plt.bar(

        x+i*width,

        result_df[m],

        width,

        label=m

    )



plt.xticks(

    x+width,

    result_df["Method"],

    rotation=20

)



plt.ylabel(
    "Percentage (%)"
)



plt.title(
    "Performance Comparison of Governance Methods"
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
# FIG 3
# Runtime Governance Distribution
# ==================================================


labels=[

"ALLOW",

"REVIEW",

"BLOCK"

]


values=[

gov_df["ALLOW"].iloc[0],

gov_df["REVIEW"].iloc[0],

gov_df["BLOCK"].iloc[0]

]



plt.figure(
    figsize=FIG_SIZE
)



plt.bar(

    labels,

    values

)



plt.xlabel(
    "Governance Decision"
)



plt.ylabel(
    "Decision Count"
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
# FIG 4
# Trust Recovery Curve
# ==================================================



window=20



rolling=(

trust_df["TrustScore"]

.rolling(

window,

min_periods=1

)

.mean()

)



plt.figure(
    figsize=FIG_SIZE
)



plt.plot(

trust_df["Episode"],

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
"Adaptive Trust Recovery Behavior"
)



plt.grid(
True
)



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





# ==================================================
# DONE
# ==================================================


print()
print("==============================")
print("IEEE TrustOS Figures Generated")
print("==============================")


for file in sorted(
    os.listdir(OUTPUT)
):

    print(file)