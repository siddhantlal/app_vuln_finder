import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileResults;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;

public class HeadlessDecompiler extends GhidraScript {
    @Override
    public void run() throws Exception {
        // 1. Force print START marker immediately
        println("--- START DECOMPILATION ---");

        try {
            DecompInterface decompInterface = new DecompInterface();
            
            // Check if program loaded
            if (currentProgram == null) {
                println("// Error: No program loaded");
                return;
            }

            decompInterface.openProgram(currentProgram);
            
            FunctionIterator functions = currentProgram.getFunctionManager().getFunctions(true);
            int count = 0;
            
            while (functions.hasNext()) {
                Function func = functions.next();
                
                // Skip thunks (jumpers) to save space
                if (func.getName().toLowerCase().contains("thunk")) continue;
                
                DecompileResults results = decompInterface.decompileFunction(func, 30, monitor);
                
                if (results.decompileCompleted()) {
                    println("// Function: " + func.getName());
                    println(results.getDecompiledFunction().getC());
                    println("");
                    count++;
                } else {
                    println("// Error decompiling " + func.getName() + ": " + results.getErrorMessage());
                }
            }
            
            if (count == 0) {
                println("// Warning: No functions found to decompile.");
            }
            
            decompInterface.dispose();

        } catch (Exception e) {
            println("// CRITICAL JAVA ERROR: " + e.getMessage());
            e.printStackTrace(); // This prints to the log for us to see
        } finally {
            // 2. Force print END marker no matter what
            println("--- END DECOMPILATION ---");
        }
    }
}