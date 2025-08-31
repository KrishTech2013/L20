def hotel_cost(days):
    return days*140
def PlaneCost(Place):
    if Place == "Chennai":
        return(4000)
    elif Place == "Delhi":
        return(4000000)
    elif Place == "Kolkata":
        return(400000)
    elif Place == "Arcot":
        return(7000)
def CarCost(Days):
    if Days >= 7:
        return Days*50000 - 40000
    elif Days <= 2:
        return Days*50000 - 20000
TotalCost = CarCost(5634) + PlaneCost('Delhi') + hotel_cost(5634) + 100000000000000
print(TotalCost)