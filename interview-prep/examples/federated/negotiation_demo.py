"""Multi-agent coordination with minimal information: a toy proposal-response protocol.

A shipper must place 120 pallets with three carriers. Each carrier keeps its capacity and its cost
private. The shipper proposes an allocation; each carrier answers only "accept" or "reject" plus a
coarse satisfaction level. The shipper shifts load until every carrier accepts.

This is an illustration of the idea of proposal-response exchanges with minimal disclosure.
It is not the algorithm from the AI Spaces paper or from Fujitsu.

Run:  python negotiation_demo.py
"""


class CarrierAgent:
    """Represents one carrier. Capacity and cost never leave this object."""

    def __init__(self, name, capacity, cost_per_pallet):
        self.name, self._capacity, self._cost = name, capacity, cost_per_pallet

    def respond(self, pallets, price_per_pallet):
        if pallets > self._capacity or price_per_pallet < self._cost:
            return {"carrier": self.name, "decision": "reject", "satisfaction": "low"}
        slack = (self._capacity - pallets) / self._capacity         # free capacity left
        return {"carrier": self.name, "decision": "accept",
                "satisfaction": "high" if slack > 0.25 else "medium"}


class ShipperAgent:
    def __init__(self, demand, price_per_pallet, carriers):
        self.demand, self.price, self.carriers = demand, price_per_pallet, carriers

    def run(self, max_rounds=20, step=10):
        share = self.demand // len(self.carriers)
        plan = {c.name: share for c in self.carriers}
        for rnd in range(1, max_rounds + 1):
            answers = [c.respond(plan[c.name], self.price) for c in self.carriers]
            print(f"round {rnd}: proposal {plan} -> " +
                  ", ".join(f"{a['carrier']}:{a['decision']}/{a['satisfaction']}" for a in answers))
            rejecting = [a["carrier"] for a in answers if a["decision"] == "reject"]
            if not rejecting:
                return plan
            willing = [a["carrier"] for a in answers if a["satisfaction"] == "high"] or \
                      [a["carrier"] for a in answers if a["decision"] == "accept"]
            if not willing:
                return None
            for name in rejecting:                       # move load away from carriers that reject
                moved = min(step, plan[name])
                plan[name] -= moved
                plan[willing[0]] += moved
                willing = willing[1:] + willing[:1]
        return None


if __name__ == "__main__":
    carriers = [CarrierAgent("north", capacity=30, cost_per_pallet=18),
                CarrierAgent("south", capacity=80, cost_per_pallet=20),
                CarrierAgent("west", capacity=45, cost_per_pallet=22)]
    plan = ShipperAgent(demand=120, price_per_pallet=23, carriers=carriers).run()
    print("agreed plan:", plan)
    print("what the shipper never saw: the carriers' capacities (30, 80, 45) and costs (18, 20, 22)")
