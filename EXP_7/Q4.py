vm_gunupur = {"e-p": 100, "g": 250}
vm_rayagada = {"e-p": 200, "g": 450, "milkproducts": 700}

print("before update @gunupur", vm_gunupur)
print("before update @rayagada", vm_rayagada)

vm_gunupur.update(vm_rayagada)

print("after update", vm_gunupur)
print("after update", vm_rayagada)