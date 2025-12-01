import importlib
import subprocess
import sys
import os

MUTANT_FOLDER = "Mutants"
TEST_FILE = "test_metamorphic_unittest.py"

def run_tests_with_mutant(mutant_name):
    """Run unittest for a specific mutant by temporarily modifying import path."""
    
    # Create a temporary version of the test file that imports the mutant
    with open(TEST_FILE, "r") as f:
        original_content = f.read()

    mutated_content = original_content.replace(
        "from merge_two_lists import SortedLinkedList, merge_lists",
        f"from {MUTANT_FOLDER}.{mutant_name} import SortedLinkedList, merge_lists"
    )

    # Write the temporary test file
    with open("temp_test.py", "w") as f:
        f.write(mutated_content)

    # Run the temporary test file
    result = subprocess.run(
        [sys.executable, "temp_test.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    # Clean up output formatting
    output = result.stdout.decode()
    error = result.stderr.decode()

    # Determine kill/survive
    if result.returncode != 0:
        return "KILLED", output + error
    else:
        return "SURVIVED", output + error


def main():
    mutants = sorted([f[:-3] for f in os.listdir(MUTANT_FOLDER) if f.endswith(".py")])
    results = {}
    killed = 0

    print("====================================")
    print("Running Mutation Testing")
    print("====================================")

    for mutant in mutants:
        status, logs = run_tests_with_mutant(mutant)
        results[mutant] = status

        print(f"{mutant}: {status}")

        if status == "KILLED":
            killed += 1

    total = len(mutants)
    mutation_score = (killed / total) * 100

    print("\n------------------------------------")
    print(f"Mutation Score: {mutation_score:.2f}%")
    print("------------------------------------")

    # Save results to file
    with open("mutation_results.txt", "w") as f:
        for mutant, status in results.items():
            f.write(f"{mutant}: {status}\n")
        f.write("\n")
        f.write(f"Mutation Score: {mutation_score:.2f}%\n")

    print("\nResults saved to mutation_results.txt")


if __name__ == "__main__":
    main()
