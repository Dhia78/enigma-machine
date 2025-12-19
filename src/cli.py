import sys
import os
from typing import Optional

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from .enigma_machine import EnigmaMachine
from .rotor import Rotor
class EnigmaCLI:
    
    def __init__(self):
        self.machine: Optional[EnigmaMachine] = None
        self.running = True
    
    def print_header(self) -> None:
        print("\n" + "=" * 60)
        print("ENIGMA MACHINE - Command Line")
        print("=" * 60 + "\n")
    
    def print_help(self) -> None:
        help_text = """
AVAILABLE COMMANDS:
  config    - Configure a new Enigma machine
  encode    - Encode a message
  status    - Display current machine state
  reset     - Reset machine configuration
  help      - Display this help
  quit      - Exit the program

USAGE EXAMPLE:
  1. Type 'config' to configure the machine
  2. Type 'encode' to encode a message
  3. Type 'status' to view the configuration
        """
        print(help_text)
    
    def configure_machine(self) -> None:
        print("\n--- Enigma Machine Configuration ---\n")
        
        valid_rotors = ["I", "II", "III", "IV", "V"]
        print(f"Available rotors: {', '.join(valid_rotors)}\n")
        
        while True:
            rotor_input = input("Enter 3 rotors (ex: I II III): ").strip().upper()
            rotors = rotor_input.split()
            
            if len(rotors) == 3:
                if not all(r in valid_rotors for r in rotors):
                    invalid = [r for r in rotors if r not in valid_rotors]
                    print(f"Error: Invalid rotor(s): {', '.join(invalid)}. Use I, II, III, IV, or V.")
                    continue
                if len(set(rotors)) < 3:
                    print("Error: Rotors must be different. You cannot use the same rotor twice.")
                    continue
                break
            else:
                print("Error: You must enter exactly 3 rotors.")      

        while True:
            pos_input = input("Enter initial positions (A-Z, ex: A A A): ").strip().upper()
            positions_letters = pos_input.split()
            if len(positions_letters) == 3 and all(len(p) == 1 and p.isalpha() for p in positions_letters):
                positions = [ord(p) - ord('A') for p in positions_letters]
                break
            print("Error: You must enter 3 letters (A-Z).")

        while True:
            reflector = input("Select reflector (B/C, default B): ").strip().upper()
            if not reflector:
                reflector = "B"
            if reflector in ["B", "C"]:
                break
            print("Error: Reflector must be B or C.")

        while True:
            ring_input = input("Enter ring settings (A-Z, ex: A A A): ").strip().upper()
            ring_letters = ring_input.split()
            if len(ring_letters) == 3 and all(len(r) == 1 and r.isalpha() for r in ring_letters):
                ring_settings = [ord(r) - ord('A') for r in ring_letters]
                break
            print("Error: Please enter 3 letters (A-Z) for ring settings.")

        try:
            self.machine = EnigmaMachine(
                rotor_names=rotors,
                rotor_positions=positions,
                rotor_rings=ring_settings,
                reflector_name=reflector,
            )
        except Exception as e:
            print(f"\n[!] Fatal configuration error: {e}")
            return

        if input("\nConfigure plugboard? (y/n): ").lower() == "y":
            self.configure_plugboard()
        
        print(f"\n[OK] Machine configured: EnigmaMachine(rotors={'-'.join(rotors)}, positions={''.join(positions_letters)}, ring_settings={''.join(ring_letters)}, reflector={reflector})")
        self.show_status()
    
    def configure_plugboard(self) -> None:
        print("\nPlugboard Configuration (up to 10 pairs)")
        print("Type 'done' when finished\n")
        
        while len(self.machine.plugboard.connections) < 20:
            try:
                pair = input("Enter a pair (ex: A Z) or 'done': ").strip().upper()
                
                if pair == "DONE":
                    break
                
                parts = pair.split()
                if len(parts) != 2:
                    print("Invalid format. Use 'A Z'")
                    continue
                
                self.machine.plugboard.add_connection(parts[0], parts[1])
                print(f"{parts[0]} <-> {parts[1]} added")
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"Error: {e}")
    
    def encode_message(self) -> None:
        if not self.machine:
            print("Please configure the machine first (command 'config')")
            return
        
        while True:
            message = input("\nEnter the message to encode (A-Z only): ").strip().upper()
            
            if not message:
                print("Error: Empty message.")
                continue
            
            if not message.isalpha():
                print("Error: Message must contain ONLY letters (A-Z). No spaces, numbers or symbols.")
                continue
            
            break
        
        try:
            encoded = self.machine.encode_message(message)
            print(f"\nOriginal message:  {message}")
            print(f"Encoded message:   {encoded}")
            
            self.show_status()
        except Exception as e:
            print(f"Error during encoding: {e}")
    
    def show_status(self) -> None:
        if not self.machine:
            print("No machine configured")
            return
        
        config = self.machine.get_configuration()
        ring_letters = " ".join(chr(ord('A') + r) for r in self.machine.ring_settings)
        
        print("\n" + "=" * 50)
        print("CURRENT CONFIGURATION")
        print("=" * 50)
        print(f"Rotors:          {' - '.join(config['rotors'])}")
        print(f"Grund Settings:  {' '.join(config['positions'])}") 
        print(f"Ring Settings:   {ring_letters}")           
        print(f"Reflector:       {config['reflector']}")
        
        if config['plugboard']:
            plugboard_str = ", ".join(
                f"{k}<->{v}" for k, v in config['plugboard'].items()
            )
            print(f"Plugboard:       {plugboard_str}")
        else:
            print("Plugboard:       (empty)")
        print("=" * 50 + "\n")
    
    def reset_machine(self) -> None:
        self.machine = None
        print("Machine configuration reset. Type 'config' to configure a new machine.")
    
    def run(self) -> None:
        self.print_header()
        self.print_help()
        
        while self.running:
            try:
                command = input("\nEnter command (help for commands): ").strip().lower()
                
                if command == "config":
                    self.configure_machine()
                elif command == "encode":
                    self.encode_message()
                elif command == "status":
                    self.show_status()
                elif command == "reset":
                    self.reset_machine()
                elif command == "help":
                    self.print_help()
                elif command == "quit":
                    self.running = False
                else:
                    print(f"Unknown command: '{command}'. Type 'help' for help.")
            except KeyboardInterrupt:
                print("\n\nProgram interrupted")
                self.running = False
            except Exception as e:
                print(f"Error: {e}")

if __name__ == "__main__":
    cli = EnigmaCLI()
    cli.run()