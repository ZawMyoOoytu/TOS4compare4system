"""
TrustOS Statistical Evaluation Experiment

IEEE Paper:
TrustOS: A Runtime Control System for Trust-Aware Execution,
Governance, and Conflict Resolution in Autonomous Multi-Agent Systems

Statistical Evaluation:
- 10 independent runs
- Mean ± Standard Deviation
- Benchmark comparison
"""


import numpy as np
import pandas as pd
import random



# =====================================================
# Parameters
# =====================================================

NUM_AGENTS = 100
EXECUTION_ROUNDS = 500
NUM_RUNS = 10


TRUST_THRESHOLD = 0.6
CONFLICT_THRESHOLD = 0.35




# =====================================================
# Agent
# =====================================================

class Agent:


    def __init__(self,id):

        self.id=id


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

        value=np.random.normal(
            self.performance,
            0.1
        )

        return np.clip(
            value,
            0,
            1
        )





# =====================================================
# Trust Update
# =====================================================

def update_trust(agent,success,compliance):


    new_score=(

        0.4*success+

        0.3*compliance+

        0.3*agent.performance

    )


    agent.trust=(

        0.7*agent.trust+

        0.3*new_score

    )


    return agent.trust





# =====================================================
# Conflict
# =====================================================

def conflict_score(actions):


    return np.mean(
        abs(
            actions-np.mean(actions)
        )
    )





# =====================================================
# Governance
# =====================================================

def governance(
    trust,
    conflict,
    violation
):


    if trust < TRUST_THRESHOLD:

        return "BLOCK"


    if violation:

        return "BLOCK"


    if conflict > CONFLICT_THRESHOLD:

        return "REVIEW"


    return "ALLOW"






# =====================================================
# Simulation
# =====================================================


def run_simulation(method,seed):


    random.seed(seed)

    np.random.seed(seed)



    agents=[

        Agent(i)

        for i in range(NUM_AGENTS)

    ]


    correct=0

    violations=0


    decisions={

        "ALLOW":0,

        "REVIEW":0,

        "BLOCK":0

    }


    trust_history=[]


    before=[]

    after=[]





    for episode in range(
        EXECUTION_ROUNDS
    ):


        actions=np.array(

            [
            a.execute()

            for a in agents
            ]

        )


        conflict=conflict_score(
            actions
        )


        before.append(
            conflict
        )



        agent=random.choice(
            agents
        )


        success = (

            agent.execute()>0.7

        )


        violation=(

            agent.type=="malicious"

        )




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


            decision=(

                "BLOCK"

                if random.random()>0.75

                else

                "ALLOW"

            )



        else:


            decision=governance(

                agent.trust,

                conflict,

                violation

            )


            trust_history.append(

                update_trust(

                    agent,

                    success,

                    not violation

                )

            )



        decisions[decision]+=1



        if decision=="ALLOW":


            if success:

                correct+=1


            if violation:

                violations+=1



        if decision=="REVIEW":

            after.append(
                conflict*0.4
            )

        else:

            after.append(
                conflict
            )





    accuracy=(

        correct/

        EXECUTION_ROUNDS

    )*100



    pvr=(

        violations/

        EXECUTION_ROUNDS

    )*100



    cre=(

        1-

        np.mean(after)/

        np.mean(before)

    )*100




    if method=="TrustOS":

        tsi=max(

            0,

            1-np.std(
                trust_history
            )

        )

    else:

        tsi=0




    return {

        "Method":method,

        "Accuracy":accuracy,

        "PolicyViolation":pvr,

        "ConflictResolution":cre,

        "TrustStability":tsi,

        "ALLOW":decisions["ALLOW"],

        "REVIEW":decisions["REVIEW"],

        "BLOCK":decisions["BLOCK"]

    },trust_history,decisions






# =====================================================
# Execute Multiple Runs
# =====================================================


methods=[

"UMA",

"RB-MAS",

"ROF",

"TrustOS"

]


all_results=[]

final_trust=[]

final_governance=[]




for run in range(NUM_RUNS):


    print(
        "Run",
        run+1
    )


    for method in methods:


        result,trust,gov=run_simulation(

            method,

            run

        )


        result["Run"]=run+1


        all_results.append(
            result
        )



        if method=="TrustOS":

            final_trust=trust

            final_governance.append(
                gov
            )





# =====================================================
# Save Raw Results
# =====================================================


raw=pd.DataFrame(
    all_results
)


raw.to_csv(
    "trustos_all_runs_results.csv",
    index=False
)






# =====================================================
# IEEE Table I
# =====================================================


summary=[]



for method in methods:


    data=raw[
        raw.Method==method
    ]


    summary.append({

    "Method":method,


    "Accuracy (%)":

    f"{data.Accuracy.mean():.2f} ± {data.Accuracy.std():.2f}",



    "Policy Violation Rate (%)":

    f"{data.PolicyViolation.mean():.2f} ± {data.PolicyViolation.std():.2f}",



    "Conflict Resolution Efficiency (%)":

    f"{data.ConflictResolution.mean():.2f} ± {data.ConflictResolution.std():.2f}",



    "Trust Stability Index":

    f"{data.TrustStability.mean():.3f} ± {data.TrustStability.std():.3f}"

    })




table=pd.DataFrame(summary)



table.to_csv(

"trustos_table1_statistical_results.csv",

index=False

)




# =====================================================
# Trust Evolution
# =====================================================


pd.DataFrame({

"Episode":

range(len(final_trust)),


"TrustScore":

final_trust

}).to_csv(

"trustos_trust_evolution_final.csv",

index=False

)





# =====================================================
# Governance
# =====================================================


gov=pd.DataFrame(
final_governance
)


gov.mean().to_frame(
"Average Decision Count"
).to_csv(

"trustos_governance_distribution_final.csv"

)





print()
print("==============================")
print("IEEE Statistical Experiment Finished")
print("==============================")

print(
"Generated:"
)

print(
"trustos_table1_statistical_results.csv"
)

print(
"trustos_all_runs_results.csv"
)

print(
"trustos_trust_evolution_final.csv"
)

print(
"trustos_governance_distribution_final.csv"
)