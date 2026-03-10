module Main where

import System.CPUTime
import Text.Printf

-- Algoritmo recursivo de Euclides en Haskell
gcdRecursive :: Integer -> Integer -> Integer
gcdRecursive a 0 = a
gcdRecursive a b = gcdRecursive b (a `mod` b)

-- Versión con pattern matching
gcdPattern :: Integer -> Integer -> Integer
gcdPattern a 0 = a
gcdPattern a b = gcdPattern b (a `mod` b)

-- Medición de tiempo
measureTime :: (Integer -> Integer -> Integer) -> Integer -> Integer -> Integer -> IO Double
measureTime func a b iterations = do
    start <- getCPUTime
    let loop 0 = return ()
        loop n = do
            let _ = func a b
            loop (n - 1)
    loop iterations
    end <- getCPUTime
    let diff = fromIntegral (end - start) / 1e12
    return diff

main :: IO ()
main = do
    let testCases = [(48, 18), (1071, 462), (123456, 7890), (1000000, 100), (987654321, 123456789)]
    let iterations = 100000
    
    putStrLn "=== ALGORITMO DE EUCLIDES - HASKELL ==="
    printf "Iteraciones por prueba: %d\n\n" iterations
    
    mapM_ processTestCase $ zip [1..] testCases
  where
    processTestCase (i, (a, b)) = do
        let result = gcdRecursive a b
        timeRec <- measureTime gcdRecursive a b (fromIntegral iterations)
        timePat <- measureTime gcdPattern a b (fromIntegral iterations)
        
        printf "Caso %d: gcd(%d, %d) = %d\n" i a b result
        printf "  Recursivo: %.6f segundos\n" timeRec
        printf "  Pattern Matching: %.6f segundos\n" timePat
        printf "  Diferencia: %.2f%%\n\n" 
               ((timePat - timeRec) / timeRec * 100)