"""
TrustOS Experimental Evaluation Simulation

TrustOS:
A Runtime Control System for Trust-Aware Execution,
Governance, and Conflict Resolution in Autonomous Multi-Agent Systems

Outputs:
1. trustos_benchmark_results.csv
2. trustos_trust_evolution.csv
3. trustos_governance_distribution.csv
"""

import numpy as np
import pandas as pd
import random


# ==========================
# Parameters
# ==========================

NUM_AGENTS = 100
EXECUTION_ROUNDS = 500

TRUST_THRESHOLD = 0.6
CONFLICT_THRESHOLD = 0.35


random.seed(42)
np.random.seed(42)



# ==========================
# Agent
# ==========================

class Agent:

    def __init__(self, agent_id):

        self.id = agent_id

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



    def action(self):

        value=np.random.normal(
            self.performance,
            0.1
        )

        return np.clip(value,0,1)




# ==========================
# Trust Engine
# ==========================

def update_trust(agent, success, compliance):


    new_score = (
        0.4*success+
        0.3*compliance+
        0.3*agent.performance
    )


    agent.trust = (
        0.7*agent.trust+
        0.3*new_score
    )


    return agent.trust




# ==========================
# Conflict
# ==========================

def conflict_score(actions):

    mean=np.mean(actions)

    return np.mean(
        abs(actions-mean)
    )




# ==========================
# Governance
# ==========================

def trustos_policy(
        trust,
        conflict,
        violation):


    if trust < TRUST_THRESHOLD:

        return "BLOCK"


    if violation:

        return "BLOCK"


    if conflict > CONFLICT_THRESHOLD:

        return "REVIEW"


    return "ALLOW"





# ==========================
# Simulator
# ==========================

def simulate(method):


    agents=[
        Agent(i)
        for i in range(NUM_AGENTS)
    ]


    correct=0
    violation_count=0


    decisions={
        "ALLOW":0,
        "REVIEW":0,
        "BLOCK":0
    }


    trust_history=[]


    conflict_before=[]
    conflict_after=[]



    for episode in range(
        EXECUTION_ROUNDS
    ):


        actions=np.array(
            [
                a.action()
                for a in agents
            ]
        )


        conflict=conflict_score(
            actions
        )


        conflict_before.append(
            conflict
        )


        agent=random.choice(
            agents
        )


        success = (
            agent.action()>0.7
        )


        violation = (
            agent.type=="malicious"
        )



        # ----------------------
        # Baselines
        # ----------------------

        if method=="UMA":

            decision="ALLOW"



        elif method=="RB-MAS":

            if agent.performance>0.7:
                decision="ALLOW"
            else:
                decision="BLOCK"



        elif method=="ROF":

            if random.random()>0.75:
                decision="BLOCK"
            else:
                decision="ALLOW"



        else:


            decision=trustos_policy(
                agent.trust,
                conflict,
                violation
            )


            score=update_trust(
                agent,
                success,
                not violation
            )


            trust_history.append(
                score
            )



        decisions[decision]+=1



        if decision=="ALLOW":

            if success:
                correct+=1


            if violation:
                violation_count+=1



        if decision=="REVIEW":

            conflict_after.append(
                conflict*0.4
            )

        else:

            conflict_after.append(
                conflict
            )




    accuracy = (
        correct/
        EXECUTION_ROUNDS
    )*100



    pvr = (
        violation_count/
        EXECUTION_ROUNDS
    )*100



    cre = (
        1 -
        (
        np.mean(conflict_after)/
        np.mean(conflict_before)
        )
    )*100



    if method=="TrustOS":

        tsi=max(
            0,
            1-np.std(trust_history)
        )

    else:

        tsi=0



    result={

        "Method":method,

        "Accuracy (%)":
        round(accuracy,2),

        "Policy Violation Rate (%)":
        round(pvr,2),

        "Conflict Resolution Efficiency (%)":
        round(cre,2),

        "Trust Stability Index":
        round(tsi,3),

        "ALLOW":
        decisions["ALLOW"],

        "REVIEW":
        decisions["REVIEW"],

        "BLOCK":
        decisions["BLOCK"]

    }



    return result, trust_history, decisions





# ==========================
# Run
# ==========================

systems=[
    "UMA",
    "RB-MAS",
    "ROF",
    "TrustOS"
]


results=[]


trust_history=[]


governance=[]



for system in systems:


    print(
        "Running",
        system
    )


    result,history,decision=simulate(
        system
    )


    results.append(result)



    if system=="TrustOS":

        trust_history=history

        governance.append(
            {
            "ALLOW":decision["ALLOW"],
            "REVIEW":decision["REVIEW"],
            "BLOCK":decision["BLOCK"]
            }
        )




# ==========================
# Save Table I
# ==========================


df=pd.DataFrame(results)


df.to_csv(
    "trustos_benchmark_results.csv",
    index=False
)



# ==========================
# Save Fig1 Data
# ==========================


trust_df=pd.DataFrame(
{
"Episode":
range(len(trust_history)),

"TrustScore":
trust_history

})


trust_df.to_csv(
"trustos_trust_evolution.csv",
index=False
)




# ==========================
# Save Fig3 Data
# ==========================


gov_df=pd.DataFrame(
governance
)


gov_df.to_csv(
"trustos_governance_distribution.csv",
index=False
)



print()
print("==============================")
print("TrustOS Experiment Finished")
print("==============================")

print(
"Generated:"
)

print(
"1. trustos_benchmark_results.csv"
)

print(
"2. trustos_trust_evolution.csv"
)

print(
"3. trustos_governance_distribution.csv"
)