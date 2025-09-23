import numpy as np
import pandas as pd
df=pd.read_csv("C:\\dt\\tickets.csv")
#Function 1: Basic Status
def get_summary():
    total_tickets = df["ticket_id"].size
    avg_resolution = df["resolution_hours"].mean()
    avg_satisfaction = df["satisfaction"].mean()
    
    return {
        "total_tickets": total_tickets,
        "avg_resolution": round(avg_resolution, 1),
        "avg_satisfaction": round(avg_satisfaction, 1)
    }
 
#Function 2: Category Analysis
def analyze_categories():
    category_status = (df.groupby("category").agg(tickets=("ticket_id", "count"),avg_resolution=("resolution_hours", "mean"),avg_satisfaction=("satisfaction", "mean")).reset_index() )
    
    
    category_status["avg_resolution"] = category_status["avg_resolution"].round(1)
    category_status["avg_satisfaction"] = category_status["avg_satisfaction"].round(1)
    
    return category_status.to_dict(orient="records")

#Function 3: Agent Performance
def analyze_agents():
    agent_status = (df.groupby("agent").agg(tickets=("ticket_id", "count"), avg_resolution=("resolution_hours", "mean"), avg_satisfaction=("satisfaction", "mean"),).reset_index())
    
    
    agent_status["avg_resolution"] = agent_status["avg_resolution"].round(1)
    agent_status["avg_satisfaction"] = agent_status["avg_satisfaction"].round(1)
    
    return agent_status.to_dict(orient="records")



if __name__ == "__main__":
    summary = get_summary()
    categories = analyze_categories()
    agents = analyze_agents()
    
    # Print summary
    print(f"Total Tickets: {summary['total_tickets']}")
    print(f"Average Resolution: {summary['avg_resolution']} hours")
    print(f"Average Satisfaction: {summary['avg_satisfaction']}/5\n")
    
    # Print categories
    print("Categories:")
    for i in categories:
        print(f"{i['category']}: {i['tickets']} tickets, "
              f"{i['avg_resolution']}h avg, {i['avg_satisfaction']}/5")
    
    # Print agents
    print("\nAgents:")
    for j in agents:
        print(f"{j['agent']}: {j['tickets']} tickets, "
              f"{j['avg_resolution']}h avg, {j['avg_satisfaction']}/5")
