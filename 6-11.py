test_results = [
   {"name":"Peter","result":27},
   {"name":"Anna","result":63},
   {"name":"Robert","result":92},
   {"name":"Paul","result":46},
   {"name":"Barbara","result":52}]

filtered_students = filter(lambda x: 50 <= x["result"] <= 70, test_results)

print("Students with points between 50-70 pkt:")
for student in filtered_students:
    print(f"{student['name']}: {student['result']} pkt")