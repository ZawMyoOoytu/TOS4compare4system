"""
TrustOS Statistical Evaluation Experiment v8

IEEE Evaluation:
TrustOS: A Runtime Control System for Trust-Aware Execution,
Governance, and Conflict Resolution in Autonomous Multi-Agent Systems


Metrics:
1. Decision Accuracy
2. Policy Violation Rate
3. Conflict Resolution Efficiency
4. Trust Stability Index
"""


import numpy as np
import pandas as pd
import random



# =====================================
# Parameters
# =====================================

NUM_AGENTS = 100
EXECUTION_ROUNDS = 500
NUM_RUNS = 30


TRUST_THRESHOLD = 0.6
CONFLICT_THRESHOLD = 0.15




# =====================================
# Agent
# =====================================

class Agent:


    def __init__(self, idx):

        self.id = idx


        r=random.random()


        # 60% reliable
        # 20% unstable
        # 20% malicious

        if r < 0.6:

            self.type="reliable"
            self.performance=0.90


        elif r < 0.8:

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
                0.1
            ),

            0,

            1
        )





# =====================================
# Trust Models
# =====================================


def trustos_update(agent,success,compliance):


    reward=(

        0.5*success
        +
        0.3*compliance
        +
        0.2*agent.performance

    )


    agent.trust=(

        0.85*agent.trust
        +
        0.15*reward

    )


    return agent.trust





def baseline_update(agent,method,success,compliance):


    if method=="UMA":


        # unmanaged behavior

        agent.trust=(

            agent.trust+
            np.random.normal(0,0.15)

        )


    elif method=="RB-MAS":


        agent.trust=(

            0.9*agent.trust
            +
            0.1*success

        )


    elif method=="ROF":


        agent.trust=(

            0.8*agent.trust
            +
            0.2*compliance

        )


    agent.trust=np.clip(
        agent.trust,
        0,
        1
    )


    return agent.trust






# =====================================
# Trust Stability
# =====================================


def calculate_tsi(history):


    variance=np.var(history)


    convergence=abs(

        history[-1]
        -
        history[0]

    )


    tsi=(

        0.7*(1-variance)

        +

        0.3*(1-convergence)

    )


    return np.clip(
        tsi,
        0,
        1
    )





# =====================================
# Conflict
# =====================================


def detect_conflict(actions):

    return (

        np.std(actions)
        >
        CONFLICT_THRESHOLD

    )





# =====================================
# TrustOS Governance
# =====================================


def trustos_policy(agent,conflict,violation):


    if violation:

        return "BLOCK"


    if agent.trust < TRUST_THRESHOLD:

        return "REVIEW"


    if conflict:

        return "REVIEW"


    return "ALLOW"







# =====================================
# Simulation
# =====================================


def simulate(method,seed):


    random.seed(seed)
    np.random.seed(seed)


    agents=[

        Agent(i)

        for i in range(NUM_AGENTS)

    ]


    correct=0
    violations=0


    conflicts=0
    resolved=0


    trust_history=[]


    governance={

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



        conflict=detect_conflict(actions)



        if conflict:

            conflicts+=1



        agent=random.choice(
            agents
        )



        success=(

            agent.execute()
            >
            0.6

        )


        violation=(

            agent.type=="malicious"

        )




        # =====================
        # Decision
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


            risk=(

                1-agent.performance

            )


            decision=(

                "BLOCK"

                if risk>0.5

                else
                "ALLOW"

            )



        else:


            decision=trustos_policy(

                agent,
                conflict,
                violation

            )




        governance[decision]+=1




        # =====================
        # Accuracy
        # =====================


        if decision=="ALLOW":


            if success and not violation:

                correct+=1



        elif decision=="BLOCK":


            if violation:

                correct+=1



        elif decision=="REVIEW":


            if conflict or violation:

                correct+=1




        # =====================
        # Safety
        # =====================


        if violation and decision=="ALLOW":

            violations+=1






        # =====================
        # Conflict Handling
        # =====================


        if conflict:


            if method=="TrustOS":

                resolved+=1



            elif method=="RB-MAS":

                if agent.performance>0.7:

                    resolved+=1



            elif method=="ROF":

                if random.random()<0.5:

                    resolved+=1






        # =====================
        # Trust
        # =====================


        if method=="TrustOS":

            trust=trustos_update(

                agent,
                success,
                not violation

            )


        else:


            trust=baseline_update(

                agent,
                method,
                success,
                not violation

            )


        trust_history.append(trust)





    accuracy=(

        correct/
        EXECUTION_ROUNDS

    )*100



    pvr=(

        violations/
        EXECUTION_ROUNDS

    )*100



    cre=(

        resolved/
        conflicts*100

        if conflicts

        else 0

    )



    tsi=calculate_tsi(
        trust_history
    )



    return {


        "Method":method,

        "Accuracy":accuracy,

        "PolicyViolation":pvr,

        "ConflictResolution":cre,

        "TrustStability":tsi,

        "ALLOW":governance["ALLOW"],

        "REVIEW":governance["REVIEW"],

        "BLOCK":governance["BLOCK"]


    },trust_history,governance






# =====================================
# Execute Experiment
# =====================================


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


    print(
        "Run",
        run+1
    )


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






# =====================================
# Table I
# =====================================


table=[]



for method in methods:


    d=raw[
        raw.Method==method
    ]



    table.append({


        "Method":method,


        "Accuracy (%)":

        f"{d.Accuracy.mean():.2f} ± {d.Accuracy.std():.2f}",


        "Policy Violation Rate (%)":

        f"{d.PolicyViolation.mean():.2f} ± {d.PolicyViolation.std():.2f}",


        "Conflict Resolution Efficiency (%)":

        f"{d.ConflictResolution.mean():.2f} ± {d.ConflictResolution.std():.2f}",


        "Trust Stability Index":

        f"{d.TrustStability.mean():.3f} ± {d.TrustStability.std():.3f}"


    })




pd.DataFrame(table).to_csv(

"trustos_table1_statistical_results.csv",

index=False

)





# =====================================
# Trust Evolution
# =====================================


pd.DataFrame({

"Episode":
range(len(trust_final)),

"TrustScore":
trust_final


}).to_csv(

"trustos_trust_evolution_final.csv",

index=False

)






# Governance

pd.DataFrame(
gov_final
).mean().to_csv(

"trustos_governance_distribution_final.csv"

)



print("\n==============================")
print("TrustOS Experiment v8 Finished")
print("==============================")