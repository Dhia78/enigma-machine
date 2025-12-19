from typing import Dict 
class Reflector:
    
    WIRINGS: Dict[str, str] = {
        "B": "YRUHQSLDPXNGOKMIEBFZCWVJAT",
        "C": "FVPJIAOYEDRZXWGCTKUQSBNMHL",
    }   
    
    def __init__(self, name: str = "B") -> None:
        if name not in self.WIRINGS:
            raise ValueError(f"Invalid reflector '{name}'. Must be B or C")
        
        self.name = name
        self.wiring = self.WIRINGS[name]
    
    def reflect(self, signal: int) -> int:
        return ord(self.wiring[signal]) - ord('A')
    
    def __repr__(self) -> str:
        return f"Reflector({self.name})"