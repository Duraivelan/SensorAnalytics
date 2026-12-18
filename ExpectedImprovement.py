#Expected improvement (Bayesian optimisation step)
from scipy.stats import norm
def expected_improvement(mu, sd, best, xi=0.01):
z = (mu - best - xi) / sd
return (mu - best - xi) * norm.cdf(z) + sd * norm.pdf(z)
ei = expected_improvement(mu, sd, best=y_train.max())
next_x = X_new[ei.argmax()] # most promising recipe to try
