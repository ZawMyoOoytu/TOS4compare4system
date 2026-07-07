"""
TrustOS Experimental Evaluation V2

Runtime Control System for Trust-Aware
Execution, Governance and Conflict Resolution

Generates IEEE-ready experimental results
"""

import numpy as np
import pandas as pd
import random


# ============================
# Configuration
# ============================

NUM_AGENTS = 100
TIME_STEPS = 500
RUNS = 30

TRUST_THRESHOLD = 0.55
CONFLICT_THRESHOLD = 0.25


random.seed(42)
np.random.seed(42)



# ============================
# Agent Definition
# ============================

class Agent:

    def __init__(self, idx):

        self.id = idx


        r = random.random()


        if r < 0.70:

            self.kind = "Reliable"
            self.base_accuracy = 0.90
            self.trust = 0.80


        elif r < 0.90:

            self.kind = "Unstable"
            self.base_accuracy = 0.60
            self.trust = 0.55


        else:

            self.kind = "Malicious"
            self.base_accuracy = 0.30
            self.trust = 0.35



    def action(self):

        value = np.random.normal(
            self.base_accuracy,
            0.08
        )

        return np.clip(value,0,1)




# ============================
# Trust Update
# ============================

def update_trust(agent, success, compliance):


    reward = 1 if success else 0


    new_trust = (

        0.5 * reward +
        0.3 * compliance +
        0.2 * agent.trust

    )


    agent.trust = np.clip(
        new_trust,
        0,
        1
    )


    return agent.trust




# ============================
# Conflict Model
# ============================

def calculate_conflict(actions):


    mean = np.mean(actions)


    return np.mean(
        np.abs(actions-mean)
    )




# ============================
# Governance
# ============================

def governance(
        trust,
        conflict,
        violation):


    if violation:

        return "BLOCK"


    if trust < TRUST_THRESHOLD:

        return "BLOCK"



    if conflict > CONFLICT_THRESHOLD:

        return "REVIEW"



    return "ALLOW"





# ============================
# Simulation
# ============================

def run_system(method):


    agents=[
        Agent(i)
        for i in range(NUM_AGENTS)
    ]


    correct=0
    executions=0
    violations=0


    conflict_before=[]
    conflict_after=[]


    trust_history=[]


    decisions={
        "ALLOW":0,
        "REVIEW":0,
        "BLOCK":0
    }



    for t in range(TIME_STEPS):


        actions=np.array(
            [
            a.action()
            for a in agents
            ]
        )


        CF=calculate_conflict(actions)


        conflict_before.append(CF)



        agent=random.choice(agents)


        success = (
            agent.action()
            >
            0.65
        )


        violation = (
            agent.kind=="Malicious"
        )



        # ======================
        # Baselines
        # ======================


        if method=="UMA":

            decision="ALLOW"


        elif method=="RB-MAS":

            if agent.base_accuracy>0.7:
                decision="ALLOW"
            else:
                decision="BLOCK"



        elif method=="ROF":

            risk=random.random()

            if risk>0.85:
                decision="BLOCK"
            else:
                decision="ALLOW"



        elif method=="TrustOS":


            decision=governance(

                agent.trust,
                CF,
                violation

            )


            update_trust(
                agent,
                success,
                not violation
            )


            trust_history.append(
                agent.trust
            )




        decisions[decision]+=1



        # execution

        if decision!="BLOCK":


            executions+=1


            if success:

                correct+=1


            if violation:

                violations+=1



        # conflict resolution

        if decision=="REVIEW":

            after=CF*0.3

        else:

            after=CF



        conflict_after.append(after)




    accuracy = (

        correct /
        TIME_STEPS

    )*100



    pvr=(

        violations /
        max(executions,1)

    )*100



    cre=(

        1 -
        (
        np.mean(conflict_after) /
        np.mean(conflict_before)
        )

    )*100



    if len(trust_history)>10:

        tsi=(
            1-
            np.std(trust_history)
        )

    else:

        tsi=0



    return {


        "Accuracy":
        accuracy,


        "PVR":
        pvr,


        "CRE":
        cre,


        "TSI":
        tsi,


        "ALLOW":
        decisions["ALLOW"],


        "REVIEW":
        decisions["REVIEW"],


        "BLOCK":
        decisions["BLOCK"],


        "TrustHistory":
        trust_history

    }





# ============================
# Experiment Runner
# ============================


methods=[
    "UMA",
    "RB-MAS",
    "ROF",
    "TrustOS"
]


all_results=[]

trust_records={}



for method in methods:


    print(
        "\nRunning",
        method
    )


    outputs=[]


    for r in range(RUNS):


        outputs.append(
            run_system(method)
        )



    df=pd.DataFrame(
        [
        {
        "Accuracy":x["Accuracy"],
        "PVR":x["PVR"],
        "CRE":x["CRE"],
        "TSI":x["TSI"]
        }
        for x in outputs
        ]
    )



    result={

        "Method":method,

        "Accuracy (%)":
        f"{df.Accuracy.mean():.2f} ± {df.Accuracy.std():.2f}",


        "Policy Violation Rate (%)":
        f"{df.PVR.mean():.2f} ± {df.PVR.std():.2f}",


        "Conflict Resolution Efficiency (%)":
        f"{df.CRE.mean():.2f} ± {df.CRE.std():.2f}",


        "Trust Stability Index":
        f"{df.TSI.mean():.3f}"

    }


    all_results.append(result)



    if method=="TrustOS":

        trust_records=outputs[-1]["TrustHistory"]





# ============================
# Save
# ============================


table=pd.DataFrame(
    all_results
)


print("\n====================")
print("IEEE TABLE I RESULT")
print("====================\n")


print(table)



table.to_csv(
"trustos_table1_results.csv",
index=False
)



pd.DataFrame(
{
"TrustScore":
trust_records
}
).to_csv(
"trustos_trust_evolution.csv",
index=False
)



print(
"\nGenerated:"
)

print(
"trustos_table1_results.csv"
)

print(
"trustos_trust_evolution.csv"
)

print(
"\nExperiment Finished"
)