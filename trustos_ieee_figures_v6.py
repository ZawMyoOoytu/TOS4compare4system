import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os


# ==========================================
# IEEE TrustOS Figure Generator v6
# ==========================================


plt.rcParams.update({
    "font.family": "Times New Roman",
    "font.size": 8,
    "axes.labelsize": 8,
    "axes.titlesize": 9,
    "legend.fontsize": 7,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7
})


OUTPUT="figures"

os.makedirs(
    OUTPUT,
    exist_ok=True
)


SIZE=(3.5,2.4)



# ==========================================
# Load Data
# ==========================================


if os.path.exists(
    "trustos_benchmark_results.csv"
):

    result=pd.read_csv(
        "trustos_benchmark_results.csv"
    )

else:

    result=pd.read_csv(
        "trustos_table1_results.csv"
    )



if os.path.exists(
    "trust_evolution.csv"
):

    trust=pd.read_csv(
        "trust_evolution.csv"
    )

else:

    trust=pd.read_csv(
        "trustos_trust_evolution.csv"
    )



print(result.columns)



# ==========================================
# Fig 1
# Trust Evolution
# ==========================================


trust_col=None


if "TrustOS" in trust.columns:

    trust_col="TrustOS"

elif "TrustScore" in trust.columns:

    trust_col="TrustScore"



if trust_col:


    plt.figure(figsize=SIZE)

    plt.plot(
        trust[trust_col],
        linewidth=1
    )


    plt.xlabel(
        "Episode"
    )

    plt.ylabel(
        "Trust Score"
    )


    plt.title(
        "Trust Score Evolution"
    )


    plt.grid(True)

    plt.tight_layout()


    plt.savefig(
        f"{OUTPUT}/Fig1_trust_evolution.pdf",
        bbox_inches="tight"
    )

    plt.close()



# ==========================================
# Fig2 Comparison
# ==========================================


metrics=[
    "Accuracy (%)",
    "Policy Violation Rate (%)",
    "Conflict Resolution Efficiency (%)",
    "Trust Stability Index"
]


available=[
    x for x in metrics
    if x in result.columns
]



x=np.arange(
    len(result.Method)
)


plt.figure(figsize=SIZE)



width=0.18



for i,m in enumerate(available):

    plt.bar(
        x+i*width,
        result[m].fillna(0),
        width,
        label=m
    )



plt.xticks(
    x+width,
    result.Method,
    rotation=20
)


plt.ylabel(
    "Score"
)


plt.title(
    "Performance Comparison"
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


plt.close()



# ==========================================
# Fig3 Governance Distribution
# ==========================================


decision=[
    "ALLOW",
    "REVIEW",
    "BLOCK"
]


if all(
    c in result.columns
    for c in decision
):


    plt.figure(figsize=SIZE)



    allow=result["ALLOW"]
    review=result["REVIEW"]
    block=result["BLOCK"]


    x=np.arange(
        len(result.Method)
    )


    plt.bar(
        x,
        allow,
        label="ALLOW"
    )


    plt.bar(
        x,
        review,
        bottom=allow,
        label="REVIEW"
    )


    plt.bar(
        x,
        block,
        bottom=allow+review,
        label="BLOCK"
    )


    plt.xticks(
        x,
        result.Method,
        rotation=20
    )


    plt.ylabel(
        "Decision Count"
    )


    plt.title(
        "Runtime Governance Decision Distribution"
    )


    plt.legend(
        frameon=False
    )


    plt.grid(
        axis="y"
    )


    plt.tight_layout()


    plt.savefig(
        f"{OUTPUT}/Fig3_governance_distribution.pdf",
        bbox_inches="tight"
    )


    plt.close()


else:

    print(
        "No governance columns"
    )



# ==========================================
# Fig4 Recovery
# ==========================================


if trust_col:


    avg=(
        trust[trust_col]
        .rolling(
            20,
            min_periods=1
        )
        .mean()
    )


    plt.figure(figsize=SIZE)


    plt.plot(
        avg,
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


    plt.close()



print("==============================")
print("TrustOS IEEE Figures Finished")
print("==============================")


for f in os.listdir(OUTPUT):

    print(f)