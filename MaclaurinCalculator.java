import org.antlr.v4.runtime.*;
import org.antlr.v4.runtime.tree.*;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.List;

public class MaclaurinCalculator {
    
    public static void main(String[] args) {
        if (args.length != 1) {
            System.err.println("Uso: java MaclaurinCalculator <archivo_entrada>");
            System.exit(1);
        }
        
        try {
            String input = new String(Files.readAllBytes(Paths.get(args[0])));
            calcularSerie(input);
            
        } catch (IOException e) {
            System.err.println("Error leyendo archivo: " + e.getMessage());
        }
    }
    
    public static void calcularSerie(String expresion) {
        CharStream stream = CharStreams.fromString(expresion);
        MaclaurinLexer lexer = new MaclaurinLexer(stream);
        CommonTokenStream tokens = new CommonTokenStream(lexer);
        MaclaurinParser parser = new MaclaurinParser(tokens);
        
        ParseTree tree = parser.program();
        MaclaurinBaseVisitor<Object> visitor = new MaclaurinBaseVisitor<Object>() {
            @Override
            public Object visitProgram(MaclaurinParser.ProgramContext ctx) {
                int n = Integer.parseInt(ctx.NUMBER(0).getText());
                double x = Double.parseDouble(ctx.NUMBER(1).getText());
                
                System.out.println("=== SERIE DE MACLAURIN PARA e^x ===");
                System.out.printf("Calculando %d términos para x = %.4f\n\n", n, x);
                
                double resultado = 0.0;
                System.out.println("Términos:");
                System.out.println("n\tTérmino\t\tAcumulado");
                System.out.println("----------------------------------------");
                
                for (int i = 0; i < n; i++) {
                    double termino = Math.pow(x, i) / factorial(i);
                    resultado += termino;
                    
                    System.out.printf("%d\t%.8f\t%.8f\n", i, termino, resultado);
                }
                
                System.out.println("\n========================================");
                System.out.printf("e^%.4f ≈ %.10f\n", x, resultado);
                System.out.printf("Valor real: %.10f\n", Math.exp(x));
                System.out.printf("Error: %.2e\n", Math.abs(Math.exp(x) - resultado));
                
                return null;
            }
            
            private long factorial(int n) {
                if (n <= 1) return 1;
                long fact = 1;
                for (int i = 2; i <= n; i++) {
                    fact *= i;
                }
                return fact;
            }
        };
        
        visitor.visit(tree);
    }
}