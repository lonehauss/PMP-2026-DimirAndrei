import numpy as np
from hmmlearn import hmm


#a
states = ["1", "2", "3", "4"]
grades = ["red", "green", "blue"]

stprb = np.array([1/4, 1/4, 1/4, 1/4])

# 2 1
# 3 4

# (1,2,3,4)
A = np.array([[0.2, 0.4,  0, 0.4 ],
              [0.4, 0.2, 0.4, 0],
              [0, 0.4, 0.2, 0.4],
              [0.4, 0, 0.4, 0.2]])

B = np.array([[0.7, 0.2, 0.1],
              [0.2, 0.6, 0.2],
              [0.1, 0.3, 0.6],
              [0.5, 0.2, 0.3]])

model = hmm.CategoricalHMM(n_components=4, n_features=3, init_params="")
model.startprob_    = stprb
model.transmat_     = A
model.emissionprob_ = B

obs = np.array([0, 1, 2, 2, 0]).reshape(-1, 1) #red, green, blue, blue, red
log_prob, path = model.decode(obs, algorithm="viterbi")

print("a)")
print([states[i] for i in path])
print("log P =", log_prob, "  P =", np.exp(log_prob))

#b
Ab = np.array([[0, 0.5,  0, 0.5 ],
              [0.5, 0, 0.5, 0],
              [0, 0.5, 0, 0.5],
              [0.5, 0, 0.5, 0]])

Bb = np.array([[0.7, 0.2, 0.1],
              [0.2, 0.6, 0.2],
              [0.1, 0.3, 0.6],
              [0.5, 0.2, 0.3]])

modelb = hmm.CategoricalHMM(n_components=4, n_features=3, init_params="")
modelb.startprob_    = stprb
modelb.transmat_     = Ab
modelb.emissionprob_ = Bb

obs_b = np.array([0, 1, 2, 2, 0]).reshape(-1, 1) #red, green, blue, blue, red
log_prob_b, path_b = modelb.decode(obs_b, algorithm="viterbi")

print("b)")
print([states[i] for i in path_b])
print("log P =", log_prob_b, "  P =", np.exp(log_prob_b))

#b prezice acelasi path dar cu probabilitate comuna mai mare