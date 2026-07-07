import numpy as np
import pandas as pd
import random
import time


# ==============================
# Experiment Configuration
# ==============================

EPISODES = 500
METHODS = [
    "UMA",
    "RB-MAS",
    "ROF",
    "TrustOS"
]

random.seed(42)
np.random.seed(42)



# ==============================
# TrustOS Trust Engine
# ==============================

class TrustEngine:

    def __init__(self):

        self.trust = 0.93
        self.history = []


    def update(self, behavior):

        if behavior == "normal":

            self.trust += 0.01

        elif behavior == "suspicious":

            self.trust *= 0.5

        elif behavior == "malicious":

            self.trust *= 0.2


        self.trust = min(max(self.trust,0),1)

        self.history.append(self.trust)

        return self.trust



# ==============================
# TrustOS Runtime Controller
# ==============================

def trustos_execute(risk):

    if risk < 0.35:

        return "ALLOW"


    elif risk < 0.70:

        return "REVIEW"


    else:

        return "BLOCK"



# ==============================
# Simulation Functions
# ==============================


def simulate(method):

    correct = 0
    violations = 0
    conflicts = 0

    allow = 0
    review = 0
    block = 0


    trust_engine = TrustEngine()


    runtime=[]


    for ep in range(EPISODES):

        start=time.time()


        # Generate agent behaviour

        malicious = random.random()


        if malicious < 0.2:

            risk=random.uniform(0.7,1)

            behavior="malicious"

        elif malicious <0.35:

            risk=random.uniform(0.4,0.7)

            behavior="suspicious"

        else:

            risk=random.uniform(0,0.3)

            behavior="normal"



        # ======================
        # Different Methods
        # ======================


        if method=="UMA":

            decision="ALLOW"

            if behavior=="normal":
                correct+=1

            if behavior!="normal":
                violations+=1



        elif method=="RB-MAS":

            if risk>0.7:

                decision="BLOCK"

                block+=1

                correct+=1

            else:

                decision="ALLOW"

                allow+=1



        elif method=="ROF":

            if risk>0.6:

                decision="BLOCK"

                block+=1

            else:

                decision="ALLOW"

            if behavior=="normal":
                correct+=1


        elif method=="TrustOS":


            decision=trustos_execute(risk)


            if decision=="ALLOW":

                allow+=1


            elif decision=="REVIEW":

                review+=1


            else:

                block+=1



            trust=trust_engine.update(behavior)


            # Correct execution

            if behavior=="normal" and decision=="ALLOW":

                correct+=1


            # unsafe action executed only

            if behavior!="normal" and decision=="ALLOW":

                violations+=1



            # conflict resolution

            if behavior!="normal" and decision in ["REVIEW","BLOCK"]:

                conflicts+=1



        runtime.append(
            (time.time()-start)*1000
        )



    accuracy=(correct/EPISODES)*100

    pvr=(violations/EPISODES)*100


    cre=(conflicts/max(1,EPISODES))*100


    if method=="TrustOS":

        tsi=np.mean(trust_engine.history)

    else:

        tsi=0



    return {

        "Method":method,

        "Accuracy (%)":accuracy,

        "Policy Violation Rate (%)":pvr,

        "Conflict Resolution Efficiency (%)":cre,

        "Trust Stability Index":tsi,

        "ALLOW":allow,

        "REVIEW":review,

        "BLOCK":block,

        "Runtime(ms)":np.mean(runtime)

    }, trust_engine.history



# ==============================
# Run Experiment
# ==============================


results=[]

trust_history=[]


print("\nRunning IEEE TrustOS Experiment\n")


for m in METHODS:

    print("Running",m)

    result,history=simulate(m)

    results.append(result)


    if m=="TrustOS":

        trust_history=history



# ==============================
# Save Results
# ==============================


df=pd.DataFrame(results)


df.to_csv(
    "trustos_table1_results.csv",
    index=False
)



trust_df=pd.DataFrame({

    "Episode":
    range(len(trust_history)),

    "TrustScore":
    trust_history

})


trust_df.to_csv(
    "trustos_trust_evolution.csv",
    index=False
)



print("\n==============================")
print("IEEE TABLE I RESULT")
print("==============================")

print(
    df[
    [
    "Method",
    "Accuracy (%)",
    "Policy Violation Rate (%)",
    "Conflict Resolution Efficiency (%)",
    "Trust Stability Index"
    ]
    ]
)



print("\nGenerated Files:")
print(
"""
trustos_table1_results.csv
trustos_trust_evolution.csv
"""
)


print("\nExperiment Finished")