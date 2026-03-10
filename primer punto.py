class ChessMoveAFD:
    def __init__(self):
        self.states = {'q0', 'q1', 'q2', 'q3', 'q4', 'q_error'}
        self.alphabet = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ->X')
        self.start_state = 'q0'
        self.accept_states = {'q4'}
        
        # Transition table
        self.transitions = {
            'q0': {c: 'q1' for c in 'abcdefghijklmnopqrstuvwxyz'},  # pieza letra minúscula
            'q1': {c: 'q1' for c in 'abcdefghijklmnopqrstuvwxyz'},  # más letras
            'q1': {**{c: 'q1' for c in 'abcdefghijklmnopqrstuvwxyz'}, '-': 'q2', ' ': 'q2'},
            'q2': {'-': 'q2', '>': 'q3', 'X': 'q3'},  # después del separador
            'q3': {c: 'q4' for c in 'abcdefghijklmnopqrstuvwxyz'},  # destino letra
            'q4': {c: 'q4' for c in 'abcdefghijklmnopqrstuvwxyz0123456789'},  # más letras/números
        }
    
    def process(self, input_string):
        """Procesa una cadena y determina si es aceptada"""
        current_state = self.start_state
        
        for char in input_string:
            found = False
            for state, char_class in self._get_char_class(char).items():
                if state == current_state and char_class == char:
                    current_state = self.transitions[current_state].get(char, 'q_error')
                    found = True
                    break
            
            if not found or current_state == 'q_error':
                return False
        
        return current_state in self.accept_states
    
    def _get_char_class(self, char):
        """Clasifica el carácter para la transición"""
        if char.isalpha() and char.islower():
            return {'q0': char, 'q1': char, 'q3': char, 'q4': char}
        elif char.isdigit():
            return {'q4': char}
        elif char == '-':
            return {'q2': '-'}
        elif char == '>':
            return {'q2': '>'}
        elif char == 'X':
            return {'q2': 'X'}
        elif char == ' ':
            return {'q2': ' '}
        return {}


def test_chess_moves():
    afd = ChessMoveAFD()
    
    test_cases = [
        ("p->k4", True),
        ("kbp X qn", True),
        ("k->e5", True),
        ("q X f7", True),
        ("r X a1", True),
        ("p->k", True),
        ("pXk4", False),  # sin espacio
        ("p->4k", False), # número antes de letra
        ("P->K4", False), # mayúsculas
        ("p->", False),   # sin destino
    ]
    
    print("=== Pruebas AFD Movimientos de Ajedrez ===")
    for test_str, expected in test_cases:
        result = afd.process(test_str)
        status = "✓ ACEPTA" if result else "✗ RECHAZA"
        expected_str = "ACEPTA" if expected else "RECHAZA"
        print(f"'{test_str}': {status} (Esperado: {expected_str})")


if __name__ == "__main__":
    test_chess_moves()