from models import create_work_order

# Each test gets its own exception handling
try:
    create_work_order(0, "Fix login")
except ValueError as error:
    print("ID test:", error)

try:
    create_work_order(2, "   ")
except ValueError as error:
    print("Title test:", error)

try:
    create_work_order(3, "Fix login", status="sleeping")
except ValueError as error:
    print("Status test:", error)

try:
    create_work_order(4, "Fix login", priority="urgent")
except ValueError as error:
    print("Priority test:", error)
    