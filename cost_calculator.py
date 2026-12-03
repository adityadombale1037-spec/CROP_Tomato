def calculate_cost(farm_size, cost_per_acre, budget):

    if farm_size <= 0 or cost_per_acre < 0 or budget < 0:
        return {
            "error": "Invalid input values"
        }

    total_cost = farm_size * cost_per_acre

    if total_cost <= budget:
        budget_status = "Within Budget"
    else:
        budget_status = "Over Budget"

    return {
        "farm_size": farm_size,
        "cost_per_acre": cost_per_acre,
        "total_cost": round(total_cost, 2),
        "budget": budget,
        "budget_status": budget_status,
        "remaining_budget": round(budget - total_cost, 2)
    }


def compare_treatments(treatment_options, farm_size, budget):

    if farm_size <= 0 or budget < 0:
        return {
            "error": "Invalid farm size or budget"
        }

    comparison = []

    for treatment in treatment_options:

        cost_per_acre = treatment["cost_per_acre"]
        total_cost = farm_size * cost_per_acre

        if total_cost <= budget:
            status = "Within Budget"
        else:
            status = "Over Budget"

        comparison.append({
            "option": treatment["option"],
            "medicine_name": treatment["medicine_name"],
            "dose_per_acre": treatment["dose_per_acre"],
            "cost_per_acre": cost_per_acre,
            "total_cost": round(total_cost, 2),
            "budget_status": status,
            "remaining_budget": round(budget - total_cost, 2)
        })

    affordable_options = [
        item for item in comparison
        if item["budget_status"] == "Within Budget"
    ]

    affordable_options.sort(key=lambda x: x["total_cost"])

    return {
        "all_options": comparison,
        "affordable_options": affordable_options,
        "cheapest_option": (
            affordable_options[0] if affordable_options else None
        )
    }