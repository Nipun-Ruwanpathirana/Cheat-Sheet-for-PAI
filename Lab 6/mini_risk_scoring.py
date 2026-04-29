"""
REFLECTION (Part D)[cite: 25, 26]:
1. Where did abstraction help?
   Abstraction (RiskModel) created a contract. The `classify` pipeline depends only on this
   contract, not on specific classes. This decoupled the "scorer logic" from the "pipeline logic."

2. Where did polymorphism save you from if/else?
   In the `classify` loop, we call `model.predict_proba(text)` on every item. We didn't need
   conditional logic like `if type(m) == KeywordModel:` to determine how to get the score.

3. What would change if you added a real ML model?
   We would simply create a new class (e.g., `BertModel(RiskModel)`), load weights in `__init__`,
   and run the tensor inference in `predict_proba`. The `classify` function would remain 100% unchanged.
"""

from abc import ABC, abstractmethod

# --- PART A: Core Abstraction  ---

class RiskModel(ABC):
    """Abstract base class for all risk scoring strategies."""
    
    @abstractmethod
    def predict_proba(self, text: str) -> float:
        """Returns a risk score between [0, 1]."""
        pass


# --- PART A & C: Concrete Models  ---

class KeywordModel(RiskModel):
    """Higher score if toxic words appear[cite: 15]."""
    
    def __init__(self, toxic_words=None):
        if toxic_words is None:
            self.toxic_words = ["bad", "spam", "scam", "cheat", "stupid"]
        else:
            self.toxic_words = toxic_words

    def predict_proba(self, text: str) -> float:
        text_lower = text.lower()
        for word in self.toxic_words:
            if word in text_lower:
                return 0.9  # High risk if keyword found
        return 0.1  # Low risk otherwise


class LengthModel(RiskModel):
    """Longer text slightly higher score[cite: 16]."""

    def predict_proba(self, text: str) -> float:
        # Heuristic: Risk increases with length, capped at 1.0
        # Example: 100 characters = 1.0 risk
        score = len(text) / 100.0
        return min(1.0, score)


class VowelRatioModel(RiskModel):
    """Part C: More vowels -> assume 'nicer' -> lower risk[cite: 23]."""

    def predict_proba(self, text: str) -> float:
        if not text:
            return 0.5
        
        vowels = set("aeiouAEIOU")
        vowel_count = sum(1 for char in text if char in vowels)
        ratio = vowel_count / len(text)
        
        # Logic: High vowel ratio (0.4+) -> Low Risk (0.0)
        # Low vowel ratio (0.0) -> High Risk (1.0)
        # Formula: 1.0 - (ratio * 2) clamped to [0, 1]
        risk = 1.0 - (ratio * 2.5) 
        return max(0.0, min(1.0, risk))


# --- PART B: Polymorphic Pipeline  ---

def classify(text: str, models: list[RiskModel], threshold: float = 0.5) -> str:
    """
    Calculates average risk across models. 
    Returns 'FLAG' if avg > threshold else 'OK'.
    """
    total_score = 0.0
    
    # Polymorphism in action: calling .predict_proba() regardless of subtype [cite: 20]
    for model in models:
        total_score += model.predict_proba(text)
        
    avg_score = total_score / len(models)
    
    # Return decision based on threshold [cite: 21]
    if avg_score > threshold:
        return "FLAG"
    else:
        return "OK"


# --- Execution and Experiments [cite: 24, 39, 41] ---

if __name__ == "__main__":
    # 1. Instantiate models (pluggable strategy)
    models = [
        KeywordModel(),
        LengthModel(),
        VowelRatioModel() # Third strategy added [cite: 22]
    ]

    # 2. Define sample texts [cite: 24]
    sample_texts = [
        "Hello friend",                     # Short, nice
        "You are stupid and bad",           # Short, toxic keywords
        "This is a very long message that goes on and on to trigger length check but has no bad words really.", # Long
        "Brrr Grrr Pfft",                   # Low vowels (looks angry/spammy)
        "Aeiou aeiou nice audio",           # High vowels
    ]

    # 3. Experiment with Thresholds 0.5, 0.4, 0.7 [cite: 24]
    thresholds = [0.5, 0.4, 0.7]

    print(f"{'TEXT':<60} | {'THRESH':<6} | {'RESULT'}")
    print("-" * 80)

    for thresh in thresholds:
        print(f"\n--- Testing Threshold: {thresh} ---")
        for text in sample_texts:
            result = classify(text, models, threshold=thresh)
            # Truncate text for display neatness
            display_text = (text[:57] + '...') if len(text) > 57 else text
            print(f"{display_text:<60} | {thresh:<6} | {result}")




            """
            The model operates on the inverse assumption that text with a higher density of vowels is "nicer," meaning a high vowel count must result in a low risk score. 
            First, the code calculates the ratio of vowels to total characters to determine the specific "vowel density" of the message. 
            To convert this density into a risk metric, we multiply the ratio by 2.5 to normalize typical English speech patterns and then subtract that value from 1.0. 
            This mathematical approach ensures that standard text (approx. 40% vowels) results in a safe risk score of zero, while a text with no vowels (like "Grrr") results 
            in a high risk of 1.0. Finally, the max() and min() functions are applied to clamp the result, ensuring the final score never exceeds the strictly required probability 
            range of [0, 1].

            Oytput: 
                    TEXT                                                         | THRESH | RESULT
                    --------------------------------------------------------------------------------

                    --- Testing Threshold: 0.5 ---
                    Hello friend                                                 | 0.5    | OK
                    You are stupid and bad  
                    This is a very long message that goes on and on to trigge... | 0.5    | FLAG
                    Brrr Grrr Pfft                                               | 0.5    | OK
                    This is a very long message that goes on and on to trigge... | 0.5    | FLAG
                    This is a very long message that goes on and on to trigge... | 0.5    | FLAG
                    This is a very long message that goes on and on to trigge... | 0.5    | FLAG
                    Brrr Grrr Pfft                                               | 0.5    | OK
                    Aeiou aeiou nice audio                                       | 0.5    | OK

                    --- Testing Threshold: 0.4 ---
                    Hello friend                                                 | 0.4    | OK
                    You are stupid and bad                                       | 0.4    | FLAG
                    This is a very long message that goes on and on to trigge... | 0.4    | FLAG
                    Brrr Grrr Pfft                                               | 0.4    | FLAG
                    Aeiou aeiou nice audio                                       | 0.4    | OK

                    --- Testing Threshold: 0.7 ---
                    Hello friend                                                 | 0.7    | OK
                    You are stupid and bad                                       | 0.7    | OK
                    This is a very long message that goes on and on to trigge... | 0.7    | FLAG
                    Brrr Grrr Pfft                                               | 0.7    | OK
                    Aeiou aeiou nice audio                                       | 0.7    | OK
            """