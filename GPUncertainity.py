#Gaussian process with uncertainty
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import Matern, WhiteKernel
gp = GaussianProcessRegressor(Matern(nu=2.5) + WhiteKernel(), normalize_y=True)
gp.fit(X_train, y_train)
mu, sd = gp.predict(X_new, return_std=True) 
