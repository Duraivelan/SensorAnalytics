# EKF: linearise with the Jacobian at the current estimate
F = jacobian_f(x) # df/dx
P = F @ P @ F.T + Q
# UKF: push sigma points through the real nonlinear function
pts = sigma_points(x, P) pts_next = np.array([f(p) for p in pts])
x = weights_m @ pts_next
