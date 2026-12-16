from sklearn.decomposition import PCA
# M: wafer maps, one row per wafer, columns = thickness at fixed measurement sites
pca = PCA(n_components=3).fit(M) # e.g. mean level, centre-edge, tilt
scores = pca.transform(M) # 3 numbers per wafer instead of ~100
# Model each component score from the recipe, then rebuild the predicted map
models = [GaussianProcessRegressor(normalize_y=True).fit(R, scores[:, k]) for k in range(3)]
def predict_map(recipe):
s = np.array([[m.predict(recipe[None, :])[0] for m in models]])
return pca.inverse_transform(s)[0]
