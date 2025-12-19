from typing import Dict, Set
class Plugboard:
    
    def __init__(self, max_pairs: int = 10) -> None:
        self.connections: Dict[int, int] = {}
        self.max_pairs = max_pairs
    
    def add_connection(self, letter1: str, letter2: str) -> None:
        if len(letter1) != 1 or len(letter2) != 1:
            raise ValueError("Parameters must be single characters")
        
        letter1 = letter1.upper()
        letter2 = letter2.upper()
        
        if not ('A' <= letter1 <= 'Z' and 'A' <= letter2 <= 'Z'):
            raise ValueError("Characters must be between A and Z")
        
        if letter1 == letter2:
            raise ValueError("A letter cannot be connected to itself")
        
        val1 = ord(letter1) - ord('A')
        val2 = ord(letter2) - ord('A')
        
        if val1 in self.connections or val2 in self.connections:
            raise ValueError(
                f"Letters {letter1} or {letter2} are already paired"
            )
        
        if len(self.connections) >= 2 * self.max_pairs:
            raise ValueError(f"Maximum number of pairs ({self.max_pairs}) reached")
        
        self.connections[val1] = val2
        self.connections[val2] = val1
    
    def remove_connection(self, letter: str) -> None:
        letter = letter.upper()
        val = ord(letter) - ord('A')
        
        if val not in self.connections:
            raise ValueError(f"Letter {letter} is not connected")
        
        paired_val = self.connections[val]
        del self.connections[val]
        del self.connections[paired_val]
    
    def pass_signal(self, signal: int) -> int:
        return self.connections.get(signal, signal)
    
    def get_connections(self) -> Dict[str, str]:
        seen: Set[int] = set()
        result = {}
        
        for val, paired_val in self.connections.items():
            if val not in seen and paired_val not in seen:
                letter1 = chr(val + ord('A'))
                letter2 = chr(paired_val + ord('A'))
                result[letter1] = letter2
                seen.add(val)
                seen.add(paired_val)
        
        return result
    
    def reset(self) -> None:
        self.connections.clear()
    
    def __repr__(self) -> str:
        connections_str = ", ".join(
            f"{chr(k + ord('A'))}<->{chr(v + ord('A'))}"
            for k, v in sorted(self.connections.items()) if k < v
        )
        return f"Plugboard({connections_str if connections_str else 'empty'})"