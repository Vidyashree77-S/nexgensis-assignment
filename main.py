import json
import math

# Function to calculate Euclidean distance
def distance(p1, p2):
    return math.sqrt(
        (p1[0]-p2[0])**2 +
        (p1[1]-p2[1])**2
    )

# Read JSON file
with open("data.json", "r") as file:
    data = json.load(file)

warehouses = data["warehouses"]
warehouse_map = {}

for w in warehouses:
    warehouse_map[w["id"]] = w["location"]
agents = data["agents"]
packages = data["packages"]

# Current positions of agents
agent_positions = {}

for agent in agents:
    agent_positions[agent["id"]] = agent["location"]

report = {}

# Initialize report
for agent in agents:
    agent_id = agent["id"]
    report[agent_id] = {
        "packages_delivered": 0,
        "total_distance": 0
    }

# Process each package
for package in packages:

    warehouse_name = package["warehouse_id"]

    warehouse_location = warehouse_map[warehouse_name]

    nearest_agent = None
    shortest = float("inf")

    # Find nearest agent
    for agent, location in agent_positions.items():

        d = distance(
            location,
            warehouse_location
        )

        if d < shortest:
            shortest = d
            nearest_agent = agent

    destination = package["destination"]

    pickup_distance = distance(
        agent_positions[nearest_agent],
        warehouse_location
    )

    delivery_distance = distance(
        warehouse_location,
        destination
    )

    total = pickup_distance + delivery_distance

    report[nearest_agent][
        "packages_delivered"
    ] += 1

    report[nearest_agent][
        "total_distance"
    ] += total

    # Update location after delivery
    agent_positions[
        nearest_agent
    ] = destination

# Efficiency calculation
for agent in report:

    delivered = report[agent][
        "packages_delivered"
    ]

    if delivered > 0:

        efficiency = (
            report[agent][
                "total_distance"
            ] / delivered
        )

    else:
        efficiency = float("inf")

    report[agent][
        "total_distance"
    ] = round(
        report[agent][
            "total_distance"
        ],
        2
    )

    report[agent][
        "efficiency"
    ] = round(
        efficiency,
        2
    )

# Best agent
best = min(
    report,
    key=lambda x:
    report[x]["efficiency"]
)

report["best_agent"] = best

# Save report
with open(
    "report.json",
    "w"
) as file:

    json.dump(
        report,
        file,
        indent=4
    )

print("Report generated successfully")