def and_gate(x,y):
    weights = [1,1]
    threshold = 2
    z = x*weights[0] + y*weights[1]
    if z>= threshold:
        return 1
    else:
        return 0
        
print("Displaying And Gate")
print(and_gate(0,0))
print(and_gate(0,1))
print(and_gate(1,0))
print(and_gate(1,1))

print("****************************************")

def or_gate(x,y):
    weights = [1,1]
    threshold = 2
    z = x*weights[0] + y*weights[1]
    if z>= 1:
        return 1
    else:
        return 0
        
print("Displaying Or Gate")
print(or_gate(0,0))
print(or_gate(0,1))
print(or_gate(1,0))
print(or_gate(1,1))

print("********************************")

def xor_gate(x,y):
    weights = [0.5,0.5]
    threshold = 0.5
    z = x*weights[0] + y*weights[1]
    if z >= threshold:
        return 0
    else:
        return 1

print("Displaying XOr Gate")
print(xor_gate(0,0))
print(xor_gate(0,1))
print(xor_gate(1,0))
print(xor_gate(1,1))