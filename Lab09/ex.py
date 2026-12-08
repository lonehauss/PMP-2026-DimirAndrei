import numpy as np
import matplotlib.pyplot as plt
import pymc as pm
import arviz as az

np.random.seed(1)
N = 100

alpha_real = 1500 #base income
beta_real  = 120 #each extra year adds ~120
sigma_real = 200 #noise

x = np.random.uniform(0, 20, N)
eps_real = np.random.normal(0, sigma_real, N)
y = alpha_real + beta_real * x + eps_real

plt.scatter(x, y, s=12)
plt.xlabel("Years of experience")
plt.ylabel("Monthly income")
plt.show()

with pm.Model() as model_income:
    #priors
    alpha = pm.Normal("alpha", mu=1000, sigma=1000)
    beta  = pm.Normal("beta",  mu=0,    sigma=100)
    sigma = pm.HalfCauchy("sigma", beta=500)

    #mean
    mu = pm.Deterministic("mu", alpha + beta * x)

    #likelihood
    y_pred = pm.Normal("y_pred", mu=mu, sigma=sigma, observed=y)

    idata = pm.sample(2000, tune=2000, chains=4, cores=1, random_seed=42)

az.plot_trace(idata, var_names=["alpha", "beta", "sigma"])
plt.show()
print(az.summary(idata, var_names=["alpha", "beta", "sigma"]))