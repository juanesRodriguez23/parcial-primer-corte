class IDValidatorAFD:
    def __init__(self):
        self.states = {'q0', 'q1', 'q_error'}
        self.start_state = 'q0'
        self.accept_states = {'q1'}
        
        # Transitions
        self.transitions = {
            'q0': {c: 'q1' for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'},
            'q1': {c: 'q1' for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'}
        }
    
    def validate(self, identifier):
        """Valida si un string es un ID válido"""
        current_state = self.start_state
        
        if not identifier:  # Empty string
            return False
        
        for char in identifier:
            # Check if character is valid for current state
            if current_state == 'q0':
                if char.isalpha():
                    current_state = self.transitions['q0'].get(char, 'q_error')
                else:
                    current_state = 'q_error'
            elif current_state == 'q1':
                if char.isalnum():
                    current_state = self.transitions['q1'].get(char, 'q_error')
                else:
                    current_state = 'q_error'
            
            if current_state == 'q_error':
                return False
        
        return current_state in self.accept_states


def test_id_validator():
    validator = IDValidatorAFD()
    
    # 5 pruebas: 3 aceptadas, 2 rechazadas
    test_cases = [
        # Deben ACEPTAR
        ("variable1", True, "ACEPTA"),
        ("Test123", True, "ACEPTA"),
        ("x", True, "ACEPTA"),
        
        # Deben RECHAZAR
        ("123test", False, "RECHAZA"),  # empieza con número
        ("var@able", False, "RECHAZA"), # carácter especial
    ]
    
    print("=== Validador de IDs (AFD) ===")
    print("Expresión regular: [A-Za-z][A-Za-z0-9]*\n")
    
    for test_str, expected, expected_msg in test_cases:
        result = validator.validate(test_str)
        status = "✓ ACEPTA" if result else "✗ RECHAZA"
        
        # Verificar si coincide con lo esperado
        match = "✅ Correcto" if result == expected else "❌ Error"
        
        print(f"'{test_str}': {status} (Esperado: {expected_msg}) {match}")


if __name__ == "__main__":
    test_id_validator()