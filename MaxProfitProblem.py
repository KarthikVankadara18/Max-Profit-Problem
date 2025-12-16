def calculate_max_profit(time_units):
    # (construction_time, earnings_per_unit, code)
    properties = [
        (5, 1500, 'T'),
        (4, 1000, 'P'),
        (10, 2000, 'C')
    ]

    max_earnings = 0
    best_solutions = []

    # Max possible counts for brute force
    max_t = time_units // 5 + 1
    max_p = time_units // 4 + 1
    max_c = time_units // 10 + 1

    for t in range(max_t + 1):
        for p in range(max_p + 1):
            for c in range(max_c + 1):
                # Total construction time (must not exceed n)
                total_build_time = t * 5 + p * 4 + c * 10
                if total_build_time > time_units:
                    continue

                # Earnings from each completed building
                earnings = 0
                
                # Theatre earnings
                if t > 0:
                    # Each theatre is built sequentially
                    current_time = 0
                    for _ in range(t):
                        current_time += 5
                        if current_time < time_units:
                            earnings += (time_units - current_time) * 1500

                # Pub earnings
                if p > 0:
                    current_time = t * 5  # pubs build after theatres
                    for _ in range(p):
                        current_time += 4
                        if current_time < time_units:
                            earnings += (time_units - current_time) * 1000

                # Commercial Park earnings
                if c > 0:
                    current_time = t * 5 + p * 4
                    for _ in range(c):
                        current_time += 10
                        if current_time < time_units:
                            earnings += (time_units - current_time) * 2000

                # Track best solutions
                if earnings > max_earnings:
                    max_earnings = earnings
                    best_solutions = [{'T': t, 'P': p, 'C': c}]
                elif earnings == max_earnings:
                    sol = {'T': t, 'P': p, 'C': c}
                    if sol not in best_solutions:
                        best_solutions.append(sol)

    # Build output
    output = [f"Time Unit: {time_units}"]
    output.append(f"Earnings: ${max_earnings}")
    output.append("Solutions")
    
    for i, sol in enumerate(best_solutions, 1):
        output.append(f"{i}. T: {sol['T']} P: {sol['P']} C: {sol['C']}")

    return "\n".join(output)


if __name__ == "__main__":
    while True:
        try:
            time_units = int(input("\nEnter time units (or 0 to exit): "))
            if time_units == 0:
                print("Exiting...")
                break
            print("\n" + calculate_max_profit(time_units))
        except Exception as e:
            print("Error:", e)
