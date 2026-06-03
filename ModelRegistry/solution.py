class ModelRegistry:
    MAX_MODELS_ALLOWED = 3
    current_active_models = 0

    def __init__(self, model_name):
        self.name = model_name
        self.registered = False

        if ModelRegistry.current_active_models >= ModelRegistry.MAX_MODELS_ALLOWED:
            raise MemoryError("Server capacity reached.")

        ModelRegistry.current_active_models += 1
        self.registered = True

    def __del__(self):
        if self.registered:
            ModelRegistry.current_active_models -= 1
            print(f"Model {self.name} deleted from RAM.")

m1 = ModelRegistry("XGBoost")
m2 = ModelRegistry("RandomForest")
m3 = ModelRegistry("SVM")

print(f"No. of active Model: {ModelRegistry.current_active_models}")

try:
    m4 = ModelRegistry("NeuralNet")
except MemoryError as e:
    print(e)

del m3

print(f"No. of active Model: {ModelRegistry.current_active_models}")

try:
    m4 = ModelRegistry("NeuralNet")
except MemoryError as e:
    print(e)

print(f"No. of active Model: {ModelRegistry.current_active_models}")

print("Program ending...")
