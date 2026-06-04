
class BaseMetric:
    def __init__(self):
        self.metric_name = "Base"
        self.computation_timme = 0.0

    def calculate(self, y_true, y_pred):
        raise NotImplementedError("Subclasses must implement calculate().")
    
class AccuracyMetric(BaseMetric):
    def __init__(self):
        super().__init__()
        self.metric_name = "Accuracy"

    def calculate(self, y_true: list, y_pred: list):
        match = 0
        total = len(y_true)

        for actual, predicted in zip(y_true, y_pred):
            if actual == predicted:
                match += 1

        accuracy = float(match/total)
        return accuracy

class ErrorRateMetric(BaseMetric):
    def __init__(self):
        super().__init__()
        self.metric_name = "Error Rate"

    def calculate(self, y_true: list, y_pred: list):
        mis_match = 0 
        total = len(y_true)

        for acutal, predicted in zip(y_true, y_pred):
            if acutal != predicted:
                mis_match += 1

        error = float(mis_match/total)
        return error 

metrics_pipeline = [AccuracyMetric(), ErrorRateMetric()]
true_labels = [1, 0, 1, 1, 0]
predictions = [1, 0, 0, 1, 0] 

for metric in metrics_pipeline:
    print(f'{metric.metric_name} : {metric.calculate(true_labels, predictions)}')
