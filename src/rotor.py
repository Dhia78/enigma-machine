from enum import Enum
from typing import Dict
class RotorPosition(Enum):
    LEFT = 0
    MIDDLE = 1
    RIGHT = 2
class Rotor:
    WIRINGS: Dict[str, str] = {
        "I": "EKMFLGDQVZNTOWYHXUSPAIBRCJ",
        "II": "AJDKSIRUXBLHWTMCQGZNPYFVOE",
        "III": "BDFHJLCPRTXVZNYEIWGAKMUSQO",
        "IV": "ESOVPZJAYQUIRHXLNFTGKDCMWB",
        "V": "VZBRGITYUPSDNHLXAWMJQOFECK",
    }
    
    NOTCH_POSITIONS: Dict[str, int] = {
        "I": 16,    # Q->R
        "II": 4,    # E->F
        "III": 21,  # V->W
        "IV": 9,    # J->K
        "V": 25,    # Z->A
    }
    
    def __init__(self, name: str, initial_position: int = 0, ring_setting: int = 0) -> None:
        if name not in self.WIRINGS:
            raise ValueError(f"Invalid rotor '{name}'. Must be I-V")
        if not 0 <= initial_position <= 25:
            raise ValueError("Position must be between 0 and 25")
        if not 0 <= ring_setting <= 25:
            raise ValueError("Ring setting must be between 0 and 25")
        
        self.name = name
        self.wiring = self.WIRINGS[name]
        self.notch_position = self.NOTCH_POSITIONS[name]
        self.current_position = initial_position
        self.ring_setting = ring_setting
    
    def rotate(self) -> bool:
        self.current_position = (self.current_position + 1) % 26
        return self.current_position == self.notch_position
    
    def pass_signal_forward(self, signal: int) -> int:
        adjusted_input = (signal + self.current_position - self.ring_setting) % 26
        
        output = ord(self.wiring[adjusted_input]) - ord('A')
        
        return (output - self.current_position + self.ring_setting) % 26
    
    def pass_signal_backward(self, signal: int) -> int:
        adjusted_input = (signal + self.current_position - self.ring_setting) % 26
        
        output = self.wiring.find(chr(adjusted_input + ord('A')))
        
        return (output - self.current_position + self.ring_setting) % 26
    
    def set_position(self, position: int) -> None:
        if not 0 <= position <= 25:
            raise ValueError("Position must be between 0 and 25")
        self.current_position = position
    
    def get_position_letter(self) -> str:
        return chr(self.current_position + ord('A'))
    
    def __repr__(self) -> str:
        return f"Rotor({self.name}, position={self.get_position_letter()})"