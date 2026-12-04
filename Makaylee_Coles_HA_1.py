#1) Prompt the user for trip details
route_name = input("Enter the route name: ")
travel_time_minutes = float(input("Enter the estimated travel time in minutes: "))
average_speed_mph = float(input("Enter the average travel speed in miles per hour: "))

#2) Convert travel time from minutes to hours
travel_time_hours = travel_time_minutes / 60.0

#3) Calculate the estimated distance traveled
estimated_distance_miles = average_speed_mph * travel_time_hours

#4) Calculate the distance traveled every 15 minutes
distance_per_15_minutes = average_speed_mph * (15.0 / 60.0)

#5) Display the trip summary forecast
print("\nTRIP FORECAST")
print()
print("Route:", route_name)
print("Travel Time:", travel_time_minutes, "minutes")
print("Average Speed:", average_speed_mph, "mph")
print("Estimated Distance:", estimated_distance_miles, "miles")
print("Distance per 15 Minutes:", distance_per_15_minutes, "miles")