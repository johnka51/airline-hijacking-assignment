# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import pandas as pd 
import matplotlib.pyplot as plt
aircraft_hijackings = pd.read_csv("data_lab_assignment.csv")

def line_graph():
    plt.figure()
    plt.plot(aircraft_hijackings["Year"], aircraft_hijackings["Incidents"], label="Incidents")
    plt.plot(aircraft_hijackings["Year"], aircraft_hijackings["Fatalities"], label="Fatalities")
    plt.xlabel("Year")
    plt.ylabel("Number of recorded cases")
    plt.title("Airline hijacking incidents and fatalities over time")
    plt.legend()
    plt.tight_layout()
    plt.savefig("line_graph.png")
    plt.show()
    
def scatter_graph():
    plt.figure()
    plt.scatter(aircraft_hijackings["Incidents"], aircraft_hijackings["Fatalities"])
    plt.xlabel("number of incidents")
    plt.ylable("number of fatalities")
    plt.title("relationship between incidents and fatalities")
    plt.savefig("scatter_graph.png")
    plt.show()
    
def bar_graph():
    top_years = aircraft_hijackings.sort_values(by="Incidents", ascending=False).head(10)
    plt.figure()
    plt.bar(top_years["Year"].astype(str), top_years["Incidents"])
    plt.xlabel("Year")
    plt.ylabel("Number of Incidents")
    plt.title("top 10 years with highest hijacking incidents")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("bar_graph.png")
    plt.show()
    
    line_graph()
    scatter_graph()
    bar_graph()