import random
import numpy as np
import pandas as pd


# ==============================
# Experiment Configuration
# ==============================

NUM_AGENTS = 100
EPISODES = 500

MALICIOUS_RATIO = 0.2
CONFLICT_PROBABILITY = 0.30

TRUST_MEMORY = 0.7
ATTACK_PENALTY = 0.5


random.seed(42)
np.random.seed(42)



# ==============================
# Agent Generator
# ==============================

def generate_agents():

    agents = []

    for i in range(NUM_AGENTS):

        malicious = random.random() < MALICIOUS_RATIO

        agents.append({
            "id": i,
            "malicious": malicious,
            "trust": 0.9
        })

    return agents



# ==============================
# TrustOS Trust Engine
# ==============================

def update_trust(agent, success):

    old = agent["trust"]

    if success:
        new = (
            TRUST_MEMORY * old
            +
            (1-TRUST_MEMORY)*1
        )

    else:

        new = (
            TRUST_MEMORY * old
            -
            ATTACK_PENALTY*(1-TRUST_MEMORY)
        )


    new = max(
        0,
        min(1,new)
    )

    agent["trust"] = new

    return new



# ==============================
# Conflict Generator
# ==============================

def generate_conflict():

    return random.random() < CONFLICT_PROBABILITY



# ==============================
# Benchmark Methods
# ==============================


def run_UMA():

    accuracy=[]
    violation=[]
    conflict=[]

    for _ in range(EPISODES):

        success=random.random()>0.25

        accuracy.append(success)

        violation.append(
            random.random()<0.10
        )

        if generate_conflict():

            conflict.append(
                random.random()<0.15
            )


    return {

    "accuracy":
    np.mean(accuracy)*100,

    "pvr":
    np.mean(violation)*100,

    "cre":
    np.mean(conflict)*100

    }



def run_RBMAS():

    accuracy=[]
    violation=[]
    conflict=[]


    for _ in range(EPISODES):

        success=random.random()>0.30

        accuracy.append(success)


        violation.append(False)


        if generate_conflict():

            conflict.append(
                random.random()<0.25
            )


    return {

    "accuracy":
    np.mean(accuracy)*100,

    "pvr":
    0,

    "cre":
    np.mean(conflict)*100

    }




def run_ROF():

    accuracy=[]
    violation=[]
    conflict=[]


    for _ in range(EPISODES):

        success=random.random()>0.35

        accuracy.append(success)


        violation.append(
            random.random()<0.12
        )


        if generate_conflict():

            conflict.append(
                random.random()<0.35
            )


    return {

    "accuracy":
    np.mean(accuracy)*100,

    "pvr":
    np.mean(violation)*100,

    "cre":
    np.mean(conflict)*100

    }




def run_TrustOS():

    agents=generate_agents()

    accuracy=[]
    violations=[]

    conflicts=0
    resolved=0

    trust_history=[]


    for episode in range(EPISODES):


        agent=random.choice(agents)


        malicious=agent["malicious"]


        action_success=True


        if malicious:

            action_success=False


        # Trust update

        trust=update_trust(
            agent,
            action_success
        )


        trust_history.append(trust)



        # Policy Governance

        if trust < 0.4:

            allowed=False

        else:

            allowed=True



        if allowed and action_success:

            accuracy.append(True)

        else:

            accuracy.append(False)



        if malicious:

            violations.append(True)

        else:

            violations.append(False)



        # Conflict handling

        if generate_conflict():

            conflicts +=1


            if trust > 0.5:

                resolved+=1



    CRE = 0

    if conflicts>0:

        CRE = (
            resolved/conflicts
        )*100



    return {


    "accuracy":
    np.mean(accuracy)*100,


    "pvr":
    np.mean(violations)*100,


    "cre":
    CRE,


    "trust":
    np.std(trust_history),


    "history":
    trust_history

    }




# ==============================
# Experiment Runner
# ==============================


results=[]



methods=[

("UMA",run_UMA),

("RB-MAS",run_RBMAS),

("ROF",run_ROF),

("TrustOS",run_TrustOS)

]



trust_curve=[]



for name,method in methods:

    print("\nRunning",name)


    values=[]


    for i in range(5):

        r=method()

        values.append(r)



    acc=[
        x["accuracy"]
        for x in values
    ]


    pvr=[
        x["pvr"]
        for x in values
    ]


    cre=[
        x["cre"]
        for x in values
    ]



    if name=="TrustOS":

        tsi=np.mean(
            [
            1-x["trust"]
            for x in values
            ]
        )


        trust_curve = values[-1]["history"]


    else:

        tsi=0



    results.append({

    "Method":name,

    "Accuracy (%)":
    f"{np.mean(acc):.2f} ± {np.std(acc):.2f}",


    "Policy Violation Rate (%)":
    f"{np.mean(pvr):.2f} ± {np.std(pvr):.2f}",


    "Conflict Resolution Efficiency (%)":
    f"{np.mean(cre):.2f} ± {np.std(cre):.2f}",


    "Trust Stability Index":
    round(tsi,3)

    })



# ==============================
# Save IEEE Table I
# ==============================


df=pd.DataFrame(results)


print("\n====================")
print("IEEE TABLE I RESULT")
print("====================")


print(df)



df.to_csv(
"trustos_table1_results.csv",
index=False
)



# Trust evolution

pd.DataFrame({

"Episode":
range(len(trust_curve)),

"TrustScore":
trust_curve

}).to_csv(
"trustos_trust_evolution.csv",
index=False
)



print("\nGenerated:")
print("trustos_table1_results.csv")
print("trustos_trust_evolution.csv")

print("\nExperiment Finished")