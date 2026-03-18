def river_flow_report(river_name, daily_m3s, flood_threshold = 500.0):
    """ 
    Generates a summary report of river flow data.

    Parameters: 
    river_name :Name of the river, daily_m3s: Daily river flow in m³/s, flood_threshold :Flow rate above  which a day is considered a flood (default 500.0 m³/s)

    Returns:
     A formatted string summary includes:
      number of days, average flow, peak flow, lowest flow,
      number of flood days, and daily flow changes.
    
    """
    num_days=len(daily_m3s)
    peak_flow= max(daily_m3s)
    lowest_flow= min(daily_m3s)
    if num_days >0:
        avg_flow= round(sum(daily_m3s)/num_days, 1)
    else:
        avg_flow =0.0
        return avg_flow
    flood_days=0
    for flow in daily_m3s:
        if flow > flood_threshold:
            flood_days +=1 
    daily_change=[]
    for i in range(1, num_days):
        change= daily_m3s[i] - daily_m3s[i-1]
        daily_change.append(change) 
    summary = (
        f"River        : {river_name}\n"
        f"Days         : {num_days}\n"
        f"Average flow : {avg_flow} m³/s\n"
        f"Peak flow    : {peak_flow} m³/s\n"
        f"Lowest flow  : {lowest_flow} m³/s\n"
        f"Flood days   : {flood_days}\n"
        f"Daily change : {daily_change}")
    return summary
print(river_flow_report("Syr Darya", [320, 480, 610, 540, 390, 280, 450]))
print()
print(river_flow_report("Chirchiq", [150, 200, 180, 520, 490], flood_threshold=450.0))
