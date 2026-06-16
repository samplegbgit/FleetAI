def fleet_report(data):

    print("\n--- Fleet Report ---\n")

    total_mileage = 0

    for vehicle, mileage, fuel in data:

        mileage = float(mileage)
        fuel = float(fuel)

        efficiency = mileage / fuel

        total_mileage += mileage

        print(f"{vehicle}")
        print(f"Fuel Efficiency: {round(efficiency,2)} km/l")

        if efficiency < 8:
            print("Maintenance Check Recommended")

        print()

    print("Total Fleet Mileage:", total_mileage, "km")