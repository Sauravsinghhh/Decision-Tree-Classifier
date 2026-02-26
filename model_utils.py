import numpy as np
from sklearn.tree import DecisionTreeClassifier

class FruitClassifier:
    def __init__(self):
        # Sample data: [Texture (1: Smooth, 0: Bumpy), Color (1: Red, 0: Orange)]
        self.X = np.array([[1, 1], [1, 0], [0, 1], [0, 0], [1, 1], [0, 0]])
        self.y = [1, 1, 0, 0, 1, 0]  # 1: Apple, 0: Orange
        self.model = DecisionTreeClassifier().fit(self.X, self.y)
        
        self.ENCODE = {"smooth": 1, "bumpy": 0, "red": 1, "orange": 0}
        self.LABEL = {1: "Apple", 0: "Orange"}

    def predict(self, texture: str, color: str) -> str:
        """Predicts the fruit based on texture and color."""
        try:
            t_encoded = self.ENCODE[texture.lower()]
            c_encoded = self.ENCODE[color.lower()]
            prediction = self.model.predict([[t_encoded, c_encoded]])[0]
            return self.LABEL[prediction]
        except KeyError as e:
            return f"Error: Invalid input {e}"
        except Exception as e:
            return f"Error: {str(e)}"

# Singleton instance for easy import
classifier = FruitClassifier()
