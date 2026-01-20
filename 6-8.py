grades = [37,51,44,23,78,92,39,84,83,51]

def min_pts(limit):
   return lambda pts: pts>=limit

passed = [70,40,30]

for x in passed:
   psd = min_pts(x)  
   result = list(filter(psd, grades)) 
   print(f"Min {x} pts: {result}")  