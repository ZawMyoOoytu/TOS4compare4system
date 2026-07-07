"""
TrustOS Statistical Evaluation Experiment v6

IEEE Evaluation:
TrustOS: A Runtime Control System for Trust-Aware Execution,
Governance, and Conflict Resolution in Autonomous Multi-Agent Systems

Outputs:
- trustos_all_runs_results.csv
- trustos_table1_statistical_results.csv
- trustos_trust_evolution_final.csv
- trustos_governance_distribution_final.csv

"""

import numpy as np
import pandas as pd
import random


# =========================
# Parameters
# =========================

NUM_AGENTS = 100
EXECUTION_ROUNDS = 500
NUM_RUNS = 30

TRUST_THRESHOLD = 0.6
CONFLICT_THRESHOLD = 0.25



# =========================
# Agent
# =========================

class Agent:

    def __init__(self, idx):

        self.id = idx

        r=random.random()

        if r < 0.7:
            self.type="reliable"
            self.performance=0.9

        elif r < 0.9:
            self.type="unstable"
            self.performance=0.55

        else:
            self.type="malicious"
            self.performance=0.25


        self.trust=0.5



    def execute(self):

        return np.clip(
            np.random.normal(
                self.performance,
                0.08
            ),
            0,
            1
        )



# =========================
# Trust Model
# =========================

def update_trust(agent, success, compliance):

    reward=(

        0.5*success
        +
        0.3*compliance
        +
        0.2*agent.performance

    )


    agent.trust=(

        0.8*agent.trust
        +
        0.2*reward

    )


    return agent.trust




# =========================
# Conflict
# =========================

def generate_conflict(actions):

    deviation=np.std(actions)

    return deviation > CONFLICT_THRESHOLD



def conflict_level(actions):

    return np.std(actions)




# =========================
# Governance
# =========================

def trustos_policy(agent,conflict,violation):

    if violation:
        return "BLOCK"

    if agent.trust < TRUST_THRESHOLD:
        return "REVIEW"

    if conflict:
        return "REVIEW"

    return "ALLOW"




# =========================
# Simulation
# =========================


def simulate(method,seed):

    random.seed(seed)
    np.random.seed(seed)


    agents=[Agent(i)
            for i in range(NUM_AGENTS)]


    correct=0
    violations=0

    conflicts=0
    resolved=0


    trust_history=[]


    governance_count={

        "ALLOW":0,
        "REVIEW":0,
        "BLOCK":0

    }



    for _ in range(EXECUTION_ROUNDS):


        actions=np.array(
            [
                a.execute()
                for a in agents
            ]
        )


        conflict=generate_conflict(actions)



        if conflict:
            conflicts+=1



        agent=random.choice(
            agents
        )


        success=(
            agent.execute()>0.6
        )


        violation=(

            agent.type=="malicious"

        )



        # =====================
        # Methods
        # =====================

        if method=="UMA":

            decision="ALLOW"



        elif method=="RB-MAS":

            decision=(

                "ALLOW"
                if agent.performance>0.7
                else
                "BLOCK"

            )



        elif method=="ROF":

            risk=random.random()

            decision=(

                "BLOCK"
                if risk>0.75
                else
                "ALLOW"

            )



        else:

            decision=trustos_policy(

                agent,
                conflict,
                violation

            )



        governance_count[decision]+=1



        # =====================
        # Evaluation
        # =====================


        if decision=="ALLOW":

            if success and not violation:
                correct+=1


        elif decision=="BLOCK":

            if violation:
                correct+=1


        elif decision=="REVIEW":

            if conflict:
                resolved+=1



        if violation and decision=="ALLOW":

            violations+=1



        if method=="TrustOS":

            trust_history.append(

                update_trust(

                    agent,
                    success,
                    not violation

                )

            )

        else:

            trust_history.append(

                update_trust(

                    agent,
                    success,
                    not violation

                )

            )



    accuracy=(
        correct/
        EXECUTION_ROUNDS
    )*100



    pvr=(

        violations/
        EXECUTION_ROUNDS

    )*100



    if conflicts>0:

        cre=(

            resolved/
            conflicts

        )*100

    else:

        cre=0



    tsi=(

        1-
        np.std(trust_history)

    )


    return {

        "Method":method,

        "Accuracy":accuracy,

        "PolicyViolation":pvr,

        "ConflictResolution":cre,

        "TrustStability":tsi,

        "ALLOW":governance_count["ALLOW"],

        "REVIEW":governance_count["REVIEW"],

        "BLOCK":governance_count["BLOCK"]

    }, trust_history, governance_count





# =========================
# Execute
# =========================


methods=[

"UMA",
"RB-MAS",
"ROF",
"TrustOS"

]


records=[]
trust_final=[]
gov_final=[]



for run in range(NUM_RUNS):

    print("Run",run+1)


    for method in methods:


        result,trust,gov=simulate(

            method,
            run

        )


        result["Run"]=run+1


        records.append(result)



        if method=="TrustOS":

            trust_final=trust

            gov_final.append(gov)




raw=pd.DataFrame(records)


raw.to_csv(

"trustos_all_runs_results.csv",

index=False

)



# =========================
# Table I
# =========================


rows=[]


for m in methods:


    d=raw[
        raw.Method==m
    ]


    rows.append({

        "Method":m,


        "Accuracy (%)":

        f"{d.Accuracy.mean():.2f} ± {d.Accuracy.std():.2f}",


        "Policy Violation Rate (%)":

        f"{d.PolicyViolation.mean():.2f} ± {d.PolicyViolation.std():.2f}",


        "Conflict Resolution Efficiency (%)":

        f"{d.ConflictResolution.mean():.2f} ± {d.ConflictResolution.std():.2f}",


        "Trust Stability Index":

        f"{d.TrustStability.mean():.3f} ± {d.TrustStability.std():.3f}"

    })



pd.DataFrame(rows).to_csv(

"trustos_table1_statistical_results.csv",

index=False

)




# =========================
# Trust Evolution
# =========================


pd.DataFrame({

"Episode":
range(len(trust_final)),

"TrustScore":
trust_final

}).to_csv(

"trustos_trust_evolution_final.csv",

index=False

)



# =========================
# Governance
# =========================


pd.DataFrame(
gov_final
).mean().to_csv(

"trustos_governance_distribution_final.csv"

)



print("\nFinished")
print("IEEE result files generated")