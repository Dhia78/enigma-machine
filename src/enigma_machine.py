from typing import List, Optional
from .rotor import Rotor
from .reflector import Reflector
from .plugboard import Plugboard

class EnigmaMachine:
    
    def __init__(
        self,
        rotor_names: List[str],
        rotor_positions: List[int],
        rotor_rings: Optional[List[int]] = None,
        reflector_name: str = "B",
        plugboard_pairs: str = "",
    ) -> None:
        if len(rotor_names) != 3:
            raise ValueError("Exactly 3 rotors are required")
        if len(rotor_positions) != 3:
            raise ValueError("Exactly 3 initial positions are required")
        if len(set(rotor_names)) != 3:
            raise ValueError("Rotors must be different")
        
        ring_settings = rotor_rings or [0, 0, 0]
        
        self.rotors = [
            Rotor(rotor_names[0], rotor_positions[0], ring_settings[0]),
            Rotor(rotor_names[1], rotor_positions[1], ring_settings[1]),
            Rotor(rotor_names[2], rotor_positions[2], ring_settings[2]),
        ]
        
        self.reflector = Reflector(reflector_name)
        self.plugboard = Plugboard()
        self.plugboard_pairs = plugboard_pairs
        
        if plugboard_pairs:
            self._configure_plugboard(plugboard_pairs)
        
        self.ring_settings = ring_settings
    
    def _configure_plugboard(self, pairs_str: str) -> None:
        pairs = pairs_str.strip().split()
        for pair in pairs:
            pair = pair.strip()
            if len(pair) == 2 and pair[0] != pair[1]:
                self.plugboard.add_connection(pair[0], pair[1])
    
    def step_rotors(self) -> None:
        middle_should_step = self.rotors[2].current_position == self.rotors[2].notch_position
        
        left_should_step = self.rotors[1].current_position == self.rotors[1].notch_position
        
        if middle_should_step:
            self.rotors[1].rotate()
        
        if left_should_step:
            self.rotors[0].rotate()
        
        self.rotors[2].rotate()
    
    def encode_character(self, char: str) -> str:
        char = char.upper()
        if not ('A' <= char <= 'Z'):
            raise ValueError("Only letters A-Z can be encoded")
        
        self.step_rotors()
        
        signal = ord(char) - ord('A')
        
        signal = self.plugboard.pass_signal(signal)
        
        for rotor in reversed(self.rotors):
            signal = rotor.pass_signal_forward(signal)
        
        signal = self.reflector.reflect(signal)
        
        for rotor in self.rotors:
            signal = rotor.pass_signal_backward(signal)
        
        signal = self.plugboard.pass_signal(signal)
        
        return chr(signal + ord('A'))
    
    def encode_message(self, message: str) -> str:
        result = []
        for char in message.upper():
            if 'A' <= char <= 'Z':
                result.append(self.encode_character(char))
            else:
                result.append(char)
        return ''.join(result)
    
    def set_rotor_positions(self, positions: List[int]) -> None:
        if len(positions) != 3:
            raise ValueError("Exactly 3 positions are required")
        for i, pos in enumerate(positions):
            self.rotors[i].set_position(pos)
    
    def get_rotor_positions(self) -> List[str]:
        return [rotor.get_position_letter() for rotor in self.rotors]
    
    def get_configuration(self) -> dict:
        return {
            "rotors": [rotor.name for rotor in self.rotors],
            "positions": self.get_rotor_positions(),
            "reflector": self.reflector.name,
            "plugboard": self.plugboard.get_connections(),
            "ring_settings": self.ring_settings,
        }
    
    def __repr__(self) -> str:
        config = self.get_configuration()
        rotors_str = "-".join(config["rotors"])
        positions_str = "".join(config["positions"])
        return (
            f"EnigmaMachine(rotors={rotors_str}, positions={positions_str}, "
            f"reflector={config['reflector']})"
        )