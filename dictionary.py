def main():
    spacecraft = {"name": "Voyager 1", "distance": 163}
    spacecraft["distance2"] = 0.01
    
    # update method will insert all the data in the dictionary
    spacecraft.update({"travellers": "astronaut", "orbit": "Sun"})
    print(create_report(spacecraft))


def create_report(spacecraft):
    return f"""

    Name: {spacecraft["name"]}
    Distance: {spacecraft["distance"]}
    Distance2: {spacecraft["distance2"]}
    
    Orbit : {spacecraft.get("orbit", "Unknown")}
    
    Mode: {spacecraft.get("mode", "rocket")} 
    """
    #in this we access the keys which are in spacecraft or we just push the value in it with key key name
    
    
    
main() 

