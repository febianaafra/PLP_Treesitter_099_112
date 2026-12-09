def generate_report(results):
    passed = sum(1 for r in results if r["status"] == "PASS")
    print("STATIC CODE ANALYSIS (numeric type DSL)\n")
    for r in results:
        print(f"[{r['status']:5}] {r['rule']}   ({r['detail']})")
    print(f"\nFinal result: {passed}/{len(results)} rules passed")