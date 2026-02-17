weights=[4,18,70,-2,30,55,0]

very_light=[]
normal_load=[]
heavy_load=[]
overload=[]
invalid_entries=[]

for w in weights:
    if w<0:
        invalid_entries=invalid_entries+[w]
    elif w<=5:
        very_light=very_light+[w]
    elif w<=25:
        normal_load=normal_load+[w]
    elif w<=60:
        heavy_load=heavy_load+[w]
    else:
        overload=overload+[w]

name="SADANA TONDUPALLI"
L=len(name.replace(" ", ""))  
PLI=L%3

affected_items=0

if PLI==0:
    for item in overload:
        invalid_entries=invalid_entries+[item]
        affected_items+=1
    overload=[]

elif PLI==1:
    affected_items=len(very_light)
    very_light=[]

elif PLI==2:
    affected_items=len(very_light)+len(overload)
    very_light=[]
    overload=[]

valid_count=len(normal_load)+len(heavy_load)

print("L =",L)
print("PLI =",PLI)
print("Total Valid Weights =",valid_count)
print("Affected Items =",affected_items)

print("\nFinal Loading Plan")
print("Very Light:",very_light)
print("Normal Load:",normal_load)
print("Heavy Load:",heavy_load)
print("Overload:",overload)
print("Invalid Entries:",invalid_entries)
