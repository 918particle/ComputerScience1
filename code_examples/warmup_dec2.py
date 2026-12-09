def f(x,y):
    return (x-1)**2 + (y+2)**2
x_values = [-4,-3,-2,-1,0,1,2,3,4]
y_values = [-4,-3,-2,-1,0,1,2,3,4]
samples = []
for i in range(len(x_values)):
    for j in range(len(y_values)):
        samples.append([f(x_values[i],y_values[j]),x_values[i],y_values[j]])
def get_function_value(s):
    return s[0]
samples.sort(key=get_function_value)
for i in range(len(samples)):
    print(samples[i])
