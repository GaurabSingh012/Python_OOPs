
class MinMaxScaler:
    def __init__(self):
        self.min_val = None 
        self.max_val = None 
        self.is_fitted = False 

    def fit(self, data):
        self.min_val = min(data) 
        self.max_val = max(data) 
        self.is_fitted = True 

    def transform(self, data):
        if not self.is_fitted:
            raise RuntimeError("Model not fitted")

        range_val = self.max_val - self.min_val 
    
        if range_val == 0:
            return data

        scaled_data = []

        for x in data:
            scaled = (x - self.min_val) / range_val
            scaled_data.append(scaled)

        return scaled_data

# Execution
my_scaler = MinMaxScaler()
raw_features = [200, 400, 600, 800, 1000]

my_scaler.fit(raw_features)
print(my_scaler.transform(raw_features))