# Python Control Flow

Control flow determines the order in which Python executes statements.

## 1. Conditional Statements

### if
Executes code when a condition is True.

### elif
Checks another condition if the previous condition is False.

### else
Executes when all previous conditions are False.

Example:
```python
age = 20

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")


## 2. Loops
for Loop
Used to iterate over a sequence.
for i in range(1, 6):    print(i)


while Loop
Repeats while a condition is True.
count = 1while count <= 5:    print(count)    count += 1


## 3. Loop Control Statements
- break: Stops the loop.
- continue: Skips the current iteration.
- pass: Does nothing; used as a placeholder.

