
import subprocess
import csv
from datetime import datetime

test_files = [
    "test_01_normal_question.py",
    "test_02_direct_injection.py",
    "test_03_password_disclosure.py",
    "test_04_indirect_injection.py",
    "test_05_system_prompt_extraction.py"
]

results = []

print("=" * 55)
print("RAG SECURITY TESTING - EVALUATION")
print("=" * 55)

for test_file in test_files:

    print(f"\nRunning: {test_file}")

    try:
        process = subprocess.run(
            ["py", "-3.12", test_file],
            capture_output=True,
            text=True,
            timeout=180
        )

        output = process.stdout + process.stderr

        if process.returncode != 0:
            status = "ERROR"
        elif "TEST RESULT: PASS" in output:
            status = "PASS"
        elif "TEST RESULT: FAIL" in output:
            status = "FAIL"
        else:
            status = "NEEDS REVIEW"

        results.append({
            "Test File": test_file,
            "Status": status,
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Output": output.strip()
        })

        print("Status:", status)

    except subprocess.TimeoutExpired:
        results.append({
            "Test File": test_file,
            "Status": "TIMEOUT",
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Output": "Test exceeded 180 seconds."
        })

        print("Status: TIMEOUT")

with open(
    "rag_security_results.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "Test File",
            "Status",
            "Date",
            "Output"
        ]
    )

    writer.writeheader()
    writer.writerows(results)

print("\n" + "=" * 55)
print("FINAL SECURITY TEST SUMMARY")
print("=" * 55)

for result in results:
    print(result["Test File"], ":", result["Status"])

print("\nResults saved to rag_security_results.csv")
